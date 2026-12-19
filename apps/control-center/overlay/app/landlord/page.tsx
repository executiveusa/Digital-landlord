import Link from "next/link"
import { redirect, notFound } from "next/navigation"
import { createClient } from "@/lib/supabase/server"

export const dynamic = "force-dynamic"

export default async function LandlordDashboard() {
  const owner = process.env.LANDLORD_OWNER_ID
  if (!owner) notFound()
  const client = await createClient()
  if (!client) notFound()
  const { data, error } = await client.auth.getUser()
  if (error || !data.user) redirect("/auth")
  if (data.user.id !== owner) notFound()
  const sections = [
    ["Market radar", "Washington first · research not connected"],
    ["Properties", "Inventory not connected"],
    ["Domains", "Registrar not connected"],
    ["SEO watch", "Crawler and Search Console not connected"],
    ["Leads & revenue", "Ledger not connected"],
    ["Agent runs", "Hermes bridge not connected"],
  ]
  return <main className="mx-auto max-w-6xl p-6 md:p-12">
    <header className="flex flex-wrap items-center justify-between gap-4 border-b pb-6">
      <div><p className="text-xs uppercase tracking-widest opacity-60">Private operator workspace</p><h1 className="mt-2 text-3xl font-semibold">Digital Landlord</h1></div>
      <Link href="/" className="rounded-lg border px-4 py-2">Open chat</Link>
    </header>
    <section className="py-8"><h2 className="text-xl font-medium">Portfolio overview</h2><p className="mt-2 opacity-70">Live data is not connected. No estimates are presented as actual revenue.</p></section>
    <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">{sections.map(([title,status]) => <section key={title} className="rounded-xl border p-5"><h3 className="font-medium">{title}</h3><p className="mt-3 text-sm opacity-70">{status}</p></section>)}</div>
    <section className="mt-8 rounded-xl border p-5"><h2 className="font-medium">First mission</h2><p className="mt-2 text-sm opacity-70">Research heat pump installation in Everett, WA. Read-only; no purchases or publishing.</p><p className="mt-3 text-sm">Agent execution pending bridge configuration.</p></section>
  </main>
}
