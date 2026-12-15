"""
Generates the animated SVGs used in the GitHub profile README.

    pip install fonttools brotli
    python scripts/build.py

Each SVG embeds only the font glyphs it uses, so it renders the same
everywhere GitHub shows it. Animations are pure CSS inside the SVG
(GitHub does not allow JavaScript), and they switch off for visitors
who have "reduce motion" turned on.
"""
import base64
import io
import pathlib
from html import escape

from fontTools import subset
from fontTools.ttLib import TTFont

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT.parent / "assets"
OUT.mkdir(exist_ok=True)

INK, INK2, INK3 = "#06080b", "#0d1117", "#121820"
CREAM, MUTED, GOLD = "#f4f1eb", "#8b919a", "#c9a77c"

FONTS = {
    "Anta": ROOT / "fonts/anta-latin-400-normal.woff2",
    "Mono": ROOT / "fonts/dm-mono-latin-400-normal.woff2",
    "Serif": ROOT / "fonts/instrument-serif-latin-400-italic.woff2",
}


def font_face(name, text):
    """Subset a font to the characters in `text` and return an @font-face rule."""
    f = TTFont(FONTS[name])
    opts = subset.Options()
    opts.flavor = "woff2"
    opts.layout_features = ["*"]
    s = subset.Subsetter(opts)
    s.populate(text=text + " ")
    s.subset(f)
    buf = io.BytesIO()
    f.flavor = "woff2"
    f.save(buf)
    b64 = base64.b64encode(buf.getvalue()).decode()
    style = "italic" if name == "Serif" else "normal"
    return f"@font-face{{font-family:'{name}';font-style:{style};src:url(data:font/woff2;base64,{b64}) format('woff2')}}"


def fonts_css(**texts):
    return "".join(font_face(n, t) for n, t in texts.items() if t)


REDUCE = "@media (prefers-reduced-motion:reduce){*{animation:none!important}.rm-show{opacity:1!important;transform:none!important;clip-path:none!important;stroke-dashoffset:0!important}}"


def svg(w, h, title, css, body):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t">
<title id="t">{escape(title)}</title>
<style>{css}{REDUCE}</style>
{body}
</svg>"""


def write(name, content):
    (OUT / name).write_text(content, encoding="utf-8")
    print(f"{name:22s} {len(content.encode()) / 1024:6.1f} KB")


GRID = f"""<pattern id="grid" width="56" height="56" patternUnits="userSpaceOnUse"><path d="M56 0H0V56" fill="none" stroke="#fff" stroke-opacity=".05"/></pattern>"""

# ---------------------------------------------------------------- banner
def banner():
    W, H = 1280, 480
    photo = base64.b64encode((ROOT / "photo.webp").read_bytes()).decode()
    lines = ["I build digital", "experiences that"]
    serif_line = "move people."
    roles = ["React", "Next.js", "TypeScript", "Tailwind CSS", "Motion & scroll effects", "React"]
    eyebrow = "FRONTEND FOCUSED DEVELOPER  ·  NAVSARI, INDIA"
    tag = "Available for projects"
    coords = "21° 10′ N · 72° 49′ E"
    mono_text = eyebrow + tag + coords + "I work with" + "".join(roles) + "patelviren.com ↗"
    css = fonts_css(Anta="".join(lines), Mono=mono_text, Serif=serif_line) + f"""
.eb{{font:400 15px 'Mono',monospace;letter-spacing:.24em;fill:{MUTED}}}
.h{{font:400 66px 'Anta',sans-serif;fill:{CREAM};letter-spacing:-1px}}
.s{{font:italic 400 78px 'Serif',serif;fill:{GOLD}}}
.m{{font:400 17px 'Mono',monospace;fill:#b9bec6}}
.role{{font:400 17px 'Mono',monospace;fill:{CREAM}}}
.tag{{font:400 14px 'Mono',monospace;fill:{CREAM}}}
.co{{font:400 13px 'Mono',monospace;letter-spacing:.2em;fill:{MUTED}}}
.reveal{{clip-path:inset(0 100% 0 0);animation:rev 1.1s cubic-bezier(.2,.8,.2,1) forwards}}
.r1{{animation-delay:.2s}}.r2{{animation-delay:.45s}}.r3{{animation-delay:.7s}}
@keyframes rev{{to{{clip-path:inset(0 0 0 0)}}}}
.fade{{opacity:0;transform:translateY(14px);animation:fade .9s ease-out forwards}}
.f1{{animation-delay:0s}}.f2{{animation-delay:1.1s}}.f3{{animation-delay:1.4s}}.f4{{animation-delay:1.8s}}
@keyframes fade{{to{{opacity:1;transform:none}}}}
.photo{{opacity:0;transform:translateY(40px);animation:fade 1.4s .3s cubic-bezier(.2,.8,.2,1) forwards}}
.spin{{transform-box:fill-box;transform-origin:center;animation:spin 30s linear infinite}}
.spin2{{transform-box:fill-box;transform-origin:center;animation:spin 18s linear infinite reverse}}
.spin3{{transform-box:fill-box;transform-origin:center;animation:spin 48s linear infinite}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
.halo{{transform-box:fill-box;transform-origin:center;animation:breathe 6s ease-in-out infinite}}
@keyframes breathe{{50%{{transform:scale(1.08);opacity:.75}}}}
.pulse{{transform-box:fill-box;transform-origin:center;animation:pulse 1.8s ease-out infinite}}
@keyframes pulse{{0%{{transform:scale(1);opacity:.8}}100%{{transform:scale(3.2);opacity:0}}}}
.float{{animation:float 5s ease-in-out infinite}}
@keyframes float{{50%{{transform:translateY(-8px)}}}}
.roles{{animation:roles 12s cubic-bezier(.7,0,.2,1) infinite 2s}}
@keyframes roles{{0%,14%{{transform:translateY(0)}}20%,34%{{transform:translateY(-28px)}}40%,54%{{transform:translateY(-56px)}}60%,74%{{transform:translateY(-84px)}}80%,94%{{transform:translateY(-112px)}}100%{{transform:translateY(-140px)}}}}
.caret{{animation:blink 1s steps(1) infinite}}
@keyframes blink{{50%{{opacity:0}}}}
.scan{{animation:scan 7s ease-in-out infinite}}
@keyframes scan{{0%{{transform:translateX(-400px)}}60%,100%{{transform:translateX(1400px)}}}}
"""
    role_items = "".join(f'<text class="role" x="0" y="{20 + i * 28}">{escape(r)}</text>' for i, r in enumerate(roles))
    body = f"""<defs>
{GRID}
<radialGradient id="bg" cx="76%" cy="38%" r="80%"><stop offset="0" stop-color="#18212d"/><stop offset=".6" stop-color="{INK}"/></radialGradient>
<radialGradient id="halo" cx="45%" cy="40%" r="50%"><stop offset="0" stop-color="{GOLD}" stop-opacity=".42"/><stop offset=".55" stop-color="{GOLD}" stop-opacity=".08"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient>
<radialGradient id="gm" cx="72%" cy="45%" r="60%"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<mask id="gridmask"><rect width="{W}" height="{H}" fill="url(#gm)"/></mask>
<linearGradient id="pf" x1="0" y1="0" x2="0" y2="1"><stop offset=".6" stop-color="#fff"/><stop offset=".98" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="photomask" maskUnits="userSpaceOnUse" x="820" y="{H - 389 + 6}" width="360" height="389"><rect x="820" y="{H - 389 + 6}" width="360" height="389" fill="url(#pf)"/></mask>
<linearGradient id="sweep" x1="0" x2="1"><stop offset="0" stop-color="{GOLD}" stop-opacity="0"/><stop offset=".5" stop-color="{GOLD}" stop-opacity=".9"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></linearGradient>
<clipPath id="card"><rect width="{W}" height="{H}" rx="28"/></clipPath>
<clipPath id="rolewin"><rect x="0" y="0" width="420" height="28"/></clipPath>
</defs>
<g clip-path="url(#card)">
<rect width="{W}" height="{H}" fill="url(#bg)"/>
<rect width="{W}" height="{H}" fill="url(#grid)" mask="url(#gridmask)"/>
<g transform="translate(1000 205)">
  <circle class="halo" r="190" fill="url(#halo)"/>
  <g class="spin3"><circle r="250" fill="none" stroke="#fff" stroke-opacity=".08" stroke-dasharray="4 8"/></g>
  <g class="spin"><circle r="205" fill="none" stroke="#fff" stroke-opacity=".1"/><circle cx="-205" cy="0" r="5" fill="{GOLD}"/><circle cx="-205" cy="0" r="12" fill="{GOLD}" opacity=".25"/></g>
  <g class="spin2"><ellipse rx="160" ry="160" fill="none" stroke="#fff" stroke-opacity=".07"/><circle cx="0" cy="160" r="4" fill="{CREAM}"/></g>
</g>
<g class="photo"><image x="820" y="{H - 389 + 6}" width="360" height="389" href="data:image/webp;base64,{photo}" mask="url(#photomask)"/></g>
<g class="fade f4"><g class="float">
  <rect x="772" y="330" width="232" height="40" rx="20" fill="#0d1117" fill-opacity=".72" stroke="#fff" stroke-opacity=".16"/>
  <circle cx="796" cy="350" r="5" fill="#5ee08a"/><circle class="pulse" cx="796" cy="350" r="5" fill="#5ee08a"/>
  <text class="tag" x="812" y="355">{escape(tag)}</text>
</g></g>
<text class="eb fade f1" x="64" y="92">{escape(eyebrow)}</text>
<text class="h reveal r1 rm-show" x="60" y="172">{escape(lines[0])}</text>
<text class="h reveal r2 rm-show" x="60" y="246">{escape(lines[1])}</text>
<text class="s reveal r3 rm-show" x="60" y="324">{escape(serif_line)}</text>
<g transform="translate(64 360)"><g class="fade f2">
  <text class="m" x="0" y="20">I work with</text>
  <rect x="122" y="2" width="2" height="24" fill="{GOLD}" class="caret"/>
  <g transform="translate(134 0)" clip-path="url(#rolewin)"><g class="roles">{role_items}</g></g>
</g></g>
<g class="fade f3">
  <text class="co" x="64" y="440">{escape(coords)}</text>
  <text class="co" x="{W - 64}" y="440" text-anchor="end" style="letter-spacing:.08em;fill:{CREAM}">patelviren.com ↗</text>
</g>
<rect class="scan" x="0" y="{H - 2}" width="400" height="2" fill="url(#sweep)"/>
<rect width="{W}" height="{H}" rx="28" fill="none" stroke="#fff" stroke-opacity=".08"/>
</g>"""
    write("banner.svg", svg(W, H, "Viren Patel — I build digital experiences that move people. Frontend developer from Navsari, India.", css, body))


# ---------------------------------------------------------------- marquee
def marquee():
    W, H = 1280, 150
    row1 = "Design ✦ Develop ✦ Deliver ✦ "
    row2 = "React ✦ Next.js ✦ Motion ✦ "
    css = fonts_css(Anta=row1 + row2) + f"""
.a{{font:400 58px 'Anta',sans-serif;fill:{INK}}}
.o{{font:400 58px 'Anta',sans-serif;fill:none;stroke:{INK};stroke-width:1.3}}
.st{{fill:{GOLD};stroke:none}}
.l{{animation:left 22s linear infinite}}
.r{{animation:right 26s linear infinite}}
@keyframes left{{to{{transform:translateX(-1200px)}}}}
@keyframes right{{from{{transform:translateX(-1200px)}}to{{transform:translateX(0)}}}}
"""

    def row(text, cls, y):
        parts = []
        x = 0
        for i in range(4):
            parts.append(f'<text class="{cls}" x="{i * 1200}" y="{y}" textLength="1170" lengthAdjust="spacingAndGlyphs">{escape(text * 2)}</text>')
        return "".join(parts)

    body = f"""<defs><clipPath id="c"><rect width="{W}" height="{H}" rx="28"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{CREAM}"/>
<g class="l">{row(row1, "a", 66)}</g>
<g class="r">{row(row2, "o", 132)}</g>
</g>"""
    write("marquee.svg", svg(W, H, "Design, develop, deliver — React, Next.js, motion", css, body))


# ---------------------------------------------------------------- section title
def title(name, eyebrow, main, accent, light=False):
    W, H = 1280, 150
    css = fonts_css(Anta=main, Mono=eyebrow, Serif=accent) + f"""
.eb{{font:400 14px 'Mono',monospace;letter-spacing:.24em;fill:{MUTED}}}
.h{{font:400 52px 'Anta',sans-serif;fill:{INK if light else CREAM}}}
.s{{font:italic 400 60px 'Serif',serif;fill:{'#9d7a52' if light else GOLD}}}
.reveal{{clip-path:inset(0 100% 0 0);animation:rev 1.2s .2s cubic-bezier(.2,.8,.2,1) forwards}}
@keyframes rev{{to{{clip-path:inset(0 0 0 0)}}}}
.line{{transform:scaleX(0);transform-origin:left;transform-box:fill-box;animation:grow 1.4s .6s cubic-bezier(.2,.8,.2,1) forwards}}
@keyframes grow{{to{{transform:scaleX(1)}}}}
.dot{{animation:blink 2s ease-in-out infinite}}
@keyframes blink{{50%{{opacity:.2}}}}
"""
    body = f"""<text class="eb" x="4" y="40"><tspan class="dot" fill="{GOLD}">● </tspan>{escape(eyebrow)}</text>
<text class="reveal rm-show" x="0" y="112"><tspan class="h">{escape(main)} </tspan><tspan class="s">{escape(accent)}</tspan></text>
<rect class="line rm-show" x="4" y="138" width="{W - 8}" height="1" fill="{GOLD}" opacity=".5"/>"""
    write(name, svg(W, H, f"{main} {accent}", css, body))


# ---------------------------------------------------------------- projects
def project(name, kind):
    W, H = 640, 400
    if kind == "vault":
        title_, sub, desc = "OneVault", "01 / 02 · PRIVATE PRODUCTIVITY", "A personal digital vault for passwords, notes, expenses and reminders."
        stack = ["React", "Supabase", "Tailwind"]
        bg = f'<radialGradient id="pb" cx="72%" cy="20%" r="90%"><stop offset="0" stop-color="#1d2633"/><stop offset=".7" stop-color="{INK}"/></radialGradient>'
        mock_text = "OneVaultPasswordsNotesExpensesRemindersMonthly spend₹ 24,58018 logins42 notes"
    else:
        title_, sub, desc = "Chocoza", "02 / 02 · E-COMMERCE EXPERIENCE", "A modern digital storefront built around a real chocolate brand."
        stack = ["Next.js", "Sanity", "Vercel"]
        bg = '<radialGradient id="pb" cx="25%" cy="20%" r="90%"><stop offset="0" stop-color="#6b4128"/><stop offset=".75" stop-color="#2a160c"/></radialGradient>'
        mock_text = "ChocozaShop · Story · GiftsHandmade in small batchesDark, rich,Shop now"
    serif_mock = "unforgettable." if kind == "choco" else ""
    css = fonts_css(Anta=title_ + mock_text + "₹0123456789,", Mono=sub + desc + "".join(stack) + mock_text + "View project ↗", Serif=serif_mock + "Chocoza") + f"""
.big{{font:400 130px 'Anta',sans-serif;fill:#fff;opacity:.05}}
.t{{font:400 44px 'Anta',sans-serif;fill:{CREAM}}}
.sub{{font:400 11px 'Mono',monospace;letter-spacing:.2em;fill:{MUTED}}}
.d{{font:400 14px 'Mono',monospace;fill:#b9bec6}}
.chip{{font:400 12px 'Mono',monospace;fill:{CREAM}}}
.mk{{font:400 10px 'Mono',monospace;fill:#cfd5dd}}
.mkb{{font:400 13px 'Anta',sans-serif;fill:#fff}}
.mkn{{font:400 22px 'Anta',sans-serif;fill:#fff}}
.cta{{font:400 13px 'Mono',monospace;fill:{GOLD}}}
.cn{{font:italic 400 16px 'Serif',serif;fill:#3a2014}}
.ch{{font:400 17px 'Anta',sans-serif;fill:#3a2014}}
.ce{{font:italic 400 19px 'Serif',serif;fill:#9b5b33}}
.cs{{font:400 9px 'Mono',monospace;fill:#3a2014;opacity:.65}}
.mock{{animation:drift 8s ease-in-out infinite}}
@keyframes drift{{50%{{transform:translate(-6px,-10px) rotate(-1deg)}}}}
.bar{{transform-box:fill-box;transform-origin:bottom;animation:bar 3.2s cubic-bezier(.6,0,.2,1) infinite}}
@keyframes bar{{0%{{transform:scaleY(.15)}}40%,80%{{transform:scaleY(1)}}100%{{transform:scaleY(.15)}}}}
.shine{{animation:shine 4s ease-in-out infinite}}
@keyframes shine{{0%{{transform:translateX(-160px)}}55%,100%{{transform:translateX(220px)}}}}
.float{{animation:float 5s ease-in-out infinite}}
.float2{{animation:float 6s ease-in-out -2s infinite}}
@keyframes float{{50%{{transform:translateY(-8px)}}}}
.in{{opacity:0;transform:translateY(16px);animation:in .9s ease-out forwards}}
.i1{{animation-delay:.2s}}.i2{{animation-delay:.35s}}.i3{{animation-delay:.5s}}.i4{{animation-delay:.65s}}
@keyframes in{{to{{opacity:1;transform:none}}}}
.arrow{{animation:nudge 1.6s ease-in-out infinite}}
@keyframes nudge{{50%{{transform:translate(3px,-3px)}}}}
"""
    chips = ""
    x = 32
    for s_ in stack:
        w = 18 + len(s_) * 8
        chips += f'<rect x="{x}" y="324" width="{w}" height="28" rx="14" fill="none" stroke="#fff" stroke-opacity=".22"/><text class="chip" x="{x + w / 2}" y="342" text-anchor="middle">{s_}</text>'
        x += w + 8
    if kind == "vault":
        bars = "".join(
            f'<rect class="bar" style="animation-delay:{i * 0.12:.2f}s" x="{455 + i * 18}" y="{170 - h}" width="11" height="{h}" rx="3" fill="url(#bg2)"/>'
            for i, h in enumerate([34, 52, 26, 64, 44, 72, 38])
        )
        mock = f"""<g class="mock"><g transform="translate(0 0)">
<rect x="330" y="40" width="282" height="200" rx="12" fill="#0b0f15" stroke="#fff" stroke-opacity=".12"/>
<line x1="400" y1="40" x2="400" y2="240" stroke="#fff" stroke-opacity=".07"/>
<text class="mkb" x="344" y="66">OneVault</text>
<text class="mk" x="344" y="94" fill="{GOLD}" style="fill:{GOLD}">Passwords</text><text class="mk" x="344" y="114" opacity=".6">Notes</text><text class="mk" x="344" y="134" opacity=".6">Expenses</text><text class="mk" x="344" y="154" opacity=".6">Reminders</text>
<rect x="412" y="52" width="188" height="128" rx="8" fill="#fff" fill-opacity=".05" stroke="#fff" stroke-opacity=".07"/>
<text class="mk" x="424" y="72" opacity=".7">Monthly spend</text><text class="mkn" x="424" y="98">₹ 24,580</text>
{bars}
<rect x="412" y="188" width="90" height="38" rx="8" fill="#fff" fill-opacity=".05"/><text class="mk" x="424" y="211">18 logins</text>
<rect x="510" y="188" width="90" height="38" rx="8" fill="#fff" fill-opacity=".05"/><text class="mk" x="522" y="211">42 notes</text>
</g></g>"""
        tags = [("Secure", 540, 252), ("Private", 330, 252)]
        extra_defs = f'<linearGradient id="bg2" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="{GOLD}" stop-opacity=".25"/><stop offset="1" stop-color="{GOLD}"/></linearGradient>'
    else:
        squares = "".join(
            f'<rect x="{514 + (i % 2) * 34}" y="{104 + (i // 2) * 30}" width="28" height="24" rx="5" fill="url(#cb)"/>' for i in range(6)
        )
        mock = f"""<g class="mock">
<rect x="330" y="40" width="282" height="200" rx="12" fill="#f6ede2"/>
<text class="cn" x="346" y="66">Chocoza</text><text class="cs" x="596" y="64" text-anchor="end">Shop · Story · Gifts</text>
<line x1="330" y1="78" x2="612" y2="78" stroke="#3a2014" stroke-opacity=".12"/>
<text class="cs" x="346" y="112">Handmade in small batches</text>
<text class="ch" x="346" y="140">Dark, rich,</text><text class="ce" x="346" y="164">unforgettable.</text>
<rect x="346" y="180" width="80" height="26" rx="13" fill="#3a2014"/><text class="cs" x="386" y="197" text-anchor="middle" style="fill:#f6ede2;opacity:1">Shop now</text>
<g transform="rotate(8 548 140)"><rect x="502" y="92" width="92" height="104" rx="10" fill="#4a2818"/>{squares}
<g clip-path="url(#barclip)"><rect class="shine" x="470" y="80" width="40" height="130" fill="#fff" opacity=".18" transform="skewX(-20)"/></g></g>
</g>"""
        tags = [("Handmade", 520, 252), ("Premium", 330, 252)]
        extra_defs = '<linearGradient id="cb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7a4529"/><stop offset="1" stop-color="#3a1d10"/></linearGradient><clipPath id="barclip"><rect x="502" y="92" width="92" height="104" rx="10"/></clipPath>'
    tag_svg = ""
    for i, (t, tx, ty) in enumerate(tags):
        w = 22 + len(t) * 8
        tag_svg += f'<g class="{"float" if i == 0 else "float2"}"><rect x="{tx}" y="{ty}" width="{w}" height="28" rx="14" fill="#fff" fill-opacity=".1" stroke="#fff" stroke-opacity=".2"/><text class="chip" x="{tx + w / 2}" y="{ty + 18}" text-anchor="middle">{t}</text></g>'
    body = f"""<defs>{bg}{extra_defs}<clipPath id="c"><rect width="{W}" height="{H}" rx="24"/></clipPath></defs>
<g clip-path="url(#c)">
<rect width="{W}" height="{H}" fill="url(#pb)"/>
<text class="big" x="-6" y="{H + 22}">{title_}</text>
{mock}{tag_svg}
<text class="sub in i1" x="32" y="232">{sub}</text>
<text class="t in i2" x="30" y="276">{title_}</text>
<text class="d in i3" x="32" y="304">{escape(desc)}</text>
<g class="in i4">{chips}</g>
<text class="cta" x="{W - 32}" y="343" text-anchor="end">View project <tspan class="arrow">↗</tspan></text>
<rect width="{W}" height="{H}" rx="24" fill="none" stroke="#fff" stroke-opacity=".1"/>
</g>"""
    write(name, svg(W, H, f"{title_} — {desc}", css, body))


# ---------------------------------------------------------------- tech stack
def stack():
    items = [("⚛", "React"), ("N", "Next.js"), ("TS", "TypeScript"), ("JS", "JavaScript"), ("≋", "Tailwind"), ("ϟ", "Supabase"), ("⌘", "GitHub"), ("▲", "Vercel")]
    W, H = 1280, 300
    icons = "".join(i for i, _ in items)
    names = "".join(n.upper() for _, n in items)
    css = fonts_css(Anta="NTSJS▲", Mono=names) + f"""
.ic{{font:400 40px 'Anta',sans-serif;fill:{INK}}}
.sym{{font:400 40px sans-serif;fill:{INK}}}
.nm{{font:400 12px 'Mono',monospace;letter-spacing:.14em;fill:{INK};opacity:.6}}
.tile{{opacity:0;animation:land 1s cubic-bezier(.2,.9,.25,1.2) forwards}}
@keyframes land{{from{{opacity:0;transform:var(--from)}}to{{opacity:1;transform:none}}}}
.bob{{animation:bob 4s ease-in-out infinite}}
@keyframes bob{{50%{{transform:translateY(-6px)}}}}
"""
    scatter = ["translate(-80px,-120px) rotate(-30deg)", "translate(40px,140px) rotate(25deg)", "translate(-60px,160px) rotate(40deg)", "translate(90px,-130px) rotate(-20deg)",
               "translate(-120px,-90px) rotate(35deg)", "translate(70px,150px) rotate(-45deg)", "translate(-40px,-150px) rotate(20deg)", "translate(120px,110px) rotate(-30deg)"]
    tiles = ""
    tw, th, gap = 140, 150, 18
    x0 = (W - (tw * 8 + gap * 7)) / 2
    for i, (icon, name) in enumerate(items):
        x = x0 + i * (tw + gap)
        cls = "sym" if icon in "⚛≋ϟ⌘" else "ic"
        tiles += f"""<g class="tile rm-show" style="--from:{scatter[i]};animation-delay:{0.1 + i * 0.09:.2f}s;transform-box:fill-box;transform-origin:center"><g class="bob" style="animation-delay:{-i * 0.5:.1f}s">
<rect x="{x}" y="70" width="{tw}" height="{th}" rx="22" fill="#fff" stroke="{INK}" stroke-opacity=".08"/>
<text class="{cls}" x="{x + tw / 2}" y="152" text-anchor="middle">{escape(icon)}</text>
<text class="nm" x="{x + tw / 2}" y="190" text-anchor="middle">{name.upper()}</text></g></g>"""
    body = f"""<defs><clipPath id="c"><rect width="{W}" height="{H}" rx="28"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{CREAM}"/>{tiles}</g>"""
    write("stack.svg", svg(W, H, "Tech stack: React, Next.js, TypeScript, JavaScript, Tailwind CSS, Supabase, GitHub, Vercel", css, body))


# ---------------------------------------------------------------- journey
def journey():
    items = [("2019", "12th Commerce", "Vidyakunj School"), ("2021", "Full Stack Web", "Development Course"), ("2021 — 25", "Projects &", "Freelance Work"), ("2026", "Frontend Developer", "Building bigger things")]
    W, H = 1280, 300
    allt = "".join(a + b + c for a, b, c in items)
    css = fonts_css(Anta="".join(i[0] + i[1] for i in items), Mono="".join(i[2] for i in items) + "The journey continues… ↗") + f"""
.yr{{font:400 40px 'Anta',sans-serif;fill:#3a414b;animation:lit .6s forwards}}
.tt{{font:400 21px 'Anta',sans-serif;fill:{CREAM};opacity:.3;animation:on .6s forwards}}
.sb{{font:400 13px 'Mono',monospace;fill:{MUTED};opacity:.3;animation:on .6s forwards}}
.more{{font:400 13px 'Mono',monospace;fill:{GOLD};opacity:0;animation:on .8s 3.2s forwards}}
@keyframes lit{{to{{fill:{GOLD}}}}}
@keyframes on{{to{{opacity:1}}}}
.track{{stroke-dasharray:1100;stroke-dashoffset:1100;animation:draw 3s .2s cubic-bezier(.6,0,.3,1) forwards}}
@keyframes draw{{to{{stroke-dashoffset:0}}}}
.node{{fill:{INK3};stroke:#5a616b;animation:node .5s forwards}}
@keyframes node{{to{{fill:{GOLD};stroke:{GOLD}}}}}
.ring{{transform-box:fill-box;transform-origin:center;opacity:0;animation:ring 2.4s ease-out infinite}}
@keyframes ring{{0%{{opacity:.7;transform:scale(1)}}100%{{opacity:0;transform:scale(3)}}}}
"""
    span = 960
    step = span / 3
    x0 = 160
    nodes = ""
    for i, (y, t, s_) in enumerate(items):
        x = x0 + i * step
        d = 0.2 + 3 * (i / 3) * 0.9
        nodes += f"""<circle class="ring" cx="{x}" cy="150" r="8" fill="{GOLD}" style="animation-delay:{d + 0.4:.2f}s"/>
<circle class="node rm-show" cx="{x}" cy="150" r="8" stroke-width="1.5" style="animation-delay:{d:.2f}s"/>
<text class="yr rm-show" x="{x}" y="112" text-anchor="middle" style="animation-delay:{d:.2f}s">{y}</text>
<text class="tt rm-show" x="{x}" y="200" text-anchor="middle" style="animation-delay:{d + .1:.2f}s">{escape(t)}</text>
<text class="sb rm-show" x="{x}" y="224" text-anchor="middle" style="animation-delay:{d + .2:.2f}s">{escape(s_)}</text>"""
    body = f"""<defs><linearGradient id="lg" x1="0" x2="1"><stop offset="0" stop-color="{GOLD}"/><stop offset="1" stop-color="#fff"/></linearGradient>
<clipPath id="c"><rect width="{W}" height="{H}" rx="28"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{INK3}"/>
<line x1="{x0}" y1="150" x2="{x0 + span}" y2="150" stroke="#fff" stroke-opacity=".08" stroke-width="2"/>
<line class="track rm-show" x1="{x0}" y1="150" x2="{x0 + span}" y2="150" stroke="url(#lg)" stroke-width="2"/>
{nodes}
<text class="more" x="{W - 60}" y="270" text-anchor="end">The journey continues… ↗</text>
</g>"""
    write("journey.svg", svg(W, H, "My journey: 2019 12th Commerce, 2021 Full Stack Web Development Course, 2021–2025 Projects and Freelance Work, 2026 Frontend Developer", css, body))


# ---------------------------------------------------------------- buttons
def button(name, label, primary=False):
    w = 30 + len(label) * 10 + 36
    W, H = w, 56
    fill, txt = (GOLD, INK) if primary else (INK2, CREAM)
    css = fonts_css(Mono=label + "↗") + f"""
.l{{font:400 15px 'Mono',monospace;fill:{txt}}}
.a{{animation:nudge 1.6s ease-in-out infinite}}
@keyframes nudge{{50%{{transform:translate(3px,-3px)}}}}
.sh{{animation:sh 3.5s ease-in-out infinite}}
@keyframes sh{{0%{{transform:translateX(-80px)}}50%,100%{{transform:translateX({w + 80}px)}}}}
"""
    body = f"""<defs><clipPath id="c"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="27"/></clipPath>
<linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity="{.35 if primary else .12}"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>
<g clip-path="url(#c)"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="27" fill="{fill}"/>
<rect class="sh" x="0" y="0" width="60" height="{H}" fill="url(#g)"/></g>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="27" fill="none" stroke="{GOLD if not primary else INK}" stroke-opacity="{.5 if not primary else .2}"/>
<text class="l" x="30" y="33">{escape(label)} <tspan class="a">↗</tspan></text>"""
    write(name, svg(W, H, label, css, body))


# ---------------------------------------------------------------- footer
def footer():
    W, H = 1280, 230
    name = "VIREN PATEL"
    tagline = "BUILD · LEARN · GROW · REPEAT ∞"
    css = fonts_css(Anta=name, Mono=tagline + "© 2026 hello@patelviren.com") + f"""
.n{{font:400 176px 'Anta',sans-serif;fill:{INK};letter-spacing:-4px}}
.tg{{font:400 13px 'Mono',monospace;letter-spacing:.18em;fill:{INK}}}
.ch{{display:inline-block;transform:translateY(190px);animation:up 1s cubic-bezier(.2,.8,.2,1) forwards}}
@keyframes up{{to{{transform:none}}}}
.inf{{transform-box:fill-box;transform-origin:center;animation:spin 6s linear infinite}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
"""
    f = TTFont(FONTS["Anta"]); cmap = f.getBestCmap(); hm = f["hmtx"]; upm = f["head"].unitsPerEm
    adv = lambda ch: hm[cmap[ord(ch)]][0] * 176 / upm - 4
    total = sum(adv(c) for c in name)
    chars = ""
    x = (W - total) / 2
    for i, ch in enumerate(name):
        chars += f'<text class="n ch rm-show" x="{x:.1f}" y="212" style="animation-delay:{0.1 + i * 0.05:.2f}s">{ch}</text>'
        x += adv(ch)
    body = f"""<defs><clipPath id="c"><rect width="{W}" height="{H}" rx="28"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{GOLD}"/>
<text class="tg" x="40" y="44">{escape(tagline)}</text>
<text class="tg" x="{W - 40}" y="44" text-anchor="end">hello@patelviren.com</text>
{chars}</g>"""
    write("footer.svg", svg(W, H, "Viren Patel — Build, learn, grow, repeat", css, body))


if __name__ == "__main__":
    banner()
    marquee()
    titles = [
        ("work", "SELECTED WORK", "Real projects.", "Real impact."),
        ("stack", "TECH STACK", "Tools I love", "to work with."),
        ("journey", "MY JOURNEY", "A journey of", "continuous growth."),
        ("activity", "ACTIVITY", "Code,", "every day."),
        ("contact", "LET’S CONNECT", "Have an idea?", "Let’s build it."),
    ]
    for key, eb, main, accent in titles:
        title(f"title-{key}.svg", eb, main, accent)  # for GitHub dark mode
        title(f"title-{key}-light.svg", eb, main, accent, light=True)  # for GitHub light mode
    project("onevault.svg", "vault")
    project("chocoza.svg", "choco")
    stack()
    journey()
    button("btn-website.svg", "patelviren.com", primary=True)
    button("btn-linkedin.svg", "LinkedIn")
    button("btn-instagram.svg", "Instagram")
    button("btn-email.svg", "hello@patelviren.com")
    footer()
