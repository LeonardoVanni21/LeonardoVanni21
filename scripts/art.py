"""Shared toolkit for the profile art: themes, text-to-path, SVG shell.

Text is converted to outlines with the portfolio's own fonts because GitHub's
CSP blocks @font-face (even data: URIs) inside README images.
"""
import html
import os

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

from config import USERNAME  # noqa: F401  (re-exported for the generators)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ART_DIR = os.path.join(ROOT, "art")

PAD = 44
W = 860  # every sheet shares one width so the README column stays aligned

# Same palette as the portfolio: near-black blue, cream accent, cool grays.
_DARK = dict(
    mode="dark", bg="#0c0d10", fg="#f4f4f5", muted="#a9adb7", line="#ffffff26",
    soft="#15171d", glow="#f2f0ea", glowop=".35", sage="#6f86b3", deep="#b9c6e4", rust="#f2f0ea",
    heat=["#1a1d23", "#1f2c47", "#2f4a7a", "#5578b5", "#a9c4f0"],
    langs=["#a9c4f0", "#5578b5", "#f2f0ea", "#8f929d", "#2f4a7a",
           "#6f86b3", "#c5c8d0", "#46506a"],
)
# GitHub picks light/dark per viewer; the portfolio is dark-only, so both match.
THEMES = {"light": _DARK, "dark": _DARK}

_FONT_FILES = {
    "display": "Poppins-Bold.ttf",
    "serif": "Poppins-SemiBold.ttf",
    "serif-i": "Poppins-Medium.ttf",
    "mono": "JetBrainsMono-Regular.ttf",
    "mono-b": "JetBrainsMono-Bold.ttf",
}
_faces = {}


def _num(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


class Face:
    def __init__(self, path):
        self.font = TTFont(path)
        self.upm = self.font["head"].unitsPerEm
        self.cmap = self.font.getBestCmap()
        self.glyphs = self.font.getGlyphSet()
        self.hmtx = self.font["hmtx"]

    def _gname(self, ch):
        return self.cmap.get(ord(ch)) or self.cmap[ord("?")]

    def width(self, s, size, track=0.0):
        k = size / self.upm
        return sum(self.hmtx[self._gname(c)][0] * k + track * size for c in s)

    def glyph_path(self, g):
        pen = SVGPathPen(self.glyphs, ntos=lambda v: str(int(round(v))))
        self.glyphs[g].draw(pen)
        return pen.getCommands()


def face(name):
    if name not in _faces:
        _faces[name] = Face(os.path.join(HERE, "fonts", _FONT_FILES[name]))
    return _faces[name]


_defs = {}  # glyph id -> outline, shared by every string in one SVG


def text(font, s, x, y, size, fill, anchor="start", track=0.0, extra=""):
    f = face(font)
    if anchor == "middle":
        x -= f.width(s, size, track) / 2
    elif anchor == "end":
        x -= f.width(s, size, track)
    k = size / f.upm
    uses, cx = [], 0.0
    for c in s:
        g = f._gname(c)
        if c != " ":
            gid = f"{font.replace('-', '')}{f.font.getGlyphID(g)}"
            if gid not in _defs:
                _defs[gid] = f.glyph_path(g)
            if _defs[gid]:
                uses.append(f'<use href="#{gid}" x="{cx:g}"/>')
        cx += f.hmtx[g][0] + track * f.upm
    if not uses:
        return ""
    return (f'<g transform="matrix({k:.5f} 0 0 {-k:.5f} {x:.1f} {y:.1f})" '
            f'fill="{fill}" {extra}>{"".join(uses)}</g>')


def drain_defs():
    d = "".join(f'<path id="{i}" d="{p}"/>' for i, p in _defs.items() if p)
    _defs.clear()
    return f"<defs>{d}</defs>" if d else ""


def width(font, s, size, track=0.0):
    return face(font).width(s, size, track)


PULSE_CSS = ("@keyframes pulse{0%,100%{opacity:1;transform:scale(1)}"
             "50%{opacity:.35;transform:scale(1.8)}}"
             ".dot{animation:pulse 2.4s ease-in-out infinite;"
             "transform-box:fill-box;transform-origin:center}")


def live_dot(t, x, y):
    return f'<circle class="dot" cx="{x}" cy="{y}" r="3.2" fill="{t["sage"]}"/>'


def head(t, left, right, live=False):
    x = PAD + (16 if live else 0)
    return ((live_dot(t, PAD + 3, 46.5) if live else "")
            + text("mono", left, x, 50, 11, t["muted"], track=0.14)
            + text("mono", right, W - PAD, 50, 11, t["muted"], "end", 0.14)
            + f'<line x1="{PAD}" x2="{W - PAD}" y1="68" y2="68" stroke="{t["line"]}"/>')


def delay(seconds):
    """Animation delay that the preview harness can shift via --t."""
    return f"animation-delay:calc({seconds:.2f}s - var(--t,0s))"


def esc(s):
    return html.escape(s, quote=True)


def brackets(t, x, y, w, h, n=9, color=None, op=.9, sw=1.2):
    """Corner marks like the portfolio cards."""
    c = color or t["fg"]
    d = "".join(f"M{px} {py + dy * n}V{py}H{px + dx * n}"
                for px, py, dx, dy in [(x, y, 1, 1), (x + w, y, -1, 1),
                                       (x, y + h, 1, -1), (x + w, y + h, -1, -1)])
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-opacity="{op}" stroke-width="{sw}"/>'


def card(t, x, y, w, h, marks=True, fill=None, extra=""):
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="2" '
            f'fill="{fill or t["soft"]}" stroke="{t["line"]}" {extra}/>'
            + (brackets(t, x - 1, y - 1, w + 2, h + 2, 8) if marks else ""))


_RAMP = " .:-=+*#%@"


def ascii_field(t, x0, y0, w, h, seed=1.0, strength=.2, left_fade=.0, cw=7.0, ch=11.0, tag="a"):
    """Slow-breathing ASCII noise, the same ramp the portfolio background uses."""
    import math
    cols, rows = int(w / cw), int(h / ch)
    out = []
    for r in range(rows):
        row = []
        for c in range(cols):
            fx = c / cols
            v = (math.sin(c * .21 + r * .13 + seed) + math.sin(c * .07 - r * .19 + seed * 1.7)
                 + math.sin((c + r) * .11 + seed * .3) + math.sin(r * .31 - c * .05 + seed * 2.1)) / 4
            v = max(0.0, (v + .55) / 1.55)
            fade = min(1.0, max(0.0, (fx - left_fade) / max(.001, 1 - left_fade))) if left_fade else 1.0
            edge = min(1.0, fx * 8, (1 - fx) * 8, r / 4, (rows - 1 - r) / 4)
            v = v ** 1.25 * fade * edge
            row.append(_RAMP[min(len(_RAMP) - 1, int(v * len(_RAMP)))])
        line = "".join(row).rstrip()
        if line.strip():
            out.append(
                f'<text class="{tag}" x="{x0}" y="{y0 + (r + 1) * ch:.1f}" textLength="{len(line) * cw:.1f}" '
                f'lengthAdjust="spacing" style="{delay(r * .22)}">{esc(line)}</text>')
    css = (f".{tag}{{font-family:ui-monospace,SFMono-Regular,Consolas,'DejaVu Sans Mono',monospace;"
           f"font-size:{ch - 1}px;white-space:pre;fill:{t['glow']};fill-opacity:{strength};"
           f"animation:{tag}b 7s ease-in-out infinite}}"
           f"@keyframes {tag}b{{0%,100%{{opacity:.35}}50%{{opacity:1}}}}")
    return "".join(out), css


def mark(x, y, size, fill="#f4f4f5"):
    """The LV pixel logo from the portfolio."""
    import re
    raw = open(os.path.join(HERE, "mark.svg"), encoding="utf-8").read()
    inner = re.search(r"<g[^>]*>(.*)</g>", raw, re.S).group(1)
    return f'<g transform="translate({x} {y}) scale({size / 100:.4f})" fill="{fill}">{inner}</g>'


# 24x24 line icons, drawn with stroke="currentColor"-style attributes.
ICONS = {
    "download": '<path d="M12 4v11"/><path d="m7 11 5 5 5-5"/><path d="M5 20h14"/>',
    "arrow": '<path d="M7 7h10v10"/><path d="M7 17 17 7"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    "linkedin": '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 11v6M8 7.5v.01M12 17v-6m0 3c0-2 1.2-3 2.8-3S17 12 17 14v3"/>',
    "instagram": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><path d="M17.3 6.7v.01"/>',
    "github": '<path d="M9 19c-4.3 1.4-4.3-2.5-6-3m12 5v-3.5c0-1 .1-1.4-.5-2 2.8-.3 5.5-1.4 5.5-6a4.6 4.6 0 0 0-1.3-3.2 4.2 4.2 0 0 0-.1-3.2s-1.1-.3-3.5 1.3a12.3 12.3 0 0 0-6.2 0C6.5 2.8 5.4 3.1 5.4 3.1a4.2 4.2 0 0 0-.1 3.2A4.6 4.6 0 0 0 4 9.5c0 4.6 2.7 5.7 5.5 6-.6.6-.6 1.2-.5 2V21"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.500 5.600 12 3Z"/>',
    "code": '<path d="m8 8-4 4 4 4M16 8l4 4-4 4M14 5l-4 14"/>',
    "layers": '<path d="m12 3 9 5-9 5-9-5 9-5Z"/><path d="m3 13 9 5 9-5"/>',
    "plug": '<circle cx="6" cy="12" r="3"/><circle cx="18" cy="12" r="3"/><path d="M9 12h6"/>',
    "cloud": '<path d="M7 18a4 4 0 0 1-.5-7.97A5.5 5.5 0 0 1 17 8.5a4.75 4.75 0 0 1 .5 9.5H7Z"/>',
}


def icon(name, x, y, size, color, sw=1.8):
    k = size / 24
    return (f'<g transform="translate({x} {y}) scale({k:.4f})" fill="none" stroke="{color}" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</g>')


def wrap(font, s, size, maxw, track=0.0):
    lines, cur = [], ""
    for word in s.split():
        trial = f"{cur} {word}".strip()
        if cur and width(font, trial, size, track) > maxw:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    return lines + [cur]


def fit(font, s, size, maxw):
    return min(size, size * maxw / width(font, s, size))


def sheet(w, h, body, t, css="", label="", rx=10, marks=True):
    """Bordered sheet on the portfolio's near-black blue with corner marks."""
    freeze = os.environ.get("ART_FREEZE")
    calm = "@media(prefers-reduced-motion:reduce){*{animation:none!important}.ov{display:none}}"
    preview = (f"svg{{--t:{freeze}s}}*{{animation-play-state:paused!important}}"
               if freeze else "")
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}">'
        f"<style>{css}{calm}{preview}</style>{drain_defs()}"
        f'<defs><radialGradient id="bgg" cx=".5" cy=".42" r=".8"><stop offset="0" stop-color="#15171c"/>'
        f'<stop offset="1" stop-color="{t["bg"]}"/></radialGradient></defs>'
        f'<rect width="{w}" height="{h}" rx="{rx}" fill="url(#bgg)"/>'
        f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="{rx}" '
        f'fill="none" stroke="{t["line"]}"/>'
        + (brackets(t, 14, 14, w - 28, h - 28, 9, color=t["sage"], op=.8, sw=1) if marks else "")
        + f"{body}</svg>"
    )


def write_all(name, build):
    """Render build(theme) once per theme into art/<name>-<theme>.svg."""
    os.makedirs(ART_DIR, exist_ok=True)
    for tname, t in THEMES.items():
        path = os.path.join(ART_DIR, f"{name}-{tname}.svg")
        with open(path, "w", encoding="utf-8") as f:
            f.write(build(t))
    print(f"wrote art/{name}-{{light,dark}}.svg")
