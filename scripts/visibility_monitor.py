#!/usr/bin/env python3
"""Offline visibility ledger. Never contacts a provider or transmits client data."""
import argparse, datetime as dt, hashlib, json, re, sqlite3, sys
from pathlib import Path
from urllib.parse import urlsplit

UTC = dt.timezone.utc
FIELDS = ("surface", "query", "location", "device", "target", "provider", "depth")
SURFACES = {"organic", "maps", "ai"}
def need(ok, message):
    if not ok:
        raise ValueError(message)
def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
def timestamp(s):
    t = dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
    need(t.tzinfo is not None, "timestamp needs timezone")
    need(t <= dt.datetime.now(UTC), "future observation")
    return t.astimezone(UTC)
def week(t):
    y, w, _ = t.isocalendar()
    return f"{y}-W{w:02d}"
def valid_text(val):
    return isinstance(val, str) and bool(val.strip()) and len(val) <= 500
def valid_url(s):
    if not valid_text(s):
        return False
    try:
        p = urlsplit(s)
        return p.scheme == "https" and bool(p.hostname) and not p.username and not p.password
    except ValueError:
        return False
def check_def(c):
    need(isinstance(c, dict) and set(c) == set(FIELDS), "exact check fields required")
    need(c["surface"] in SURFACES, "invalid surface")
    for f in FIELDS[:-1]:
        need(valid_text(c[f]), f"invalid {f}")
    need(c["device"] in ("desktop", "mobile"), "invalid device")
    if c["surface"] == "ai":
        need(c["depth"] is None, "AI has no equivalent organic rank")
    else:
        need(type(c["depth"]) is int and 1 <= c["depth"] <= 100, "depth must be 1-100")
    return digest(c)
def load_plan(path):
    p = json.loads(Path(path).read_text())
    need(set(p) == {"property_id", "mode", "checks"}, "unexpected plan fields")
    need(isinstance(p["property_id"], str) and re.fullmatch(r"[a-z0-9][a-z0-9-]{0,79}", p["property_id"]), "invalid property ID")
    need(p["mode"] in ("synthetic", "manual"), "only offline modes supported")
    need(isinstance(p["checks"], list) and 0 < len(p["checks"]) <= 100, "1-100 checks required")
    ids = [check_def(c) for c in p["checks"]]
    need(len(ids) == len(set(ids)), "duplicate check")
    return p, ids
def connect(db):
    con = sqlite3.connect(db)
    con.execute("""CREATE TABLE IF NOT EXISTS observations (
      property TEXT NOT NULL, mode TEXT NOT NULL, check_id TEXT NOT NULL, week TEXT NOT NULL,
      observed_at TEXT NOT NULL, json TEXT NOT NULL,
      PRIMARY KEY(property, mode, check_id, week))""")
    return con
def quote_guard(plan, cap_cents, estimate_cents):
    for amount in (cap_cents, estimate_cents):
        need(type(amount) is int and amount >= 0, "cost must be nonnegative integer cents")
    need(estimate_cents <= cap_cents, "estimated cost exceeds cap")
    # No external adapter, no reservation/charging protocol; never authorize a paid run.
    need(estimate_cents == 0, "paid provider is not implemented; no spending authorized")
    return {"mode":plan["mode"],"max_cost_cents":cap_cents,"estimated_cost_cents":0,
            "external_calls":0,"paid_provider_enabled":False}
def due(con,p,ids,t):
    found = {row[0] for row in con.execute("SELECT check_id FROM observations WHERE property=? AND mode=? AND week=?",(p["property_id"],p["mode"],week(t)))}
    return [{"check_id":i,**c} for c,i in zip(p["checks"],ids) if i not in found]
def normalized(check, obs):
    need(isinstance(obs,dict) and set(obs)=={"check_id","observed_at","status","rank","source_urls","citations"}, "exact observation fields required")
    stamp=timestamp(obs["observed_at"])
    status=obs["status"]
    need(status in ("found","not_found","unknown"), "invalid observation state")
    for name in ("source_urls","citations"):
        need(isinstance(obs[name],list) and len(obs[name]) <= 100 and all(valid_url(u) for u in obs[name]), f"invalid {name}")
    if status != "unknown":
        need(bool(obs["source_urls"]), "observed finding needs source evidence")
    rank=obs["rank"]
    if check["surface"]=="ai":
        need(rank is None,"AI findings never have organic rank")
        if status=="found":
            target=check["target"].lower().rstrip(".")
            need(any((urlsplit(u).hostname or "").lower().rstrip(".")==target or
                     (urlsplit(u).hostname or "").lower().rstrip(".").endswith("."+target)
                     for u in obs["citations"]), "AI mention must cite the target domain")
        else:
            need(not obs["citations"],"unexpected citation for non-found AI result")
    else:
        need(not obs["citations"],"organic/maps use source URLs")
        if status=="found":
            need(type(rank) is int and 1<=rank<=check["depth"],"invalid rank")
        else:
            need(rank is None,"unknown/not found must not invent rank")
    return {**obs,"observed_at":stamp.isoformat(),"check":check},stamp
def record(con,p,ids,obs):
    expected=dict(zip(ids,p["checks"]))
    need(isinstance(obs,dict) and obs.get("check_id") in expected,"check not in plan")
    if p["mode"]=="manual":
        need(expected[obs["check_id"]]["provider"]!="fixture","fixture is synthetic-only")
    value,t=normalized(expected[obs["check_id"]],obs)
    args=(p["property_id"],p["mode"],obs["check_id"],week(t))
    payload=json.dumps(value,sort_keys=True)
    with con:
        con.execute("INSERT OR IGNORE INTO observations VALUES (?,?,?,?,?,?)",(*args,t.isoformat(),payload))
        actual=con.execute("SELECT json FROM observations WHERE property=? AND mode=? AND check_id=? AND week=?",args).fetchone()[0]
        need(actual==payload,"week already recorded with different evidence; retain original")
    return {"week":week(t),"check_id":obs["check_id"],"receipt":digest(value),"mode":p["mode"],"external_calls":0}
def report(con,p,ids):
    rows=[]
    for check_id,c in zip(ids,p["checks"]):
        data=con.execute("SELECT week,json FROM observations WHERE property=? AND mode=? AND check_id=? ORDER BY week DESC LIMIT 2",(p["property_id"],p["mode"],check_id)).fetchall()
        obs=[{"week":w,**json.loads(v)} for w,v in data]
        delta=None
        if len(obs)==2 and c["surface"]!="ai" and all(x["status"]=="found" for x in obs):
            delta=obs[1]["rank"]-obs[0]["rank"]
        rows.append({"check_id":check_id,"check":c,"observations":obs,"rank_improvement":delta,"latest_is_current_week":bool(obs and obs[0]["week"]==week(dt.datetime.now(UTC)))})
    return {"property_id":p["property_id"],"mode":p["mode"],"synthetic":p["mode"]=="synthetic","rank_history":rows,
      "qualified_quotes":None,"quotes_status":"not connected; obtain aggregate from authorized lead-operations receipt"}
def main():
    a=argparse.ArgumentParser()
    a.add_argument("--plan",required=True); a.add_argument("--db",required=True)
    a.add_argument("action",choices=["due","record","report"])
    a.add_argument("--observation"); a.add_argument("--cap-cents",type=int,default=0); a.add_argument("--estimate-cents",type=int,default=0)
    v=a.parse_args()
    try:
        p,ids=load_plan(v.plan); guard=quote_guard(p,v.cap_cents,v.estimate_cents)
        if v.action=="record":
            need(v.observation,"record requires observation file")
        with connect(v.db) as con:
            if v.action=="due": result={"week":week(dt.datetime.now(UTC)),"due":due(con,p,ids,dt.datetime.now(UTC)),"guard":guard}
            elif v.action=="record": result=record(con,p,ids,json.loads(Path(v.observation).read_text()))
            else: result=report(con,p,ids)
        print(json.dumps(result,indent=2))
    except (ValueError, TypeError, KeyError, AttributeError, OSError, sqlite3.Error) as e:
        print(json.dumps({"status":"BLOCKED","reason":str(e),"external_calls":0}),file=sys.stderr)
        return 2
    return 0
if __name__=="__main__": sys.exit(main())
