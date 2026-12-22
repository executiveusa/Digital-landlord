import datetime as dt, importlib.util, pathlib, sqlite3, unittest
SPEC=importlib.util.spec_from_file_location("v",pathlib.Path(__file__).parents[1]/"scripts/visibility_monitor.py")
v=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(v)
class TestVisibility(unittest.TestCase):
    def setUp(self):
        self.db=v.connect(":memory:")
        self.check=dict(surface="organic",query="interior painter Everett WA",location="Everett WA",device="mobile",target="example.com",provider="fixture",depth=20)
        self.id=v.check_def(self.check)
        self.p=dict(property_id="everett-demo",mode="synthetic",checks=[self.check])
        self.o=dict(check_id=self.id,observed_at="2026-12-15T12:00:00Z",status="found",rank=9,source_urls=["https://example.com/search"],citations=[])
    def write(self,**kwargs):return v.record(self.db,self.p,[self.id],self.o|kwargs)
    def test_history_delta(self):
        self.write()
        self.write(observed_at="2026-12-07T12:00:00Z",rank=12)
        self.assertEqual(v.report(self.db,self.p,[self.id])["rank_history"][0]["rank_improvement"],3)
    def test_duplicate(self):self.assertEqual(self.write(),self.write())
    def test_conflict(self):
        self.write()
        with self.assertRaises(ValueError): self.write(rank=2)
    def test_due(self):
        now=v.timestamp(self.o["observed_at"])
        self.assertEqual(len(v.due(self.db,self.p,[self.id],now)),1); self.write()
        self.assertEqual(v.due(self.db,self.p,[self.id],now),[])
    def test_unknown(self):
        self.write(status="unknown",rank=None,source_urls=[])
        self.assertIsNone(v.report(self.db,self.p,[self.id])["rank_history"][0]["rank_improvement"])
    def test_invalid_rank(self):
        for rank in [True,0,21,2.5,None]:
            with self.assertRaises(ValueError): self.write(rank=rank)
    def test_invalid_source(self):
        with self.assertRaises(ValueError):self.write(source_urls=[])
    def test_scope(self):
        with self.assertRaises(ValueError):self.write(check_id="wrong")
    def test_budget(self):
        for cap,price in [(0,1),(100,1),(-1,0),(True,0)]:
            with self.assertRaises(ValueError):v.quote_guard(self.p,cap,price)
        self.assertEqual(v.quote_guard(self.p,0,0)["external_calls"],0)
    def test_ai(self):
        c=self.check|dict(surface="ai",depth=None); i=v.check_def(c)
        o=self.o|dict(check_id=i,rank=None)
        with self.assertRaises(ValueError):v.record(self.db,self.p|dict(checks=[c]),[i],o)
        with self.assertRaises(ValueError):v.record(self.db,self.p|dict(checks=[c]),[i],o|dict(citations=["https://unrelated.example/"]))
        obs=o|dict(citations=["https://example.com/"])
        v.record(self.db,self.p|dict(checks=[c]),[i],obs)
        self.assertIsNone(v.report(self.db,self.p|dict(checks=[c]),[i])["rank_history"][0]["rank_improvement"])
    def test_fixture_isolation(self):
        self.write()
        p=self.p|dict(mode="manual")
        self.assertEqual(v.report(self.db,p,[self.id])["rank_history"][0]["observations"],[])
        with self.assertRaises(ValueError):v.record(self.db,p,[self.id],self.o)
    def test_no_fake_quotes(self):
        self.assertIsNone(v.report(self.db,self.p,[self.id])["qualified_quotes"])
if __name__=="__main__":unittest.main()
