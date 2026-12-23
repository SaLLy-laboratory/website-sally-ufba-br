"""
Convert a BibTeX file (exported from Google Scholar, Zotero, Mendeley or Lattes)
into data/publications.yml for the SaLLy website.

Converte um arquivo BibTeX (exportado do Google Scholar, Zotero, Mendeley ou Lattes)
para data/publications.yml do site do SaLLy.

Usage / Uso:
    python tools/bib2yaml.py my-export.bib > data/publications.yml

No extra packages are needed (Python 3.8+). Research themes are guessed from the
title; please check them. Existing themes are kept if you pass the old file:
    python tools/bib2yaml.py my-export.bib data/publications.yml > new.yml
With the old file it also keeps the "show: false" marks (papers hidden on the site), and it
marks proceedings, books, chapters and papers in journals already marked as not indexed
(neither JCR nor SCImago). New journals are shown until you add "show: false" to them.
"""
import re, sys

THEMES = [
    ("forecasting", r"forecast|time series|singular spectrum|\bssa\b|prediction interval|arima|lstm|decomposition"),
    ("ml", r"machine learning|classif|support vector|ensemble|clustering|explainable|random forest|boosting"),
    ("deeplearning", r"deep learning|neural network|\blstm\b|\bgru\b|convolutional|transformer|recurrent|autoencoder"),
    ("genai", r"\bllms?\b|large language model|language model|generative|chatgpt|\bgpt\b|foundation model"),
    ("bigdata", r"big data|text mining|data mining|twitter|social media|sentiment|natural language|\bnlp\b"),
    ("spatiotemporal", r"spatio|spatial"),
    ("genetics", r"genotype|cultivar|\bammi\b|\bgge\b|\bqtl|heritab|plant breeding|genomic|gene expression|multi-environment"),
    ("sports", r"\bnba\b|sport|basketball|football|soccer"),
]

ACCENTS = {"'": "\u0301", "`": "\u0300", "^": "\u0302", "~": "\u0303", '"': "\u0308", "c": "\u0327", "=": "\u0304", "u": "\u0306", "v": "\u030c", "H": "\u030b", ".": "\u0307", "r": "\u030a"}
SPECIAL = {"\\i": "i", "\\l": "ł", "\\L": "Ł", "\\o": "ø", "\\O": "Ø", "\\ss": "ß", "\\ae": "æ", "\\&": "&"}

def delatex(s):
    """Turn LaTeX accents such as {\\'e}, \\~a or \\c{c} into Unicode letters."""
    import unicodedata
    for k, v in SPECIAL.items():
        s = re.sub(re.escape(k) + r"(?![a-zA-Z])", v, s)
    def rep(m):
        return unicodedata.normalize("NFC", m.group(2) + ACCENTS[m.group(1)])
    s = re.sub(r"\\([\'`^~\"=.]|[cuvHr](?=[\s{]))\s*\{?\s*([A-Za-z])\s*\}?", rep, s)
    return s

def parse_bib(text):
    entries = []
    for m in re.finditer(r"@(\w+)\s*\{\s*([^,]*),", text):
        kind, start = m.group(1).lower(), m.end()
        depth, i = 1, start
        while i < len(text) and depth:
            depth += {"{": 1, "}": -1}.get(text[i], 0); i += 1
        body, fields = text[start:i - 1], {}
        for f in re.finditer(r"(\w+)\s*=\s*(\{(?:[^{}]|\{[^{}]*\})*\}|\"[^\"]*\"|\d+)", body):
            v = f.group(2).strip()
            if v[0] in "{\"": v = v[1:-1]
            fields[f.group(1).lower()] = re.sub(r"\s+", " ", delatex(v).replace("{", "").replace("}", "")).strip()
        if kind not in ("comment", "string", "preamble"):
            entries.append((kind, fields))
    return entries

def authors(a):
    names = [n.strip() for n in a.split(" and ") if n.strip()]
    out = []
    for n in names:
        if "," in n:
            last, first = [x.strip() for x in n.split(",", 1)]
        else:
            parts = n.split(); k = len(parts) - 1
            while k > 1 and parts[k - 1].lower() in ("da", "de", "do", "dos", "das", "van", "von", "del", "der", "di", "la"):
                k -= 1
            last, first = " ".join(parts[k:]), " ".join(parts[:k])
        initials = "".join(w[0] + "." for w in re.split(r"[\s\-]+", first) if w and w.lower() not in ("da", "de", "do", "dos", "das"))
        out.append(f"{last}, {initials}".strip(", "))
    return out[0] if len(out) == 1 else ", ".join(out[:-1]) + " & " + out[-1]

def q(s):
    return "'" + s.replace("'", "''") + "'"

def main():
    entries = parse_bib(open(sys.argv[1], encoding="utf-8").read())
    old, old_hidden, hidden_venues = {}, set(), set()
    if len(sys.argv) > 2:
        cur = venue = kind = None
        for line in open(sys.argv[2], encoding="utf-8"):
            m = re.match(r"- title: (.*)", line)
            if m: cur, venue, kind = m.group(1).strip("'\"").lower(), None, None
            m = re.match(r"\s+themes: \[(.*)\]", line)
            if m and cur: old[cur] = m.group(1)
            m = re.match(r"\s+venue: (.*)", line)
            if m: venue = m.group(1).strip("'\"")
            m = re.match(r"\s+type: (.*)", line)
            if m: kind = m.group(1).strip()
            if cur and re.match(r"\s+show: false", line):
                old_hidden.add(cur)
                if kind == "article" and venue: hidden_venues.add(venue)
    TYPES = {"article": "article", "inproceedings": "proceedings", "conference": "proceedings", "book": "book", "incollection": "chapter", "inbook": "chapter", "misc": "preprint", "unpublished": "preprint"}
    rows = []
    for kind, f in entries:
        if "title" not in f or "year" not in f: continue
        title = f["title"]
        th = old.get(title.lower()) or ", ".join(k for k, rx in THEMES if re.search(rx, title.lower()))
        venue = f.get("journal") or f.get("booktitle") or f.get("publisher") or f.get("howpublished") or ""
        year = re.sub(r"\D", "", f["year"])[:4]
        row = [f"- title: {q(title)}", f"  authors: {q(authors(f.get('author', '')))}", f"  year: {year}",
               f"  venue: {q(venue)}", f"  type: {TYPES.get(kind, 'article')}", f"  themes: [{th}]"]
        if f.get("doi"): row.append(f"  doi: {re.sub(r'^https?://(dx\.)?doi\.org/', '', f['doi'])}")
        elif f.get("url"): row.append(f"  url: {q(f['url'])}")
        # only papers in journals indexed in JCR or SCImago are shown on the site
        if TYPES.get(kind, "article") != "article" or title.lower() in old_hidden or venue in hidden_venues:
            row.append("  show: false")
        rows.append((int(year or 0), "\n".join(row)))
    print("# SaLLy publications. Generated by tools/bib2yaml.py; check the themes.")
    for _, r in sorted(rows, key=lambda x: -x[0]): print(r)

if __name__ == "__main__":
    main()
