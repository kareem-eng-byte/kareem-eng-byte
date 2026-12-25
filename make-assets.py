#!/usr/bin/env python3
"""Builds the SVG assets for Kareem's GitHub profile README.

Everything is a plain file in the repo: no third-party image service, so nothing
can 404 or rate-limit later. Colours are Infinity's own: navy #040A1A, cyan
#3CE9F4, blue #2B7CF6.
"""
import os

OUT = "/downloads/github-profile/assets"
os.makedirs(OUT, exist_ok=True)

NAVY = "#040A1A"
NAVY2 = "#0B1A40"
CY = "#3CE9F4"
BLUE = "#2B7CF6"
FG = "#EEF6FF"
DIM = "#A9BBDA"
FONT = "Alexandria, 'SF Arabic', Tahoma, 'Segoe UI', sans-serif"


def head(w, h):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img">'
    )


def defs(extra=""):
    return f"""<defs>
  <linearGradient id="ink" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{NAVY2}"/><stop offset="0.55" stop-color="{NAVY}"/><stop offset="1" stop-color="#071026"/>
  </linearGradient>
  <linearGradient id="cyan" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{CY}"/><stop offset="1" stop-color="{BLUE}"/>
  </linearGradient>
  <radialGradient id="glow" cx="0.15" cy="0.1" r="0.9">
    <stop offset="0" stop-color="{BLUE}" stop-opacity="0.55"/>
    <stop offset="0.55" stop-color="{BLUE}" stop-opacity="0.12"/>
    <stop offset="1" stop-color="{BLUE}" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="glow2" cx="0.95" cy="0.95" r="0.8">
    <stop offset="0" stop-color="{CY}" stop-opacity="0.4"/>
    <stop offset="1" stop-color="{CY}" stop-opacity="0"/>
  </radialGradient>
  <clipPath id="typing"><rect x="60" y="150" width="0" height="90">
    <animate attributeName="width" from="0" to="820" dur="3.2s" begin="0.6s" fill="freeze" calcMode="spline" keySplines="0.2 0.8 0.2 1"/>
  </rect></clipPath>{extra}
</defs>"""


# ---------------------------------------------------------------- banner
banner = f"""{head(1200, 380)}
{defs()}
<rect width="1200" height="380" rx="26" fill="url(#ink)"/>
<rect width="1200" height="380" rx="26" fill="url(#glow)"/>
<rect width="1200" height="380" rx="26" fill="url(#glow2)"/>
<g opacity="0.5" stroke="{CY}" stroke-opacity="0.18" stroke-width="1">
  <path d="M0 300 L1200 300"/><path d="M0 330 L1200 330"/>
</g>
<!-- the infinity mark -->
<g transform="translate(46 34)">
  <rect width="56" height="56" rx="18" fill="{CY}" fill-opacity="0.10" stroke="{CY}" stroke-opacity="0.5"/>
  <text x="28" y="42" text-anchor="middle" font-family="{FONT}" font-size="34" font-weight="800" fill="{CY}">&#8734;</text>
</g>
<text x="120" y="76" font-family="{FONT}" font-size="19" font-weight="700" fill="{CY}" letter-spacing="3">INFINITY GROUP</text>
<text x="120" y="100" font-family="{FONT}" font-size="13" fill="{DIM}" letter-spacing="2">FOUNDER &#183; ENGINEER</text>

<!-- the name, typed out -->
<g clip-path="url(#typing)">
  <text x="60" y="205" font-family="{FONT}" font-size="62" font-weight="800" fill="{FG}">Eng / Kareem Ossama</text>
</g>
<rect x="60" y="152" width="4" height="60" fill="{CY}">
  <animate attributeName="opacity" values="1;1;0;0" dur="1.05s" repeatCount="indefinite"/>
  <animate attributeName="x" from="60" to="722" dur="3.2s" begin="0.6s" fill="freeze" calcMode="spline" keySplines="0.2 0.8 0.2 1"/>
</rect>
<text x="60" y="248" font-family="{FONT}" font-size="24" fill="{DIM}">&#1605;&#1572;&#1587;&#1587; &#1573;&#1606;&#1601;&#1610;&#1606;&#1610;&#1578;&#1610; &#1580;&#1585;&#1608;&#1576; &#215; &#1605;&#1607;&#1606;&#1583;&#1587;</text>
<g transform="translate(60 286)">
  <rect width="250" height="46" rx="23" fill="{CY}" fill-opacity="0.10" stroke="{CY}" stroke-opacity="0.45"/>
  <text x="125" y="30" text-anchor="middle" font-family="{FONT}" font-size="17" fill="{CY}">&#1575;&#1604;&#1605;&#1581;&#1604;&#1577; &#1575;&#1604;&#1603;&#1576;&#1585;&#1609;&#1548; &#1605;&#1589;&#1585;</text>
</g>
<g transform="translate(330 286)">
  <rect width="290" height="46" rx="23" fill="{BLUE}" fill-opacity="0.10" stroke="{BLUE}" stroke-opacity="0.5"/>
  <text x="145" y="30" text-anchor="middle" font-family="{FONT}" font-size="17" fill="{FG}">&#1576;&#1606;&#1576;&#1606;&#1610; &#1581;&#1604;&#1608;&#1604; &#1576;&#1585;&#1605;&#1580;&#1610;&#1577; &#1608;&#1605;&#1606;&#1578;&#1580;&#1575;&#1578;</text>
</g>
<text x="1140" y="345" text-anchor="end" font-family="{FONT}" font-size="13" fill="{DIM}" opacity="0.75">infinity-group-portfolio.vercel.app</text>
</svg>
"""
open(os.path.join(OUT, "banner.svg"), "w").write(banner)


# ---------------------------------------------------------------- skills
skills_list = [
    ("HTML", "CSS"), ("JavaScript", "TypeScript"), ("React", ""), ("Node.js", ""),
    ("Java", "Android"), ("Supabase", "SQL"), ("Premiere Pro", "After Effects"), ("Photoshop", "Illustrator"),
]
# keep it to one row of six pills, two labels each where useful
pills = ["HTML · CSS · JS", "React · TypeScript", "Node.js", "Java · Android",
         "Supabase · SQL", "Premiere · After Effects", "Photoshop · Illustrator"]
w = 1200
pw, gap, x0, y0 = 214, 16, 26, 26
row2 = []
x = x0
y = y0
for p in pills:
    if x + pw > w - 26:
        x = x0
        y += 62
    row2.append((x, y, p))
    x += pw + gap
h = y + 62 + 26
skills_svg = [head(w, h), defs(), f'<rect width="{w}" height="{h}" rx="22" fill="url(#ink)"/>',
              f'<rect width="{w}" height="{h}" rx="22" fill="url(#glow)" opacity="0.55"/>']
for (px, py, label) in row2:
    skills_svg.append(
        f'<g transform="translate({px} {py})">'
        f'<rect width="{pw}" height="48" rx="24" fill="#FFFFFF" fill-opacity="0.06" stroke="{CY}" stroke-opacity="0.28"/>'
        f'<text x="{pw/2}" y="31" text-anchor="middle" font-family="{FONT}" font-size="15" fill="{FG}">{label}</text>'
        f'</g>'
    )
skills_svg.append("</svg>")
open(os.path.join(OUT, "skills.svg"), "w").write("\n".join(skills_svg))


# ---------------------------------------------------------------- stats
cards = [
    ("4", "مشاريع اتنفذت", "Shareyah · Dawini · QP School · Start2Code"),
    ("4", "مستودعات عامة على GitHub", "كود مفتوح للاطلاع"),
    ("6", "مجالات الشغل", "برمجة · تصميم · تسويق · كورسات"),
]
w = 1200
cw, gap = 372, 18
h = 170
stats = [head(w, h), defs(), f'<rect width="{w}" height="{h}" rx="22" fill="url(#ink)"/>',
         f'<rect width="{w}" height="{h}" rx="22" fill="url(#glow)" opacity="0.5"/>']
x = 26
for num, title, sub in cards:
    stats.append(f'<g transform="translate({x} 22)">')
    stats.append(f'<rect width="{cw}" height="126" rx="18" fill="#FFFFFF" fill-opacity="0.055" stroke="{CY}" stroke-opacity="0.22"/>')
    stats.append(f'<text x="{cw-24}" y="66" text-anchor="end" font-family="{FONT}" font-size="46" font-weight="800" fill="{CY}">{num}</text>')
    stats.append(f'<text x="{cw-24}" y="96" text-anchor="end" font-family="{FONT}" font-size="16" fill="{FG}">{title}</text>')
    stats.append(f'<text x="{cw-24}" y="118" text-anchor="end" font-family="{FONT}" font-size="12" fill="{DIM}">{sub}</text>')
    stats.append("</g>")
    x += cw + gap
stats.append("</svg>")
open(os.path.join(OUT, "stats.svg"), "w").write("\n".join(stats))


# ---------------------------------------------------------------- links
links = [
    ("الموقع", "infinity-group-portfolio.vercel.app", CY),
    ("YouTube", "@kareemOssama", "#FF4D4D"),
    ("Facebook", "kareem.ossama", BLUE),
    ("GitHub", "kareem-eng-byte", FG),
]
w = 1200
lw, gap = 276, 14
h = 118
out = [head(w, h), defs(), f'<rect width="{w}" height="{h}" rx="22" fill="url(#ink)"/>',
       f'<rect width="{w}" height="{h}" rx="22" fill="url(#glow2)" opacity="0.6"/>']
x = 24
for label, sub, colour in links:
    out.append(f'<g transform="translate({x} 22)">')
    out.append(f'<rect width="{lw}" height="74" rx="16" fill="#FFFFFF" fill-opacity="0.055" stroke="{colour}" stroke-opacity="0.4"/>')
    out.append(f'<circle cx="34" cy="37" r="9" fill="{colour}" fill-opacity="0.9"/>')
    out.append(f'<text x="{lw-20}" y="32" text-anchor="end" font-family="{FONT}" font-size="17" font-weight="700" fill="{FG}">{label}</text>')
    out.append(f'<text x="{lw-20}" y="55" text-anchor="end" font-family="{FONT}" font-size="12" fill="{DIM}">{sub}</text>')
    out.append("</g>")
    x += lw + gap
out.append("</svg>")
open(os.path.join(OUT, "links.svg"), "w").write("\n".join(out))

for f in sorted(os.listdir(OUT)):
    print(f, os.path.getsize(os.path.join(OUT, f)), "bytes")
