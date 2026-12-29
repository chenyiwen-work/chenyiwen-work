from html import escape
from itertools import groupby
from math import cos, pi, sin
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "assets"
PALETTES = {
    "dark": ("#eff6ff", "#98afc4", "#65f4c2", "#80bcff", "#ffa483", "#243b4c"),
    "light": ("#122334", "#52687e", "#00765a", "#2166ad", "#c04421", "#d0e2ea"),
}

STYLE = """<style>
text{font-family:Consolas,"Liberation Mono",Menlo,monospace;white-space:pre}
.orbit{animation:orbit 18s linear infinite}
.reverse{animation:orbit 31s linear infinite reverse}
.beacon{animation:shine 4s ease-in-out infinite alternate}
.cursor{animation:blink 1.2s step-end infinite}
.packet{animation:send 6s linear infinite}
@keyframes orbit{to{transform:rotate(360deg)}}
@keyframes shine{from{opacity:.35}to{opacity:1}}
@keyframes blink{50%{opacity:0}}
@keyframes send{to{stroke-dashoffset:-540}}
@media(prefers-reduced-motion:reduce){.orbit,.reverse,.beacon,.cursor,.packet{animation:none}}
</style>"""


def text(x, y, value, color, size=20, **attrs):
    extra = "".join(f' {k.replace("_", "-")}="{escape(str(v), quote=True)}"' for k, v in attrs.items())
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}"{extra}>{escape(value)}</text>'


def svg(width, height, title):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img"><title>{escape(title)}</title>', STYLE]


def portrait(theme):
    ink, muted, mint, blue, coral, line = PALETTES[theme]
    rows = (ASSETS / "portrait.txt").read_text(encoding="utf-8").splitlines()
    out = [f"""<defs>
<radialGradient id="halo"><stop stop-color="{blue}" stop-opacity=".18"/><stop offset="1" stop-color="{blue}" stop-opacity="0"/></radialGradient>
<linearGradient id="ascii" x1="-60" y1="-165" x2="60" y2="170" gradientUnits="userSpaceOnUse">
<stop stop-color="{mint}"/><stop offset=".34" stop-color="{ink}"/><stop offset=".68" stop-color="{blue}"/><stop offset="1" stop-color="{mint}"/>
</linearGradient>
<clipPath id="mask"><circle r="178"/></clipPath>
<pattern id="grid" width="16" height="16" patternUnits="userSpaceOnUse"><circle cx="8" cy="8" r="1" fill="{muted}" opacity=".24"/></pattern>
</defs>
<g transform="translate(222 225)">
<circle r="223" fill="url(#halo)"/>
<circle r="216" fill="url(#grid)"/>
<circle r="186" fill="none" stroke="{line}" stroke-width="2"/>
<g clip-path="url(#mask)" fill="url(#ascii)">"""]
    for i, row in enumerate(rows):
        # Fade low-density glyphs to separate the portrait from its background.
        glyphs = "".join(
            f'<tspan opacity=".35">{escape(run)}</tspan>' if faint else escape(run)
            for faint, run in ((key, "".join(group)) for key, group in groupby(row, lambda ch: ch in " .:;,ir"))
        )
        out.append(f'<text x="-192" y="{-171 + i * 9.5}" font-size="10.6" '
                   f'textLength="{len(row) * 6}" lengthAdjust="spacingAndGlyphs">{glyphs}</text>')
    out.append(f"""</g>
<g fill="none" stroke="{muted}" opacity=".62">""")
    ticks = []
    for i in range(120):
        a = i * pi / 60
        r = 207 if i % 5 == 0 else 200
        ticks.append(f'M{196*cos(a):.1f} {196*sin(a):.1f}L{r*cos(a):.1f} {r*sin(a):.1f}')
    out.append(f"""<path d="{"".join(ticks)}"/>
</g>
<g class="reverse" fill="none" stroke="{blue}" stroke-width="3">
<circle r="187" stroke-dasharray="85 32 8 285 140 625"/>
<circle r="187" stroke-dasharray="20 1155" stroke-dashoffset="-780" stroke="{coral}"/>
</g>
<g class="orbit" fill="{mint}">
<circle r="213" fill="none" stroke="{mint}" stroke-width="2" stroke-dasharray="118 8 5 8 5 1195" transform="rotate(-39)"/>
<circle cx="213" r="5"/><circle cx="213" r="11" opacity=".2"/>
<path d="M-213 -8l8 8 -8 8 -8 -8Z" fill="{coral}"/>
</g>""")
    for x, y, color in [(-188,-158,mint), (175,169,blue), (190,-137,blue), (-177,158,coral)]:
        out.append(f'<path transform="translate({x} {y})" d="M-10 0Q0 -1 0 -10Q1 0 10 0Q0 1 0 10Q-1 0 -10 0" fill="{color}"/>')
    return out + ["</g>"]


def render(theme):
    ink, muted, mint, blue, coral, line = PALETTES[theme]
    out = svg(1000, 450, "chenyiwen-work — AI agents and developer tools")
    out += portrait(theme)
    out += [f'<g transform="translate(480 0)">',
            text(0, 42, "$ whoami", mint, 21, font_weight=700),
            f'<circle class="beacon" cx="337" cy="35" r="5" fill="{coral}"/>',
            text(505, 41, "@chenyiwen-work", muted, 18, text_anchor="end"),
            text(0, 103, "chenyiwen", ink, 54, font_weight=700, textLength=272, lengthAdjust='spacingAndGlyphs'),
            text(0, 103, "@github", mint, 54, font_weight=700, textLength=215, lengthAdjust='spacingAndGlyphs', dx=275),
            text(1, 142, "Building tools for the agent era.", ink, 23),
            f'<path d="M0 168H505" stroke="{line}" stroke-width="2"/>',
            f'<path class="packet" d="M0 168H505" stroke="{mint}" stroke-width="2" stroke-dasharray="34 506"/>']
    for i, (key, value) in enumerate([
        ("focus", "AI agents & developer tools"),
        ("stack", "Go · TypeScript · Python"),
        ("env", "Windows · WSL · Linux"),
    ]):
        y = 207 + i * 35
        out += [text(0, y, key, blue, 22), text(88, y, "/", muted), text(122, y, value, ink, 22)]
    out += [text(0, 329, "$ ls interests/", mint, 21, font_weight=700),
            f'<path d="M6 348V427H25M6 361H25M6 394H25" stroke="{muted}" stroke-width="2" fill="none"/>',
            text(40, 368, "Agent runtimes & sandboxes", ink, 22),
            text(40, 401, "Model gateways & orchestration", ink, 22),
            text(40, 434, "Reactive notebooks & automation", ink, 22),
            f'<rect class="cursor" x="432" y="416" width="11" height="21" fill="{coral}"/>',
            "</g></svg>"]
    return "\n".join(out) + "\n"


LINKS = [
    ("repositories", "Repositories", "M4 19V5Q4 2 7 2H20V22H7Q1 21 5 17H20M9 6V12"),
    ("activity", "Activity", "M0 12H6L10 2L15 22L19 12H24"),
    ("stars", "Stars", "M12 1L15.5 8L23 9L17.5 14.5L19 22L12 18.5L5 22L6.5 14.5L1 9L8.5 8Z"),
]


def button(theme, index, label, icon):
    ink, _, mint, blue, coral, line = PALETTES[theme]
    accent = (mint, blue, coral)[index]
    out = svg(320, 66, label)
    out += [f'<path d="M0 61H320" stroke="{line}" stroke-width="2"/>',
            f'<path d="M0 61H38" stroke="{accent}" stroke-width="3"/>',
            f'<g stroke="{accent}" stroke-width="2.3" stroke-linejoin="round" stroke-linecap="round" fill="none">',
            f'<path transform="translate(6 17)" d="{icon}"/>',
            '<path d="M286 37L302 21M288 21H302V35"/></g>',
            text(50, 38, label, ink, 26, font_weight=700), "</svg>"]
    return "\n".join(out) + "\n"


def main():
    for theme in PALETTES:
        (ASSETS / f"profile-{theme}.svg").write_text(render(theme), encoding="utf-8", newline="\n")
        for i, (slug, label, icon) in enumerate(LINKS):
            (ASSETS / f"{slug}-{theme}.svg").write_text(button(theme, i, label, icon), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
