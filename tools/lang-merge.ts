// Post-render step for the bilingual build (runs with Quarto's own Deno; no extra software needed).
// Profile "pt" renders first: we keep a copy of its search index, sitemap and listings.
// Profile "en" renders second (with --no-clean): we merge both copies so search and sitemap cover both languages.
const out = Deno.env.get("QUARTO_PROJECT_OUTPUT_DIR") ?? "_site";
const profile = (Deno.env.get("QUARTO_PROFILE") ?? "").split(",");
const files = ["search.json", "listings.json", "sitemap.xml"];
const exists = (p: string) => { try { Deno.statSync(p); return true; } catch { return false; } };

if (profile.includes("pt")) {
  for (const f of files) if (exists(`${out}/${f}`)) Deno.copyFileSync(`${out}/${f}`, `${out}/.pt-${f}`);
} else if (profile.includes("en")) {
  for (const f of files) {
    const keep = `${out}/.pt-${f}`, cur = `${out}/${f}`;
    if (!exists(keep) || !exists(cur)) continue;
    if (f.endsWith(".json")) {
      const a = JSON.parse(Deno.readTextFileSync(keep)), b = JSON.parse(Deno.readTextFileSync(cur));
      // keep one entry per objectID/href; newest render wins
      const seen = new Map<string, unknown>();
      for (const x of [...a, ...b] as Array<Record<string, unknown>>) seen.set(String(x.listing ?? `${x.objectID}|${x.href}|${x.section ?? ""}`), x);
      Deno.writeTextFileSync(cur, JSON.stringify([...seen.values()]));
    } else {
      const urls = (s: string) => s.match(/<url>[\s\S]*?<\/url>/g) ?? [];
      const byLoc = new Map<string, string>();
      for (const u of [...urls(Deno.readTextFileSync(keep)), ...urls(Deno.readTextFileSync(cur))]) byLoc.set(u.match(/<loc>(.*?)<\/loc>/)?.[1] ?? u, u);
      const merged = [...byLoc.values()];
      Deno.writeTextFileSync(cur, `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  ${merged.join("\n  ")}\n</urlset>\n`);
    }
    Deno.removeSync(keep);
  }
}
