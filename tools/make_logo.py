"""
Draw the SaLLy logo as SVG files: growing bars stacked in the five viridis colours,
the same idea as the original logo, redrawn as clean vector shapes.
Desenha o logotipo do SaLLy em SVG: barras crescentes empilhadas nas cinco cores viridis.

Usage / Uso:   python tools/make_logo.py
Needs: pip install fonttools brotli   (the text is turned into shapes, so no font is needed to view the files)

Writes to assets/img/brand/:
  logo-sally.svg / logo-sally-dark.svg          bars + "SaLLy" + "Statistical Learning Laboratory"
  logo-sally-short.svg / logo-sally-short-dark.svg   bars + "SaLLy" (navbar, small sizes)
  logo-sally-icon.svg / logo-sally-icon-dark.svg     bars only, square
  favicon.svg                                    three bars, for browser tabs
The -dark files have white text, for dark backgrounds such as the navbar and footer.
"""
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "assets" / "fonts"
OUT = ROOT / "assets" / "img" / "brand"

# viridis, from the bottom of each bar to the top, and the share of the bar each colour takes
COLOURS = ["#fde725", "#5ec962", "#21918c", "#3b528b", "#440154"]
SHARES = [0.36, 0.22, 0.22, 0.13, 0.07]
NIGHT, WHITE = "#241f45", "#ffffff"
HEIGHTS5 = [0.22, 0.40, 0.60, 0.80, 1.00]     # five bars, growing like the original histogram
HEIGHTS3 = [0.45, 0.72, 1.00]                 # three bars for the favicon


def bars(x0, bottom, height, bar_w, gap, heights, top_colour=None):
    """Stacked bars as SVG rectangles. Coordinates are rounded to 0.01."""
    out = []
    for i, h in enumerate(heights):
        x, y = x0 + i * (bar_w + gap), bottom
        total = h * height
        for k, (c, s) in enumerate(zip(COLOURS, SHARES)):
            seg = total * s
            if k == len(COLOURS) - 1 and top_colour:
                c = top_colour
            # each segment overlaps the next by 0.3 so no hairline shows between colours
            ov = 0.3 if k < len(COLOURS) - 1 else 0
            out.append(f'<rect x="{x:.2f}" y="{y - seg - ov:.2f}" width="{bar_w:.2f}" height="{seg + ov:.2f}" fill="{c}"/>')
            y -= seg
    return "\n  ".join(out)


class Text:
    """Turns a line of text into one SVG path with IBM Plex Sans (with pair kerning from the font)."""
    def __init__(self, weight):
        self.f = TTFont(FONTS / f"ibm-plex-sans-latin-{weight}-normal.woff2")
        self.gs = self.f.getGlyphSet()
        self.cmap = self.f.getBestCmap()
        self.upm = self.f["head"].unitsPerEm
        self.hmtx = self.f["hmtx"]
        self.kern = self._kerning()

    def _kerning(self):
        pairs = {}
        if "GPOS" not in self.f:
            return pairs
        for lookup in self.f["GPOS"].table.LookupList.Lookup:
            for st in lookup.SubTable:
                if getattr(st, "ExtSubTable", None):
                    st = st.ExtSubTable
                if st.LookupType != 2:
                    continue
                if st.Format == 1:
                    firsts = st.Coverage.glyphs
                    for i, ps in enumerate(st.PairSet):
                        for pv in ps.PairValueRecord:
                            v = getattr(pv.Value1, "XAdvance", 0) or 0
                            pairs.setdefault((firsts[i], pv.SecondGlyph), v)
                elif st.Format == 2:
                    c1, c2 = st.ClassDef1.classDefs, st.ClassDef2.classDefs
                    for g1 in st.Coverage.glyphs:
                        rec = st.Class1Record[c1.get(g1, 0)]
                        for g2, k2 in c2.items():
                            v = getattr(rec.Class2Record[k2].Value1, "XAdvance", 0) or 0
                            if v:
                                pairs.setdefault((g1, g2), v)
        return pairs

    def width(self, text, size, track=0):
        names = [self.cmap[ord(ch)] for ch in text]
        w = sum(self.hmtx[n][0] for n in names)
        w += sum(self.kern.get((a, b), 0) for a, b in zip(names, names[1:]))
        return w * size / self.upm + track * (len(text) - 1)

    def path(self, text, x, baseline, size, track=0):
        s = size / self.upm
        names = [self.cmap[ord(ch)] for ch in text]
        pen = SVGPathPen(self.gs, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
        cx = 0.0
        for i, n in enumerate(names):
            tp = TransformPen(pen, (s, 0, 0, -s, x + cx, baseline))
            self.gs[n].draw(tp)
            cx += self.hmtx[n][0] * s + track
            if i + 1 < len(names):
                cx += self.kern.get((n, names[i + 1]), 0) * s
        return pen.getCommands()


def svg(w, h, body, title, bg=None):
    rect = f'<rect width="{w}" height="{h}" rx="{min(w, h) * 0.18:.1f}" fill="{bg}"/>\n  ' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.2f} {h:.2f}" width="{w:.2f}" height="{h:.2f}" role="img" aria-label="{title}">\n'
            f'  <title>{title}</title>\n  {rect}{body}\n</svg>\n')


def main():
    bold, regular = Text(600), Text(400)
    title_full = "SaLLy, Statistical Learning Laboratory"

    # full lockup: bars (52 high) + wordmark + subtitle
    H, bw, gap = 52.0, 8.0, 3.2
    mark_w = 5 * bw + 4 * gap
    tx = mark_w + 12
    word_size, sub_size = 37.0, 11.6
    word_w = bold.width("SaLLy", word_size)
    sub_w = regular.width("Statistical Learning Laboratory", sub_size, track=0.15)
    W = tx + max(word_w, sub_w) + 2
    for name, colour, top in [("logo-sally.svg", NIGHT, None), ("logo-sally-dark.svg", WHITE, "#6d3a8f")]:
        body = (bars(0, H, H, bw, gap, HEIGHTS5, top) +
                f'\n  <path fill="{colour}" d="{bold.path("SaLLy", tx, 33.0, word_size)}"/>' +
                f'\n  <path fill="{colour}" d="{regular.path("Statistical Learning Laboratory", tx + 0.6, 51.0, sub_size, track=0.15)}"/>')
        (OUT / name).write_text(svg(W, H + 3, body, title_full), encoding="utf-8")

    # short lockup: bars + "SaLLy", for the navbar
    H2, bw2, gap2 = 32.0, 5.2, 2.1
    mark2 = 5 * bw2 + 4 * gap2
    tx2 = mark2 + 7
    ws = 27.0
    W2 = tx2 + bold.width("SaLLy", ws) + 1
    D2 = 0.24 * ws                     # room below the baseline for the descender of "y"
    for name, colour, top in [("logo-sally-short.svg", NIGHT, None), ("logo-sally-short-dark.svg", WHITE, "#6d3a8f")]:
        body = bars(0, H2, H2, bw2, gap2, HEIGHTS5, top) + f'\n  <path fill="{colour}" d="{bold.path("SaLLy", tx2, H2, ws)}"/>'
        (OUT / name).write_text(svg(W2, H2 + D2, body, "SaLLy"), encoding="utf-8")

    # square icon: bars on a quiet or dark square
    S = 64.0
    for name, bg, top in [("logo-sally-icon.svg", "#f2f4f7", None), ("logo-sally-icon-dark.svg", NIGHT, "#6d3a8f")]:
        body = bars(8, 54, 44, 7.2, 3.0, HEIGHTS5, top)
        (OUT / name).write_text(svg(S, S, body, "SaLLy", bg), encoding="utf-8")

    # favicon: three wide bars, readable at 16 px
    body = bars(4.5, 29, 26, 6.2, 2.2, HEIGHTS3)
    (OUT / "favicon.svg").write_text(svg(32, 32, body, "SaLLy"), encoding="utf-8")
    print("written to", OUT)


if __name__ == "__main__":
    main()
