#!/usr/bin/env python3
"""Generate index.html for news-image-20261203 (Thursday 3 December 2026).

Fresh build for this edition. Layout follows the 26 Nov entry (our best
final: 72.29%, #313) + v7 rules (font floor, 1400 canvas, numbers strip,
DATE CHECK, SVG scenes, dot/coastline map). All facts come from
NEWS-RESEARCH.md in this workdir. Deterministic: no network, no clock,
no randomness — same input always produces the same HTML bytes.
"""
import math
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
COAST = os.path.expanduser(
    "~/workspace/makefun/news-image-refs/refs/"
    "natural-earth-vector/110m_physical/ne_110m_coastline.shp")

# ---- palette: cream paper, ink, navy, brick-red accent, muted gold ----
PAPER = "#FFFFFF"
PAPER_DARK = "#EEE7D4"
INK = "#141210"
NAVY = "#1B2A4A"
NAVY_SOFT = "#3A4A6E"
RED = "#A63A2A"
RED_DARK = "#8C2C1E"
GOLD = "#C89B3C"
GREY = "#6E685C"
RULE = "#B4AA94"
CAPBAR = "#181C24"
TEAL = "#2E6E66"
OLIVE = "#78783C"
SLATE = "#5A6478"
SKY_NIGHT = "#181C24"

BADGE = {
    "OFFICIAL": "#1D3557",
    "CONFIRMED": "#2A6F4E",
    "REPORTED": "#C97A1E",
    "CLAIM": "#B83227",
}
CHIP = {
    "E. EUROPE": "#3A4A6E",
    "EUROPE": "#3A4A6E",
    "MIDDLE EAST": "#B27628",
    "S. ASIA": "#5A6478",
    "E. ASIA": "#8C3C5A",
    "S.E. ASIA": "#8C5A7A",
    "AFRICA": "#78783C",
    "OCEANIA": "#96608C",
    "N. AMERICA": "#A63A2A",
    "LATIN AM.": "#2E6E66",
    "CARIBBEAN": "#2E6E66",
    "SPACE": "#181C24",
    "GLOBAL": "#6E685C",
}

# ---------------------------------------------------------------- data ----
# Cards: 13 (3 heroes + 10 grid). Body limits: heroes <= 250 chars,
# grid <= 150 chars. WHY: one short line. All numbers match
# NEWS-RESEARCH.md exactly (same denominators everywhere).
CARDS = [
    dict(num=1, region="E. EUROPE", loc="KYIV", cat="WAR IN UKRAINE",
         status="CONFIRMED", scene="mall", stat="4 KILLED",
         headline="Mall hit after all-clear: four killed inside",
         body="A Shahed drone hits the Oasis mall in Obolon after the 08:29 "
              "all-clear. Four die in the mall, one more elsewhere in Kyiv.",
         why="A daytime strike on shoppers.",
         source="REUTERS / KLITSCHKO", time="~06:30 UTC",
         lon=30.52, lat=50.45),
    dict(num=2, region="GLOBAL", loc="GLOBAL", cat="CLIMATE",
         status="OFFICIAL", scene="thermo", stat="+2.05\u00b0C",
         headline="November passes 2\u00b0C \u2014 a first",
         body="November 2026 averaged +2.05\u00b0C above pre-industrial \u2014 "
              "the first month ever past 2\u00b0C. It beat the Dec 2023 record "
              "by 0.27\u00b0C; 15 days in the month hit 2\u00b0C.",
         why="The Paris line, crossed — in a single month.",
         source="COPERNICUS / WMO", time="3 DEC",
         lon=6.14, lat=46.20),
    dict(num=3, region="S. ASIA", loc="NEW DELHI", cat="POLITICS",
         status="OFFICIAL", scene="parliament", stat="850 SEATS",
         headline="India votes a bigger parliament",
         body="The Rajya Sabha passes the 132nd Amendment Bill 177\u201365, "
              "raising the Lok Sabha maximum 550\u2192850 and state assemblies "
              "500\u2192650. Every state gains 50%; shares freeze to 2051.",
         why="The world's largest electorate redraws its own map.",
         source="BAR & BENCH / ANI", time="~09:30 UTC",
         lon=77.21, lat=28.61),
    dict(num=4, region="MIDDLE EAST", loc="GAZA", cat="WINTER STORM",
         status="REPORTED", scene="tents", stat="20,000+ TENTS",
         headline="Storm floods 20,000 tents",
         body="A winter storm floods 20,000+ tents; 67 sites hit, 4,902 "
              "families affected, a five-year-old drowns near Khan Younis. "
              "UN: 1.4M people live in tents.",
         why="Rain, not bombs, is the new threat.",
         source="MEDIA OFFICE", time="~08:49 UTC",
         lon=34.47, lat=31.50),
    dict(num=5, region="E. ASIA", loc="TIANJIN", cat="DIPLOMACY",
         status="CONFIRMED", scene="train", stat="3 DAYS",
         headline="Kim wraps up China state visit",
         body="Kim Jong Un ends his first state visit to China (1\u20133 Dec): "
              "tours Tianjin, takes a Hai River cruise, then heads home by "
              "train. He met Xi twice.",
         why="Pyongyang's first task: closer China.",
         source="REUTERS / KCNA", time="3 DEC",
         lon=117.20, lat=39.08),
    dict(num=6, region="E. ASIA", loc="SEOUL", cat="COURTS",
         status="CONFIRMED", scene="court", stat="9 YEARS",
         headline="Ex-first lady's 5 years stand",
         body="Supreme Court upholds Kim Keon Hee's 5-year term for luxury "
              "gifts \u2014 golden turtle, jewellery, $100,000 painting. With "
              "a 4-year term, total: 9 years.",
         why="Martial law's fallout, two years on.",
         source="REUTERS / AP", time="~03:15 UTC",
         lon=126.98, lat=37.57),
    dict(num=7, region="S. ASIA", loc="KATHMANDU", cat="DISASTER",
         status="OFFICIAL", scene="mountains", stat="3,915 DEAD",
         headline="Nepal names its 3,915 missing dead",
         body="NDRRMA declares 3,915 missing since the 26 Aug glacial flood "
              "dead: 3,292 Nepalis, 623 foreigners from 19 countries. Toll "
              "now 5,366.",
         why="Three months on, families get closure.",
         source="REUTERS / AP", time="~09:11 UTC",
         lon=85.32, lat=27.72),
    dict(num=8, region="SPACE", loc="SPACE", cat="SPACE",
         status="OFFICIAL", scene="clipper", stat="3,200 KM",
         headline="Clipper swings past Earth",
         body="Europa Clipper makes its closest approach at 20:14 UTC west of "
              "Africa, ~3,200 km up \u2014 the final gravity assist on its "
              "1.8-billion-mile run to Europa.",
         why="Borrowing Earth's pull for the last leg.",
         source="NASA / JPL", time="20:14 UTC",
         lon=-1.80, lat=-2.80),
    dict(num=9, region="GLOBAL", loc="MARKETS", cat="CRYPTO",
         status="REPORTED", scene="chart", stat="\u221212%",
         headline="Bitcoin dives on encryption alarm",
         body="Bitcoin falls 12% to ~$50,910, its lowest in 2+ years, after "
              "the NSA, CISA and the White House warn AI threatens today's "
              "encryption.",
         why="Crypto's foundation: codes AI can break.",
         source="DOW JONES", time="~14:15 UTC",
         lon=-74.00, lat=40.71),
    dict(num=10, region="N. AMERICA", loc="WASHINGTON", cat="ECONOMY",
         status="OFFICIAL", scene="jobs", stat="181,000",
         headline="Jobless claims hit 57-year low",
         body="US jobless claims fall 10,000 to 181,000 \u2014 the lowest since "
              "May 1969, below the 192,000 expected. ISM services grow "
              "fastest in 9 months.",
         why="The tightest US job market in 57 years.",
         source="LABOR DEPT", time="~13:30 UTC",
         lon=-77.04, lat=38.91),
    dict(num=11, region="CARIBBEAN", loc="PORT-AU-PRINCE", cat="HAITI",
         status="CONFIRMED", scene="heli", stat="2 SITES",
         headline="Troops retake Carrefour from gangs",
         body="Haitian police and coast guard, with Salvadoran troops, retake "
              "power plant and Coast Guard HQ in Carrefour. Bukele: "
              "'We're just getting started.'",
         why="First ground retaken in over two years.",
         source="REUTERS", time="01:26 UTC",
         lon=-72.34, lat=18.54),
    dict(num=12, region="S.E. ASIA", loc="WEST PAPUA", cat="UNREST",
         status="REPORTED", scene="fire", stat="37 DEAD",
         headline="37 dead in Papua unrest",
         body="At least 37 die in unrest across Indonesia's Papua region "
              "(Amnesty). A hoax that 18 students were killed in Kendari "
              "lit the fuse.",
         why="A rumour lit a region on fire.",
         source="RNZ / AMNESTY", time="3 DEC",
         lon=140.72, lat=-2.53),
    dict(num=13, region="MIDDLE EAST", loc="HORMUZ", cat="WAR AT SEA",
         status="REPORTED", scene="tanker", stat="25 SHIPS STUCK",
         headline="Missiles fly over Hormuz shipping",
         body="IRGC fires anti-ship missiles at commercial vessels "
              "05:08\u201305:18 UTC; tanker hits a sea mine and burns.",
         why="The oil chokepoint, now a missile zone.",
         source="REUTERS / IRGC", time="05:08 UTC",
         lon=56.50, lat=26.50),
]

# ALSO items, priority order (strongest first). The build trims from the
# bottom when the page overflows; region-critical items sit at the top.
# Each item: one line, <= 100 chars including the number + source.
ALSO = [
    ("NYALA, SUDAN", "UN guesthouse hit.", "UN / AFP", "AFRICA"),
    ("CARACAS", "González ends exile.", "AL JAZEERA", "LATIN AM."),
    ("COPENHAGEN/PARIS", "Pact.", "JUST SECURITY", "EUROPE"),
    ("OSLO", "Norway ousts Nobel chair.", "REUTERS", "EUROPE"),
    ("SUVA", "Cyclone Xavier re-forms.", "RNZ", "OCEANIA"),
    ("RIYADH", "Debris hits tower; 4 hurt.", "REUTERS", "MIDDLE EAST"),
    ("ODESA", "Russia hits 2 vessels.", "REUTERS", "E. EUROPE"),
    ("WASHINGTON", "Huang: chips smuggled.", "CNBC", "N. AMERICA"),
    ("WASHINGTON", "Big Tech backs NSA.", "NATURE", "N. AMERICA"),
    ("GAZA", "500 troops could enter Rafah.", "REUTERS", "MIDDLE EAST"),
    ("GAZA", "Hospitals ration fuel.", "AL JAZEERA", "MIDDLE EAST"),
    ("BEIRUT", "Clashes enter a third day.", "AL JAZEERA", "MIDDLE EAST"),
    ("BERLIN", "Summons Russian envoy.", "REUTERS", "EUROPE"),
    ("BRUSSELS", "EU tightens Russian visas.", "REUTERS", "EUROPE"),
    ("LONDON/PARIS", "Fake call rejected.", "REUTERS", "EUROPE"),
    ("JERUSALEM", "Eisenkot to unseat Netanyahu.", "NYT", "MIDDLE EAST"),
    ("ISRAEL", "Arrow-4 test succeeds.", "REUTERS", "MIDDLE EAST"),
    ("VATICAN", "Pope decries church arson.", "REUTERS", "EUROPE"),
    ("OTTAWA", "Canada to miss 2030 target.", "CP", "N. AMERICA"),
    ("LILLE", "Lille stun Bayern 2–1.", "BBC", "EUROPE"),
    ("PRAGUE", "Bournemouth win 3–1 at Sparta.", "BBC", "EUROPE"),
    ("LEIPZIG", "Leipzig beat Lens 3–1.", "BBC", "EUROPE"),
]

NUMBERS = [
    ("4", "KILLED IN KYIV MALL STRIKE"),
    ("+2.05\u00b0C", "NOVEMBER, FIRST MONTH PAST 2\u00b0C"),
    ("550\u2192850", "INDIA LOK SABHA SEATS"),
    ("181,000", "US JOBLESS CLAIMS, 57-YR LOW"),
    ("3,915", "NEPAL MISSING DECLARED DEAD"),
    ("20,000+", "GAZA TENTS FLOODED"),
]

TIMELINE = ("01:26 Carrefour helicopters \u00b7 03:15 Seoul ruling \u00b7 "
            "05:08 Hormuz missiles \u00b7 20:14 Clipper flyby")

DATECHECK = ("24 killed in Kyiv \u2014 opera-house strike, Tue 2 Dec \u00b7 "
             "224 dead off Mauritania \u2014 boat capsized Tue 1 Dec \u00b7 "
             "Buffett, 96, and Caine, 93, died Tue 1 Dec \u00b7 Spain voted "
             "Sun 29 Nov \u00b7 Duterte ICC trial Mon 30 Nov \u00b7 Estonia shut "
             "its Russia border Mon 1 Dec \u00b7 Papua toll update (62 dead) "
             "\u2014 Fri 4 Dec police update, not 3 Dec \u00b7 PSG 2\u20132 Roma, "
             "Thu 26 Nov \u00b7 Polar Star sailed Tue 1 Dec \u00b7 Senate "
             "Iran-funds move, Mon 1 Dec")

SUBHEAD = ("Kyiv mall hit after the all-clear \u00b7 November passes 2\u00b0C "
           "\u00b7 India votes an 850-seat house")

# ------------------------------------------------------------- SVG scenes --
# Flat vector illustrations drawn in code (no AI, no raster). Each takes
# (w, h) in px and draws in that box. No text inside scenes — numbers go
# in HTML stat badges so nothing can garble.
def _svg_open(w, h):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" '
            'viewBox="0 0 %d %d" preserveAspectRatio="xMidYMid slice">'
            % (w, h, w, h))


def _lg(gid, stops, vertical=True):
    """linearGradient defs, 2-3 stops. IDs are unique per scene name."""
    x2, y2 = ("0", "1") if vertical else ("1", "0")
    inner = "".join(
        '<stop offset="%s" stop-color="%s"/>' % (o, c) for o, c in stops)
    return ('<defs><linearGradient id="%s" x1="0" y1="0" x2="%s" y2="%s">%s'
            '</linearGradient></defs>' % (gid, x2, y2, inner))


def scene_mall(w, h):
    # Dusk sky gradient, skyline silhouettes, mall with lit windows,
    # layered fire + smoke plume, red truck, contact shadow.
    s = [_svg_open(w, h),
         _lg("gmall-sky", (("0", "#BFD3E6"), ("0.7", "#E8DCC4"),
                           ("1", "#F2D9B0"))),
         f'<rect width="{w}" height="{h}" fill="url(#gmall-sky)"/>']
    # far skyline silhouettes
    for bx, bw, bh in ((0.02, 0.10, 0.34), (0.13, 0.08, 0.26),
                       (0.82, 0.09, 0.30), (0.90, 0.08, 0.22)):
        s.append(f'<rect x="{int(w * bx)}" y="{int(h * (0.68 - bh))}" width="{int(w * bw)}" height="{int(h * bh)}" fill="#5A6A80" opacity="0.55"/>')
    # mall block: cream facade, navy roof band, shadow at base
    s.append(f'<rect x="{int(w * 0.24)}" y="{int(h * 0.30)}" width="{int(w * 0.56)}" height="{int(h * 0.52)}" fill="#F2EAD8" stroke="#8C7A5A" stroke-width="2"/>')
    s.append(f'<rect x="{int(w * 0.24)}" y="{int(h * 0.30)}" width="{int(w * 0.56)}" height="{int(h * 0.06)}" fill="#1B2A4A"/>')
    s.append(f'<rect x="{int(w * 0.24)}" y="{int(h * 0.78)}" width="{int(w * 0.56)}" height="{int(h * 0.04)}" fill="#2A2A26" opacity="0.35"/>')
    # windows: 2 rows x 7 cols, blue glass, some lit gold
    for i in range(7):
        for j in range(2):
            x = int(w * (0.27 + i * 0.073))
            y = int(h * (0.42 + j * 0.17))
            col = "#E8B84B" if (i + j * 2) % 4 == 0 else "#4A6A8A"
            s.append(f'<rect x="{x}" y="{y}" width="{int(w * 0.05)}" height="{int(h * 0.10)}" fill="{col}" stroke="#F6F1E3" stroke-width="1"/>')
    # entrance: glass doors centre
    s.append(f'<rect x="{int(w * 0.485)}" y="{int(h * 0.60)}" width="{int(w * 0.07)}" height="{int(h * 0.22)}" fill="#2E4A6A" stroke="#F6F1E3" stroke-width="1"/>')
    s.append(f'<line x1="{int(w * 0.52)}" y1="{int(h * 0.60)}" x2="{int(w * 0.52)}" y2="{int(h * 0.82)}" stroke="#F6F1E3" stroke-width="1"/>')
    # fire glow behind flames + layered flame on the roof
    s.append(f'<circle cx="{int(w * 0.68)}" cy="{int(h * 0.26)}" r="{int(w * 0.06)}" fill="#D97B2E" opacity="0.35"/>')
    s.append(f'<polygon points="{int(w * 0.63)},{int(h * 0.32)} {int(w * 0.66)},{int(h * 0.08)} {int(w * 0.70)},{int(h * 0.18)} {int(w * 0.73)},{int(h * 0.32)}" fill="#D94F1E"/>')
    s.append(f'<polygon points="{int(w * 0.655)},{int(h * 0.32)} {int(w * 0.68)},{int(h * 0.14)} {int(w * 0.705)},{int(h * 0.32)}" fill="#F08A1D"/>')
    s.append(f'<polygon points="{int(w * 0.67)},{int(h * 0.32)} {int(w * 0.685)},{int(h * 0.20)} {int(w * 0.70)},{int(h * 0.32)}" fill="#FFF3C4"/>')
    # smoke plume: layered grey circles rising left
    for sx, sy, sr, op in ((0.66, 0.10, 0.028, 0.55), (0.63, 0.04, 0.038, 0.4),
                           (0.59, 0.01, 0.045, 0.28), (0.55, 0.05, 0.03, 0.2)):
        s.append(f'<circle cx="{int(w * sx)}" cy="{int(h * sy)}" r="{int(w * sr)}" fill="#6E685C" opacity="{op}"/>')
    # red truck, bottom-left, with wheels + contact shadow
    s.append(f'<ellipse cx="{int(w * 0.11)}" cy="{int(h * 0.88)}" rx="{int(w * 0.09)}" ry="{int(h * 0.03)}" fill="#141210" opacity="0.3"/>')
    s.append(f'<rect x="{int(w * 0.04)}" y="{int(h * 0.72)}" width="{int(w * 0.09)}" height="{int(h * 0.13)}" fill="#F6F1E3" stroke="#8C7A5A" stroke-width="1"/>')
    s.append(f'<rect x="{int(w * 0.13)}" y="{int(h * 0.75)}" width="{int(w * 0.05)}" height="{int(h * 0.10)}" fill="#B83227"/>')
    s.append(f'<rect x="{int(w * 0.145)}" y="{int(h * 0.76)}" width="{int(w * 0.025)}" height="{int(h * 0.05)}" fill="#4A6A8A"/>')
    for wx in (0.065, 0.155):
        s.append(f'<circle cx="{int(w * wx)}" cy="{int(h * 0.87)}" r="{int(h * 0.035)}" fill="#141210"/>')
    # ground strip
    s.append(f'<rect x="0" y="{int(h * 0.90)}" width="{w}" height="{int(h * 0.10)}" fill="#2A2A26"/>')
    s.append(f'<rect x="0" y="{int(h * 0.90)}" width="{w}" height="2" fill="#C89B3C" opacity="0.6"/>')
    s.append('</svg>')
    return "".join(s)


def scene_thermo(w, h):
    # Navy night bg, gradient bar chart (cool -> hot), dashed 2C line,
    # big red thermometer with highlight + bulb shading.
    s = [_svg_open(w, h),
         _lg("gthermo-bg", (("0", "#22304F"), ("1", "#101828"))),
         f'<rect width="{w}" height="{h}" fill="url(#gthermo-bg)"/>']
    bars = ["#4A7BA6", "#5A8A8A", "#6A9A6A", "#8AA84B", "#C89B3C",
            "#D9A03C", "#D97B2E", "#D95A28", "#D21F12"]
    for i, col in enumerate(bars):
        bh = 0.16 + i * 0.042
        x = int(w * (0.05 + i * 0.085))
        y = int(h * (0.86 - bh))
        s.append(f'<rect x="{x}" y="{y}" width="{int(w * 0.06)}" height="{int(h * bh)}" fill="{col}"/>')
        s.append(f'<rect x="{x}" y="{y}" width="{int(w * 0.06)}" height="{int(h * 0.02)}" fill="#FFFFFF" opacity="0.35"/>')
    # baseline + dashed 2C line
    s.append(f'<line x1="{int(w * 0.03)}" y1="{int(h * 0.86)}" x2="{int(w * 0.84)}" y2="{int(h * 0.86)}" stroke="#F6F1E3" stroke-width="2" opacity="0.7"/>')
    s.append(f'<line x1="{int(w * 0.03)}" y1="{int(h * 0.16)}" x2="{int(w * 0.84)}" y2="{int(h * 0.16)}" stroke="#F6F1E3" stroke-width="2" stroke-dasharray="7 5" opacity="0.6"/>')
    # sun glow top-right
    s.append(f'<circle cx="{int(w * 0.92)}" cy="{int(h * 0.16)}" r="{int(w * 0.05)}" fill="#C89B3C" opacity="0.4"/>')
    s.append(f'<circle cx="{int(w * 0.92)}" cy="{int(h * 0.16)}" r="{int(w * 0.028)}" fill="#E8B84B"/>')
    # thermometer: white tube, red mercury, highlight stripe, bulb
    s.append(f'<rect x="{int(w * 0.865)}" y="{int(h * 0.10)}" width="{int(w * 0.045)}" height="{int(h * 0.56)}" rx="{int(w * 0.022)}" fill="#FFFFFF" stroke="#F6F1E3" stroke-width="2"/>')
    s.append(f'<rect x="{int(w * 0.875)}" y="{int(h * 0.14)}" width="{int(w * 0.025)}" height="{int(h * 0.52)}" fill="#D21F12"/>')
    s.append(f'<rect x="{int(w * 0.878)}" y="{int(h * 0.14)}" width="{int(w * 0.008)}" height="{int(h * 0.52)}" fill="#FFFFFF" opacity="0.55"/>')
    s.append(f'<circle cx="{int(w * 0.8875)}" cy="{int(h * 0.74)}" r="{int(w * 0.038)}" fill="#D21F12"/>')
    s.append(f'<circle cx="{int(w * 0.88)}" cy="{int(h * 0.72)}" r="{int(w * 0.014)}" fill="#FF7A6A" opacity="0.8"/>')
    for ty in (0.20, 0.38, 0.56):
        s.append(f'<line x1="{int(w * 0.915)}" y1="{int(h * ty)}" x2="{int(w * 0.945)}" y2="{int(h * ty)}" stroke="#F6F1E3" stroke-width="3"/>')
    s.append('</svg>')
    return "".join(s)


def scene_parliament(w, h):
    # Navy bg, beige domed parliament with columns + steps, gold glow,
    # hemicycle seat dots with faint arcs + podium.
    s = [_svg_open(w, h),
         _lg("gparl-bg", (("0", "#22304F"), ("1", "#0F1830"))),
         f'<rect width="{w}" height="{h}" fill="url(#gparl-bg)"/>']
    # glow behind the dome
    s.append(f'<circle cx="{int(w * 0.22)}" cy="{int(h * 0.42)}" r="{int(w * 0.13)}" fill="#C89B3C" opacity="0.14"/>')
    # dome + drum + columns + steps
    s.append(f'<path d="M {int(w * 0.10)} {int(h * 0.44)} A {int(w * 0.11)} {int(h * 0.30)} 0 0 1 {int(w * 0.32)} {int(h * 0.44)} Z" fill="#E3D3A8" stroke="#C9B57E" stroke-width="2"/>')
    s.append(f'<rect x="{int(w * 0.095)}" y="{int(h * 0.44)}" width="{int(w * 0.23)}" height="{int(h * 0.05)}" fill="#C9B57E"/>')
    for i in range(5):
        x = int(w * (0.105 + i * 0.042))
        s.append(f'<rect x="{x}" y="{int(h * 0.49)}" width="{int(w * 0.022)}" height="{int(h * 0.22)}" fill="#EFE6C8" stroke="#C9B57E" stroke-width="1"/>')
        s.append(f'<rect x="{x + int(w * 0.014)}" y="{int(h * 0.49)}" width="{int(w * 0.008)}" height="{int(h * 0.22)}" fill="#C9B57E" opacity="0.7"/>')
    s.append(f'<rect x="{int(w * 0.08)}" y="{int(h * 0.71)}" width="{int(w * 0.26)}" height="{int(h * 0.05)}" fill="#C9B57E"/>')
    s.append(f'<rect x="{int(w * 0.06)}" y="{int(h * 0.76)}" width="{int(w * 0.30)}" height="{int(h * 0.05)}" fill="#A68B4E"/>')
    s.append(f'<rect x="{int(w * 0.04)}" y="{int(h * 0.81)}" width="{int(w * 0.34)}" height="{int(h * 0.05)}" fill="#8C7440"/>')
    # finial + tiny flag
    s.append(f'<line x1="{int(w * 0.21)}" y1="{int(h * 0.14)}" x2="{int(w * 0.21)}" y2="{int(h * 0.02)}" stroke="#C89B3C" stroke-width="2"/>')
    s.append(f'<polygon points="{int(w * 0.21)},{int(h * 0.02)} {int(w * 0.26)},{int(h * 0.06)} {int(w * 0.21)},{int(h * 0.10)}" fill="#D97B2E"/>')
    # hemicycle: faint arcs + seat dots
    cx, cy = w * 0.68, h * 0.95
    for ring, n in ((0.62, 13), (0.44, 11), (0.27, 9)):
        s.append(f'<path d="M {int(cx - ring * w * 0.42)} {int(cy)} A {int(ring * w * 0.42)} {int(ring * h * 0.72)} 0 0 1 {int(cx + ring * w * 0.42)} {int(cy)}" fill="none" stroke="#F6F1E3" stroke-width="1" opacity="0.18"/>')
        for i in range(n):
            ang = math.pi * (1 - i / (n - 1))
            x = cx + ring * w * 0.42 * math.cos(ang)
            y = cy - ring * h * 0.72 * math.sin(ang)
            col = "#C89B3C" if i % 4 == 0 else ("#7A93B8" if i % 3 == 0 else "#F6F1E3")
            s.append(f'<circle cx="{int(x)}" cy="{int(y)}" r="{max(3, int(h * 0.05))}" fill="{col}"/>')
    # podium with shadow
    s.append(f'<ellipse cx="{int(w * 0.68)}" cy="{int(h * 0.92)}" rx="{int(w * 0.07)}" ry="{int(h * 0.03)}" fill="#141210" opacity="0.4"/>')
    s.append(f'<rect x="{int(w * 0.63)}" y="{int(h * 0.78)}" width="{int(w * 0.10)}" height="{int(h * 0.13)}" fill="#C89B3C"/>')
    s.append(f'<rect x="{int(w * 0.63)}" y="{int(h * 0.78)}" width="{int(w * 0.10)}" height="{int(h * 0.03)}" fill="#E8C87A"/>')
    s.append('</svg>')
    return "".join(s)


def scene_tents(w, h):
    # Overcast gradient, far hills, two-tone tents with guy-lines and
    # contact shadows, slanted rain, wet ground with sky-reflecting puddles.
    s = [_svg_open(w, h),
         _lg("gtents-sky", (("0", "#AEBFCF"), ("0.65", "#C9D2D8"),
                            ("1", "#DDE3E6"))),
         f'<rect width="{w}" height="{h}" fill="url(#gtents-sky)"/>']
    # far hills
    s.append(f'<polygon points="0,{int(h * 0.62)} {int(w * 0.22)},{int(h * 0.34)} {int(w * 0.45)},{int(h * 0.62)}" fill="#8AA3BC" opacity="0.55"/>')
    s.append(f'<polygon points="{int(w * 0.55)},{int(h * 0.62)} {int(w * 0.78)},{int(h * 0.28)} {int(w * 1.0)},{int(h * 0.62)}" fill="#7A93AC" opacity="0.5"/>')
    # wet ground
    s.append(f'<rect x="0" y="{int(h * 0.62)}" width="{w}" height="{int(h * 0.38)}" fill="#4A5568"/>')
    s.append(f'<rect x="0" y="{int(h * 0.62)}" width="{w}" height="{int(h * 0.03)}" fill="#6E7A8C"/>')
    # tents: two-tone faces + poles + shadows
    for tx, tw, c1, c2 in ((0.05, 0.26, "#F6F1E3", "#CFC4A8"),
                           (0.37, 0.30, "#E8C87A", "#B89A4E"),
                           (0.71, 0.24, "#EFE6C8", "#CFC4A8")):
        x0, x1 = int(w * tx), int(w * (tx + tw))
        xm = (x0 + x1) // 2
        s.append(f'<ellipse cx="{xm}" cy="{int(h * 0.82)}" rx="{int(w * tw * 0.62)}" ry="{int(h * 0.035)}" fill="#141210" opacity="0.3"/>')
        s.append(f'<polygon points="{x0},{int(h * 0.80)} {xm},{int(h * 0.30)} {xm},{int(h * 0.80)}" fill="{c1}"/>')
        s.append(f'<polygon points="{xm},{int(h * 0.30)} {x1},{int(h * 0.80)} {xm},{int(h * 0.80)}" fill="{c2}"/>')
        s.append(f'<line x1="{xm}" y1="{int(h * 0.30)}" x2="{xm}" y2="{int(h * 0.80)}" stroke="#141210" stroke-width="2"/>')
        s.append(f'<line x1="{xm}" y1="{int(h * 0.30)}" x2="{int(w * (tx - 0.03))}" y2="{int(h * 0.80)}" stroke="#141210" stroke-width="1" opacity="0.6"/>')
        s.append(f'<line x1="{xm}" y1="{int(h * 0.30)}" x2="{int(w * (tx + tw + 0.03))}" y2="{int(h * 0.80)}" stroke="#141210" stroke-width="1" opacity="0.6"/>')
    # puddles reflecting the sky
    for px, pw in ((0.16, 0.16), (0.55, 0.22), (0.86, 0.12)):
        s.append(f'<ellipse cx="{int(w * px)}" cy="{int(h * 0.90)}" rx="{int(w * pw)}" ry="{int(h * 0.04)}" fill="#AEBFCF" opacity="0.65"/>')
    # rain streaks, slanted, varying opacity
    for i in range(12):
        x = int(w * (0.04 + i * 0.08))
        op = 0.35 + (i % 3) * 0.12
        s.append(f'<line x1="{x}" y1="{int(h * 0.04)}" x2="{x - 5}" y2="{int(h * 0.20)}" stroke="#F6F1E3" stroke-width="2" opacity="{op}"/>')
    s.append('</svg>')
    return "".join(s)


def scene_train(w, h):
    # Morning sky gradient + sun glow, two-tone port cranes, shaded
    # high-speed train with windows + headlight, river with wave lines.
    s = [_svg_open(w, h),
         _lg("gtrain-sky", (("0", "#C7D9EA"), ("0.6", "#EFE7CE"),
                            ("1", "#F4EAD2"))),
         f'<rect width="{w}" height="{h}" fill="url(#gtrain-sky)"/>']
    s.append(f'<circle cx="{int(w * 0.88)}" cy="{int(h * 0.16)}" r="{int(w * 0.05)}" fill="#E8B84B" opacity="0.45"/>')
    s.append(f'<circle cx="{int(w * 0.88)}" cy="{int(h * 0.16)}" r="{int(w * 0.026)}" fill="#F5C542"/>')
    # cranes, two-tone
    for cx in (0.10, 0.28):
        x = int(w * cx)
        s.append(f'<line x1="{x}" y1="{int(h * 0.06)}" x2="{x}" y2="{int(h * 0.68)}" stroke="#1B2A4A" stroke-width="4"/>')
        s.append(f'<line x1="{x}" y1="{int(h * 0.10)}" x2="{x + int(w * 0.13)}" y2="{int(h * 0.28)}" stroke="#3A4A6E" stroke-width="4"/>')
        s.append(f'<line x1="{x + int(w * 0.13)}" y1="{int(h * 0.28)}" x2="{x + int(w * 0.13)}" y2="{int(h * 0.68)}" stroke="#1B2A4A" stroke-width="2"/>')
        s.append(f'<line x1="{x + int(w * 0.13)}" y1="{int(h * 0.28)}" x2="{x + int(w * 0.13)}" y2="{int(h * 0.40)}" stroke="#141210" stroke-width="1"/>')
        s.append(f'<rect x="{x + int(w * 0.115)}" y="{int(h * 0.40)}" width="{int(w * 0.03)}" height="{int(h * 0.05)}" fill="#B23A28"/>')
    # river band
    s.append(f'<rect x="0" y="{int(h * 0.68)}" width="{w}" height="{int(h * 0.32)}" fill="#3A6A8A"/>')
    s.append(f'<rect x="0" y="{int(h * 0.68)}" width="{w}" height="{int(h * 0.03)}" fill="#5A8AAA"/>')
    # train body: silver with red stripe, shaded nose, windows, shadow
    s.append(f'<ellipse cx="{int(w * 0.70)}" cy="{int(h * 0.70)}" rx="{int(w * 0.24)}" ry="{int(h * 0.03)}" fill="#141210" opacity="0.25"/>')
    s.append(f'<rect x="{int(w * 0.47)}" y="{int(h * 0.40)}" width="{int(w * 0.49)}" height="{int(h * 0.26)}" rx="{int(h * 0.09)}" fill="#EDEDE8" stroke="#1B2A4A" stroke-width="2"/>')
    s.append(f'<rect x="{int(w * 0.47)}" y="{int(h * 0.58)}" width="{int(w * 0.49)}" height="{int(h * 0.08)}" fill="#C9C9C2"/>')
    s.append(f'<rect x="{int(w * 0.47)}" y="{int(h * 0.50)}" width="{int(w * 0.49)}" height="{int(h * 0.05)}" fill="#B23A28"/>')
    for i in range(5):
        s.append(f'<rect x="{int(w * (0.51 + i * 0.085))}" y="{int(h * 0.43)}" width="{int(w * 0.05)}" height="{int(h * 0.06)}" fill="#1B2A4A"/>')
    # nose headlight + windshield
    s.append(f'<polygon points="{int(w * 0.96)},{int(h * 0.46)} {int(w * 0.99)},{int(h * 0.53)} {int(w * 0.96)},{int(h * 0.60)}" fill="#2E4A6A"/>')
    s.append(f'<circle cx="{int(w * 0.955)}" cy="{int(h * 0.53)}" r="{int(h * 0.025)}" fill="#F5C542"/>')
    # river wave lines
    for i in range(3):
        s.append(f'<line x1="{int(w * 0.06)}" y1="{int(h * (0.78 + i * 0.07))}" x2="{int(w * 0.40)}" y2="{int(h * (0.78 + i * 0.07))}" stroke="#F6F1E3" stroke-width="2" opacity="0.7"/>')
    s.append('</svg>')
    return "".join(s)


def scene_court(w, h):
    # Pale morning sky, courthouse with shaded columns, gold scales,
    # stepped base with shadows, bushes + ground shadow.
    s = [_svg_open(w, h),
         _lg("gcourt-sky", (("0", "#D5DEEA"), ("0.6", "#EFE7CE"),
                            ("1", "#F2E8D5"))),
         f'<rect width="{w}" height="{h}" fill="url(#gcourt-sky)"/>']
    # bushes at the sides
    for bx in (0.02, 0.90):
        s.append(f'<circle cx="{int(w * bx)}" cy="{int(h * 0.78)}" r="{int(w * 0.05)}" fill="#2E6E4A"/>')
        s.append(f'<circle cx="{int(w * (bx + 0.04))}" cy="{int(h * 0.80)}" r="{int(w * 0.035)}" fill="#3A7A58"/>')
    # ground shadow
    s.append(f'<ellipse cx="{int(w * 0.50)}" cy="{int(h * 0.92)}" rx="{int(w * 0.42)}" ry="{int(h * 0.03)}" fill="#141210" opacity="0.2"/>')
    # pediment + scales emblem
    s.append(f'<polygon points="{int(w * 0.06)},{int(h * 0.32)} {int(w * 0.50)},{int(h * 0.08)} {int(w * 0.94)},{int(h * 0.32)}" fill="#1B2A4A"/>')
    s.append(f'<polygon points="{int(w * 0.10)},{int(h * 0.30)} {int(w * 0.50)},{int(h * 0.12)} {int(w * 0.90)},{int(h * 0.30)}" fill="#2E3D5C"/>')
    s.append(f'<circle cx="{int(w * 0.50)}" cy="{int(h * 0.21)}" r="{int(h * 0.045)}" fill="#C89B3C"/>')
    s.append(f'<line x1="{int(w * 0.46)}" y1="{int(h * 0.21)}" x2="{int(w * 0.54)}" y2="{int(h * 0.21)}" stroke="#C89B3C" stroke-width="2"/>')
    s.append(f'<rect x="{int(w * 0.10)}" y="{int(h * 0.32)}" width="{int(w * 0.80)}" height="{int(h * 0.05)}" fill="#1B2A4A"/>')
    # columns: cream face + shaded side
    for i in range(5):
        x = int(w * (0.14 + i * 0.155))
        s.append(f'<rect x="{x}" y="{int(h * 0.37)}" width="{int(w * 0.07)}" height="{int(h * 0.40)}" fill="#F6F1E3" stroke="#1B2A4A" stroke-width="2"/>')
        s.append(f'<rect x="{x + int(w * 0.05)}" y="{int(h * 0.37)}" width="{int(w * 0.02)}" height="{int(h * 0.40)}" fill="#CFC4A8"/>')
    # door with gold handle + base + steps
    s.append(f'<rect x="{int(w * 0.455)}" y="{int(h * 0.55)}" width="{int(w * 0.09)}" height="{int(h * 0.22)}" fill="#2E3D5C"/>')
    s.append(f'<circle cx="{int(w * 0.52)}" cy="{int(h * 0.66)}" r="{int(h * 0.02)}" fill="#C89B3C"/>')
    s.append(f'<rect x="{int(w * 0.10)}" y="{int(h * 0.77)}" width="{int(w * 0.80)}" height="{int(h * 0.05)}" fill="#1B2A4A"/>')
    s.append(f'<rect x="{int(w * 0.06)}" y="{int(h * 0.82)}" width="{int(w * 0.88)}" height="{int(h * 0.05)}" fill="#3A4A6E"/>')
    s.append(f'<rect x="{int(w * 0.02)}" y="{int(h * 0.87)}" width="{int(w * 0.96)}" height="{int(h * 0.05)}" fill="#5A6478"/>')
    s.append('</svg>')
    return "".join(s)


def scene_mountains(w, h):
    # Blue sky gradient + sun + clouds, two mountain ranges with
    # shaded snow caps, green valley, winding river, red-roof houses.
    s = [_svg_open(w, h),
         _lg("gmt-sky", (("0", "#A9C2DC"), ("0.6", "#D5E2EE"),
                         ("1", "#E9EFF4"))),
         f'<rect width="{w}" height="{h}" fill="url(#gmt-sky)"/>']
    s.append(f'<circle cx="{int(w * 0.12)}" cy="{int(h * 0.14)}" r="{int(w * 0.035)}" fill="#F5C542" opacity="0.7"/>')
    s.append(f'<circle cx="{int(w * 0.12)}" cy="{int(h * 0.14)}" r="{int(w * 0.06)}" fill="#F5C542" opacity="0.25"/>')
    for cx, cy, cw in ((0.62, 0.10, 0.16), (0.82, 0.20, 0.12)):
        s.append(f'<ellipse cx="{int(w * cx)}" cy="{int(h * cy)}" rx="{int(w * cw)}" ry="{int(h * 0.05)}" fill="#FFFFFF" opacity="0.75"/>')
    # far range (lighter)
    s.append(f'<polygon points="0,{int(h * 0.72)} {int(w * 0.20)},{int(h * 0.22)} {int(w * 0.38)},{int(h * 0.72)}" fill="#8AA3BC"/>')
    s.append(f'<polygon points="{int(w * 0.55)},{int(h * 0.72)} {int(w * 0.74)},{int(h * 0.16)} {int(w * 0.95)},{int(h * 0.72)}" fill="#7A93AC"/>')
    # near range (darker) with snow caps + snow shading
    s.append(f'<polygon points="{int(w * 0.30)},{int(h * 0.74)} {int(w * 0.48)},{int(h * 0.10)} {int(w * 0.68)},{int(h * 0.74)}" fill="#5A7290"/>')
    s.append(f'<polygon points="{int(w * 0.42)},{int(h * 0.30)} {int(w * 0.48)},{int(h * 0.10)} {int(w * 0.54)},{int(h * 0.30)} {int(w * 0.51)},{int(h * 0.38)} {int(w * 0.45)},{int(h * 0.34)}" fill="#FFFFFF"/>')
    s.append(f'<polygon points="{int(w * 0.48)},{int(h * 0.10)} {int(w * 0.54)},{int(h * 0.30)} {int(w * 0.51)},{int(h * 0.38)}" fill="#C9D6E4"/>')
    s.append(f'<polygon points="{int(w * 0.08)},{int(h * 0.74)} {int(w * 0.20)},{int(h * 0.30)} {int(w * 0.30)},{int(h * 0.74)}" fill="#6E86A4"/>')
    s.append(f'<polygon points="{int(w * 0.16)},{int(h * 0.42)} {int(w * 0.20)},{int(h * 0.30)} {int(w * 0.24)},{int(h * 0.42)}" fill="#FFFFFF"/>')
    # valley + river + houses + trees
    s.append(f'<rect x="0" y="{int(h * 0.74)}" width="{w}" height="{int(h * 0.26)}" fill="#2E6E66"/>')
    s.append(f'<polyline points="{int(w * 0.48)},{int(h * 0.74)} {int(w * 0.54)},{int(h * 0.82)} {int(w * 0.47)},{int(h * 0.90)} {int(w * 0.55)},{int(h * 0.99)}" fill="none" stroke="#BFD9E8" stroke-width="4"/>')
    for hx in (0.08, 0.22):
        s.append(f'<rect x="{int(w * hx)}" y="{int(h * 0.80)}" width="{int(w * 0.07)}" height="{int(h * 0.10)}" fill="#F2EAD8"/>')
        s.append(f'<polygon points="{int(w * (hx - 0.01))},{int(h * 0.80)} {int(w * (hx + 0.035))},{int(h * 0.72)} {int(w * (hx + 0.08))},{int(h * 0.80)}" fill="#B23A28"/>')
    for tx in (0.78, 0.88):
        s.append(f'<polygon points="{int(w * tx)},{int(h * 0.90)} {int(w * (tx + 0.02))},{int(h * 0.76)} {int(w * (tx + 0.04))},{int(h * 0.90)}" fill="#1E4A3A"/>')
    s.append('</svg>')
    return "".join(s)


def scene_clipper(w, h):
    # Deep-space gradient, stars, Earth limb with atmosphere glow,
    # gold spacecraft with panel grids + dish, orange planet, trail.
    s = [_svg_open(w, h),
         _lg("gclip-bg", (("0", "#101828"), ("1", "#2A3550"))),
         f'<rect width="{w}" height="{h}" fill="url(#gclip-bg)"/>']
    for sx, sy, sr, op in ((0.08, 0.12, 2, 0.9), (0.20, 0.06, 1, 0.6),
                           (0.32, 0.20, 2, 0.8), (0.58, 0.08, 1, 0.6),
                           (0.72, 0.16, 2, 0.9), (0.88, 0.06, 1, 0.7),
                           (0.50, 0.26, 1, 0.5), (0.12, 0.38, 1, 0.5),
                           (0.95, 0.30, 2, 0.8), (0.42, 0.10, 1, 0.6)):
        s.append(f'<circle cx="{int(w * sx)}" cy="{int(h * sy)}" r="{max(1, int(sr))}" fill="#F6F1E3" opacity="{op}"/>')
    # orange planet (Jupiter) top-right with bands
    s.append(f'<circle cx="{int(w * 0.90)}" cy="{int(h * 0.22)}" r="{int(w * 0.045)}" fill="#C98A4B"/>')
    s.append(f'<rect x="{int(w * 0.855)}" y="{int(h * 0.19)}" width="{int(w * 0.09)}" height="{int(h * 0.02)}" fill="#A66A35" opacity="0.8"/>')
    s.append(f'<rect x="{int(w * 0.855)}" y="{int(h * 0.25)}" width="{int(w * 0.09)}" height="{int(h * 0.015)}" fill="#E8B84B" opacity="0.7"/>')
    # Earth limb: glow + disc + land patches + atmosphere arc
    s.append(f'<circle cx="{int(w * 0.50)}" cy="{int(h * 1.92)}" r="{int(w * 0.58)}" fill="#2E6E8A" opacity="0.35"/>')
    s.append(f'<circle cx="{int(w * 0.50)}" cy="{int(h * 1.95)}" r="{int(w * 0.55)}" fill="#2E6E66"/>')
    s.append(f'<ellipse cx="{int(w * 0.38)}" cy="{int(h * 1.52)}" rx="{int(w * 0.12)}" ry="{int(h * 0.10)}" fill="#3A7A58" opacity="0.8"/>')
    s.append(f'<ellipse cx="{int(w * 0.66)}" cy="{int(h * 1.60)}" rx="{int(w * 0.09)}" ry="{int(h * 0.08)}" fill="#3A7A58" opacity="0.7"/>')
    s.append(f'<path d="M {int(w * 0.02)} {int(h * 0.94)} A {int(w * 0.55)} {int(w * 0.55)} 0 0 1 {int(w * 0.98)} {int(h * 0.94)}" fill="none" stroke="#BFD9E8" stroke-width="3" opacity="0.85"/>')
    # spacecraft: gold bus with shading, blue panels with grids, dish
    s.append(f'<rect x="{int(w * 0.10)}" y="{int(h * 0.36)}" width="{int(w * 0.30)}" height="{int(h * 0.13)}" fill="#3A4A6E" stroke="#F6F1E3" stroke-width="2"/>')
    s.append(f'<line x1="{int(w * 0.18)}" y1="{int(h * 0.36)}" x2="{int(w * 0.18)}" y2="{int(h * 0.49)}" stroke="#F6F1E3" stroke-width="1" opacity="0.5"/>')
    s.append(f'<line x1="{int(w * 0.26)}" y1="{int(h * 0.36)}" x2="{int(w * 0.26)}" y2="{int(h * 0.49)}" stroke="#F6F1E3" stroke-width="1" opacity="0.5"/>')
    s.append(f'<line x1="{int(w * 0.34)}" y1="{int(h * 0.36)}" x2="{int(w * 0.34)}" y2="{int(h * 0.49)}" stroke="#F6F1E3" stroke-width="1" opacity="0.5"/>')
    s.append(f'<rect x="{int(w * 0.42)}" y="{int(h * 0.32)}" width="{int(w * 0.16)}" height="{int(h * 0.21)}" fill="#C89B3C" stroke="#F6F1E3" stroke-width="2"/>')
    s.append(f'<rect x="{int(w * 0.53)}" y="{int(h * 0.32)}" width="{int(w * 0.05)}" height="{int(h * 0.21)}" fill="#A67C2E"/>')
    s.append(f'<rect x="{int(w * 0.60)}" y="{int(h * 0.36)}" width="{int(w * 0.30)}" height="{int(h * 0.13)}" fill="#3A4A6E" stroke="#F6F1E3" stroke-width="2"/>')
    s.append(f'<line x1="{int(w * 0.68)}" y1="{int(h * 0.36)}" x2="{int(w * 0.68)}" y2="{int(h * 0.49)}" stroke="#F6F1E3" stroke-width="1" opacity="0.5"/>')
    s.append(f'<line x1="{int(w * 0.76)}" y1="{int(h * 0.36)}" x2="{int(w * 0.76)}" y2="{int(h * 0.49)}" stroke="#F6F1E3" stroke-width="1" opacity="0.5"/>')
    s.append(f'<line x1="{int(w * 0.84)}" y1="{int(h * 0.36)}" x2="{int(w * 0.84)}" y2="{int(h * 0.49)}" stroke="#F6F1E3" stroke-width="1" opacity="0.5"/>')
    s.append(f'<circle cx="{int(w * 0.50)}" cy="{int(h * 0.28)}" r="{int(w * 0.035)}" fill="#F6F1E3"/>')
    s.append(f'<line x1="{int(w * 0.50)}" y1="{int(h * 0.28)}" x2="{int(w * 0.50)}" y2="{int(h * 0.32)}" stroke="#F6F1E3" stroke-width="2"/>')
    # motion trail
    s.append(f'<line x1="{int(w * 0.06)}" y1="{int(h * 0.44)}" x2="{int(w * 0.09)}" y2="{int(h * 0.44)}" stroke="#C89B3C" stroke-width="3" stroke-dasharray="6 5"/>')
    s.append('</svg>')
    return "".join(s)


def scene_chart(w, h):
    # Light blue-grey panel (not white), faint grid, descending red
    # bars behind a thick plunging line + arrow, gold coin with shine.
    s = [_svg_open(w, h),
         _lg("gchart-bg", (("0", "#E9EEF3"), ("1", "#F7F9FA"))),
         f'<rect width="{w}" height="{h}" fill="url(#gchart-bg)"/>']
    # faint gridlines
    for gy in (0.25, 0.50, 0.75):
        s.append(f'<line x1="{int(w * 0.06)}" y1="{int(h * gy)}" x2="{int(w * 0.96)}" y2="{int(h * gy)}" stroke="#B9C4CE" stroke-width="1" opacity="0.5"/>')
    # faint descending bars behind the line
    for i, bh in enumerate((0.55, 0.48, 0.52, 0.38, 0.30)):
        s.append(f'<rect x="{int(w * (0.10 + i * 0.16))}" y="{int(h * (0.84 - bh))}" width="{int(w * 0.10)}" height="{int(h * bh)}" fill="#D21F12" opacity="0.14"/>')
    # axes
    s.append(f'<line x1="{int(w * 0.08)}" y1="{int(h * 0.08)}" x2="{int(w * 0.08)}" y2="{int(h * 0.88)}" stroke="#1B2A4A" stroke-width="3"/>')
    s.append(f'<line x1="{int(w * 0.08)}" y1="{int(h * 0.88)}" x2="{int(w * 0.96)}" y2="{int(h * 0.88)}" stroke="#1B2A4A" stroke-width="3"/>')
    # plunging line: dark under-stroke + bright over-stroke
    pts = f'{int(w * 0.10)},{int(h * 0.22)} {int(w * 0.28)},{int(h * 0.28)} {int(w * 0.46)},{int(h * 0.26)} {int(w * 0.64)},{int(h * 0.54)} {int(w * 0.80)},{int(h * 0.80)}'
    s.append(f'<polyline points="{pts}" fill="none" stroke="#8C1D10" stroke-width="12"/>')
    s.append(f'<polyline points="{pts}" fill="none" stroke="#D21F12" stroke-width="7"/>')
    s.append(f'<polygon points="{int(w * 0.80)},{int(h * 0.82)} {int(w * 0.73)},{int(h * 0.66)} {int(w * 0.87)},{int(h * 0.66)}" fill="#D21F12"/>')
    # gold coin with ring + shine
    s.append(f'<circle cx="{int(w * 0.85)}" cy="{int(h * 0.22)}" r="{int(w * 0.075)}" fill="#C89B3C" stroke="#1B2A4A" stroke-width="3"/>')
    s.append(f'<circle cx="{int(w * 0.85)}" cy="{int(h * 0.22)}" r="{int(w * 0.05)}" fill="none" stroke="#8C6A1E" stroke-width="2"/>')
    s.append(f'<path d="M {int(w * 0.815)} {int(h * 0.19)} A {int(w * 0.05)} {int(w * 0.05)} 0 0 1 {int(w * 0.85)} {int(h * 0.155)}" fill="none" stroke="#FFFFFF" stroke-width="3" opacity="0.7"/>')
    s.append('</svg>')
    return "".join(s)


def scene_jobs(w, h):
    # Pale green-cream panel, faint skyline silhouette, gradient rising
    # bars with top faces + shadows, red trend arrow.
    s = [_svg_open(w, h),
         _lg("gjobs-bg", (("0", "#E6EFE6"), ("1", "#F6F1E3"))),
         f'<rect width="{w}" height="{h}" fill="url(#gjobs-bg)"/>']
    # faint skyline behind bars
    for bx, bw, bh in ((0.06, 0.08, 0.30), (0.16, 0.06, 0.22),
                       (0.84, 0.08, 0.26), (0.92, 0.05, 0.18)):
        s.append(f'<rect x="{int(w * bx)}" y="{int(h * (0.86 - bh))}" width="{int(w * bw)}" height="{int(h * bh)}" fill="#5A6478" opacity="0.22"/>')
    # gridlines
    for gy in (0.30, 0.55, 0.80):
        s.append(f'<line x1="{int(w * 0.06)}" y1="{int(h * gy)}" x2="{int(w * 0.96)}" y2="{int(h * gy)}" stroke="#B9C4B9" stroke-width="1" opacity="0.5"/>')
    # bars: teal -> green, last bar gold-topped
    bars = (0.26, 0.38, 0.50, 0.64, 0.78)
    cols = ["#3A6A7A", "#2E7A6A", "#2A6F4E", "#2F7A44", "#2A6F4E"]
    for i, (bh, col) in enumerate(zip(bars, cols)):
        x = int(w * (0.10 + i * 0.17))
        y = int(h * (0.88 - bh))
        s.append(f'<ellipse cx="{int(x + w * 0.055)}" cy="{int(h * 0.90)}" rx="{int(w * 0.06)}" ry="{int(h * 0.02)}" fill="#141210" opacity="0.18"/>')
        s.append(f'<rect x="{x}" y="{y}" width="{int(w * 0.11)}" height="{int(h * bh)}" fill="{col}"/>')
        s.append(f'<rect x="{x}" y="{y}" width="{int(w * 0.11)}" height="{int(h * 0.025)}" fill="#FFFFFF" opacity="0.35"/>')
        if i == 4:
            s.append(f'<rect x="{x}" y="{y}" width="{int(w * 0.11)}" height="{int(h * 0.025)}" fill="#C89B3C"/>')
    # baseline + red trend arrow
    s.append(f'<line x1="{int(w * 0.06)}" y1="{int(h * 0.88)}" x2="{int(w * 0.96)}" y2="{int(h * 0.88)}" stroke="#1B2A4A" stroke-width="3"/>')
    s.append(f'<polyline points="{int(w * 0.12)},{int(h * 0.56)} {int(w * 0.45)},{int(h * 0.40)} {int(w * 0.86)},{int(h * 0.14)}" fill="none" stroke="#B23A28" stroke-width="4"/>')
    s.append(f'<polygon points="{int(w * 0.86)},{int(h * 0.14)} {int(w * 0.79)},{int(h * 0.13)} {int(w * 0.85)},{int(h * 0.23)}" fill="#B23A28"/>')
    s.append('</svg>')
    return "".join(s)


def scene_heli(w, h):
    # Dusk gradient + low sun, lattice pylons with sagging wires,
    # shaded gold helicopter with rotor blur + searchlight beam.
    s = [_svg_open(w, h),
         _lg("gheli-sky", (("0", "#C2CFDE"), ("0.6", "#E8DFC0"),
                           ("1", "#F0E6CE"))),
         f'<rect width="{w}" height="{h}" fill="url(#gheli-sky)"/>']
    s.append(f'<circle cx="{int(w * 0.82)}" cy="{int(h * 0.62)}" r="{int(w * 0.05)}" fill="#D97B2E" opacity="0.4"/>')
    s.append(f'<circle cx="{int(w * 0.82)}" cy="{int(h * 0.62)}" r="{int(w * 0.026)}" fill="#E8A04B"/>')
    # pylons with cross-bracing + sagging wires
    for px in (0.10, 0.28):
        x = int(w * px)
        s.append(f'<polygon points="{x},{int(h * 0.86)} {x + int(w * 0.06)},{int(h * 0.86)} {x + int(w * 0.04)},{int(h * 0.38)} {x + int(w * 0.02)},{int(h * 0.38)}" fill="#141210"/>')
        s.append(f'<line x1="{x + int(w * 0.01)}" y1="{int(h * 0.78)}" x2="{x + int(w * 0.05)}" y2="{int(h * 0.48)}" stroke="#3A3A3A" stroke-width="1"/>')
        s.append(f'<line x1="{x + int(w * 0.05)}" y1="{int(h * 0.78)}" x2="{x + int(w * 0.01)}" y2="{int(h * 0.48)}" stroke="#3A3A3A" stroke-width="1"/>')
    s.append(f'<path d="M {int(w * 0.12)} {int(h * 0.40)} Q {int(w * 0.20)} {int(h * 0.50)} {int(w * 0.30)} {int(h * 0.40)}" fill="none" stroke="#141210" stroke-width="1.5"/>')
    # ground
    s.append(f'<rect x="0" y="{int(h * 0.86)}" width="{w}" height="{int(h * 0.14)}" fill="#2E6E66"/>')
    s.append(f'<rect x="0" y="{int(h * 0.86)}" width="{w}" height="{int(h * 0.02)}" fill="#3A7A6A"/>')
    # searchlight beam from the helicopter
    s.append(f'<polygon points="{int(w * 0.62)},{int(h * 0.34)} {int(w * 0.56)},{int(h * 0.86)} {int(w * 0.70)},{int(h * 0.86)}" fill="#FFF3C4" opacity="0.20"/>')
    # helicopter: gold body, darker belly, window, rotor + skids
    s.append(f'<ellipse cx="{int(w * 0.68)}" cy="{int(h * 0.42)}" rx="{int(w * 0.16)}" ry="{int(h * 0.05)}" fill="#141210" opacity="0.18"/>')
    s.append(f'<ellipse cx="{int(w * 0.68)}" cy="{int(h * 0.28)}" rx="{int(w * 0.14)}" ry="{int(h * 0.10)}" fill="#C89B3C"/>')
    s.append(f'<ellipse cx="{int(w * 0.68)}" cy="{int(h * 0.33)}" rx="{int(w * 0.13)}" ry="{int(h * 0.05)}" fill="#A67C2E"/>')
    s.append(f'<circle cx="{int(w * 0.585)}" cy="{int(h * 0.26)}" r="{int(h * 0.045)}" fill="#1B2A4A"/>')
    s.append(f'<rect x="{int(w * 0.78)}" y="{int(h * 0.26)}" width="{int(w * 0.14)}" height="{int(h * 0.05)}" fill="#C89B3C"/>')
    s.append(f'<rect x="{int(w * 0.90)}" y="{int(h * 0.20)}" width="{int(w * 0.02)}" height="{int(h * 0.12)}" fill="#B23A28"/>')
    s.append(f'<line x1="{int(w * 0.50)}" y1="{int(h * 0.18)}" x2="{int(w * 0.86)}" y2="{int(h * 0.18)}" stroke="#141210" stroke-width="3"/>')
    s.append(f'<ellipse cx="{int(w * 0.68)}" cy="{int(h * 0.18)}" rx="{int(w * 0.20)}" ry="{int(h * 0.012)}" fill="#141210" opacity="0.35"/>')
    s.append(f'<line x1="{int(w * 0.64)}" y1="{int(h * 0.38)}" x2="{int(w * 0.60)}" y2="{int(h * 0.52)}" stroke="#141210" stroke-width="2"/>')
    s.append(f'<line x1="{int(w * 0.72)}" y1="{int(h * 0.38)}" x2="{int(w * 0.76)}" y2="{int(h * 0.52)}" stroke="#141210" stroke-width="2"/>')
    s.append(f'<line x1="{int(w * 0.60)}" y1="{int(h * 0.52)}" x2="{int(w * 0.76)}" y2="{int(h * 0.52)}" stroke="#141210" stroke-width="2"/>')
    s.append('</svg>')
    return "".join(s)


def scene_fire(w, h):
    # Night gradient with fire glow at the base, slate building with
    # lit + dark windows, layered flames, smoke, rising embers.
    s = [_svg_open(w, h),
         _lg("gfire-bg", (("0", "#181C24"), ("0.55", "#2E2620"),
                          ("1", "#4A2C1E"))),
         f'<rect width="{w}" height="{h}" fill="url(#gfire-bg)"/>']
    # fire glow at the base
    s.append(f'<ellipse cx="{int(w * 0.50)}" cy="{int(h * 0.98)}" rx="{int(w * 0.42)}" ry="{int(h * 0.10)}" fill="#D97B2E" opacity="0.35"/>')
    # building with windows
    s.append(f'<rect x="{int(w * 0.16)}" y="{int(h * 0.34)}" width="{int(w * 0.68)}" height="{int(h * 0.54)}" fill="#2E3D5C" stroke="#1B2A4A" stroke-width="2"/>')
    s.append(f'<rect x="{int(w * 0.16)}" y="{int(h * 0.34)}" width="{int(w * 0.68)}" height="{int(h * 0.04)}" fill="#1B2A4A"/>')
    for i in range(5):
        for j in range(2):
            x = int(w * (0.20 + i * 0.12))
            y = int(h * (0.44 + j * 0.20))
            col = "#E8B84B" if (i + j) % 3 == 0 else ("#4A5A78" if (i + j) % 3 == 1 else "#2E3D5C")
            s.append(f'<rect x="{x}" y="{y}" width="{int(w * 0.07)}" height="{int(h * 0.10)}" fill="{col}" stroke="#1B2A4A" stroke-width="1"/>')
    # flames on the roof: layered red/orange/yellow
    for fx in (0.36, 0.62):
        s.append(f'<polygon points="{int(w * (fx - 0.06))},{int(h * 0.34)} {int(w * fx)},{int(h * 0.10)} {int(w * (fx + 0.06))},{int(h * 0.34)}" fill="#B23A28"/>')
        s.append(f'<polygon points="{int(w * (fx - 0.04))},{int(h * 0.34)} {int(w * fx)},{int(h * 0.16)} {int(w * (fx + 0.04))},{int(h * 0.34)}" fill="#D97B2E"/>')
        s.append(f'<polygon points="{int(w * (fx - 0.02))},{int(h * 0.34)} {int(w * fx)},{int(h * 0.22)} {int(w * (fx + 0.02))},{int(h * 0.34)}" fill="#F5C542"/>')
    # smoke + embers
    for sx, sy, sr, op in ((0.48, 0.08, 0.045, 0.55), (0.60, 0.04, 0.035, 0.4),
                           (0.40, 0.03, 0.03, 0.3)):
        s.append(f'<circle cx="{int(w * sx)}" cy="{int(h * sy)}" r="{int(w * sr)}" fill="#6E685C" opacity="{op}"/>')
    for ex, ey, er in ((0.42, 0.14, 2), (0.55, 0.10, 2), (0.68, 0.16, 1),
                       (0.35, 0.06, 1), (0.72, 0.08, 2)):
        s.append(f'<circle cx="{int(w * ex)}" cy="{int(h * ey)}" r="{max(1, int(er))}" fill="#F08A1D"/>')
    # ground
    s.append(f'<rect x="0" y="{int(h * 0.88)}" width="{w}" height="{int(h * 0.12)}" fill="#141210"/>')
    s.append('</svg>')
    return "".join(s)


def scene_tanker(w, h):
    # Sunset sea: navy-to-ember sky gradient, low sun with glow,
    # dashed missile trails with glowing heads, shaded tanker with
    # superstructure, layered waves + fire reflection.
    s = [_svg_open(w, h),
         _lg("gtank-sky", (("0", "#2A3A55"), ("0.55", "#5A4A3A"),
                           ("1", "#8A5A3A"))),
         f'<rect width="{w}" height="{h}" fill="url(#gtank-sky)"/>']
    s.append(f'<circle cx="{int(w * 0.84)}" cy="{int(h * 0.42)}" r="{int(w * 0.06)}" fill="#D97B2E" opacity="0.45"/>')
    s.append(f'<circle cx="{int(w * 0.84)}" cy="{int(h * 0.42)}" r="{int(w * 0.032)}" fill="#F5C542"/>')
    # missile trails arcing down to the sea
    s.append(f'<line x1="{int(w * 0.08)}" y1="{int(h * 0.06)}" x2="{int(w * 0.34)}" y2="{int(h * 0.40)}" stroke="#B83227" stroke-width="3" stroke-dasharray="6 5"/>')
    s.append(f'<line x1="{int(w * 0.28)}" y1="{int(h * 0.02)}" x2="{int(w * 0.52)}" y2="{int(h * 0.38)}" stroke="#D97B2E" stroke-width="3" stroke-dasharray="6 5"/>')
    s.append(f'<circle cx="{int(w * 0.34)}" cy="{int(h * 0.40)}" r="{int(w * 0.02)}" fill="#B83227"/>')
    s.append(f'<circle cx="{int(w * 0.52)}" cy="{int(h * 0.38)}" r="{int(w * 0.02)}" fill="#D97B2E"/>')
    s.append(f'<circle cx="{int(w * 0.34)}" cy="{int(h * 0.40)}" r="{int(w * 0.04)}" fill="#B83227" opacity="0.3"/>')
    # sea
    s.append(f'<rect x="0" y="{int(h * 0.58)}" width="{w}" height="{int(h * 0.42)}" fill="#1B2A4A"/>')
    s.append(f'<rect x="0" y="{int(h * 0.58)}" width="{w}" height="{int(h * 0.03)}" fill="#2E4A6A"/>')
    # tanker: hull with darker waterline, deck structures, funnel
    s.append(f'<ellipse cx="{int(w * 0.50)}" cy="{int(h * 0.80)}" rx="{int(w * 0.40)}" ry="{int(h * 0.04)}" fill="#D97B2E" opacity="0.28"/>')
    s.append(f'<polygon points="{int(w * 0.08)},{int(h * 0.60)} {int(w * 0.92)},{int(h * 0.60)} {int(w * 0.84)},{int(h * 0.78)} {int(w * 0.16)},{int(h * 0.78)}" fill="#A63A2A"/>')
    s.append(f'<polygon points="{int(w * 0.08)},{int(h * 0.70)} {int(w * 0.92)},{int(h * 0.70)} {int(w * 0.84)},{int(h * 0.78)} {int(w * 0.16)},{int(h * 0.78)}" fill="#7E2A1E"/>')
    s.append(f'<rect x="{int(w * 0.14)}" y="{int(h * 0.50)}" width="{int(w * 0.10)}" height="{int(h * 0.10)}" fill="#F6F1E3"/>')
    s.append(f'<rect x="{int(w * 0.70)}" y="{int(h * 0.44)}" width="{int(w * 0.12)}" height="{int(h * 0.16)}" fill="#F6F1E3"/>')
    for i in range(3):
        s.append(f'<rect x="{int(w * (0.72 + i * 0.032))}" y="{int(h * 0.47)}" width="{int(w * 0.018)}" height="{int(h * 0.04)}" fill="#1B2A4A"/>')
    s.append(f'<rect x="{int(w * 0.56)}" y="{int(h * 0.46)}" width="{int(w * 0.05)}" height="{int(h * 0.14)}" fill="#B83227"/>')
    s.append(f'<rect x="{int(w * 0.56)}" y="{int(h * 0.46)}" width="{int(w * 0.05)}" height="{int(h * 0.03)}" fill="#1B2A4A"/>')
    # layered waves
    for wy, op in ((0.84, 0.6), (0.90, 0.45), (0.96, 0.35)):
        s.append(f'<polyline points="{int(w * 0.06)},{int(h * wy)} {int(w * 0.22)},{int(h * (wy - 0.02))} {int(w * 0.38)},{int(h * wy)} {int(w * 0.54)},{int(h * (wy - 0.02))} {int(w * 0.70)},{int(h * wy)} {int(w * 0.86)},{int(h * (wy - 0.02))}" fill="none" stroke="#F6F1E3" stroke-width="2" opacity="{op}"/>')
    s.append('</svg>')
    return "".join(s)


SCENES = {
    "mall": scene_mall, "thermo": scene_thermo, "parliament": scene_parliament,
    "tents": scene_tents, "train": scene_train, "court": scene_court,
    "mountains": scene_mountains, "clipper": scene_clipper, "chart": scene_chart,
    "jobs": scene_jobs, "heli": scene_heli, "fire": scene_fire,
    "tanker": scene_tanker,
}

# ------------------------------------------------------------------ map ----
def read_coastline(path):
    """Read Natural Earth coastline shapefile (polyline records, type 3)."""
    with open(path, "rb") as fh:
        data = fh.read()
    if data[:4] != b"\x00\x00\x27\x0a":
        raise ValueError("not a shapefile")
    polylines = []
    off = 100
    while off + 8 <= len(data):
        _rec, words = struct.unpack(">ii", data[off:off + 8])
        body = data[off + 8:off + 8 + words * 2]
        off += 8 + words * 2
        if len(body) < 44:
            continue
        (stype,) = struct.unpack("<i", body[:4])
        if stype != 3:
            continue
        num_parts, num_points = struct.unpack("<ii", body[36:44])
        parts = struct.unpack("<%di" % num_parts, body[44:44 + 4 * num_parts])
        po = 44 + 4 * num_parts
        pts = struct.unpack("<%dd" % (num_points * 2),
                            body[po:po + 16 * num_points])
        coords = [(pts[i], pts[i + 1]) for i in range(0, num_points * 2, 2)]
        for p in range(num_parts):
            start = parts[p]
            end = parts[p + 1] if p + 1 < num_parts else num_points
            polylines.append(coords[start:end])
    return polylines


def project(lon, lat, box):
    x, y, w, h = box
    return (x + (lon + 180.0) / 360.0 * w,
            y + (85.0 - lat) / 170.0 * h)


def repel(points, box, radius=12, iters=80, fixed=frozenset()):
    """Push pin centres apart until none overlap; clamp to the box.
    Indices in `fixed` never move (immovable anchors); the other pin of a
    colliding pair takes the full push instead of half."""
    x0, y0, w, h = box
    pts = [list(p) for p in points]
    min_d = radius * 2 + 3
    for _ in range(iters):
        moved = False
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                dx = pts[j][0] - pts[i][0]
                dy = pts[j][1] - pts[i][1]
                d = math.hypot(dx, dy)
                if 0.01 < d < min_d:
                    push = (min_d - d) / 2.0
                    ux, uy = dx / d, dy / d
                    if i not in fixed and j not in fixed:
                        pts[i][0] -= ux * push
                        pts[i][1] -= uy * push
                        pts[j][0] += ux * push
                        pts[j][1] += uy * push
                    elif i in fixed and j not in fixed:
                        pts[j][0] += ux * push * 2
                        pts[j][1] += uy * push * 2
                    elif j in fixed and i not in fixed:
                        pts[i][0] -= ux * push * 2
                        pts[i][1] -= uy * push * 2
                    # both fixed: nothing to push
                    moved = True
                elif d <= 0.01:
                    if j not in fixed:
                        pts[j][1] += 2.0
                    elif i not in fixed:
                        pts[i][1] -= 2.0
                    moved = True
        for idx, p in enumerate(pts):
            if idx in fixed:
                continue
            p[0] = max(x0 + radius + 1, min(x0 + w - radius - 1, p[0]))
            p[1] = max(y0 + radius + 1, min(y0 + h - radius - 1, p[1]))
        if not moved:
            break
    return [(p[0], p[1]) for p in pts]


def map_svg(w, h):
    """Coastline map + numbered pins 1-13, as an inline SVG string."""
    coast = read_coastline(COAST)
    box = (0, 0, w, h)
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" '
             'viewBox="0 0 %d %d">' % (w, h, w, h)]
    parts.append('<rect width="%d" height="%d" fill="%s"/>' % (w, h, PAPER))
    # coastline strokes
    for poly in coast:
        pts = [project(lon, lat, box) for lon, lat in poly]
        pts = [(px, py) for px, py in pts
               if -2 <= px <= w + 2 and -2 <= py <= h + 2]
        if len(pts) >= 2:
            pts_s = " ".join("%.1f,%.1f" % (px, py) for px, py in pts)
            parts.append('<polyline points="%s" fill="none" stroke="#5F5B4E" '
                         'stroke-width="1.3"/>' % pts_s)
    # pins: regional stories only. Global stories (#2 climate, #9 markets)
    # get a "GLOBAL STORIES" box instead of a pin in the middle of the ocean.
    regional = [c for c in CARDS if c["num"] not in (2, 9)]
    true_pts = [project(c["lon"], c["lat"], box) for c in regional]
    # Pin #1 (Kyiv) is anchored: its true position (lon 30.52, lat 50.45)
    # is already correct (just north of the Black Sea); repel used to push
    # it off-target. Other pins move around it instead.
    fixed = {i for i, c in enumerate(regional) if c["num"] == 1}
    placed = repel(true_pts, box, radius=12, fixed=fixed)
    parts.append('<rect x="4" y="4" width="158" height="18" fill="%s" '
                 'stroke="#B4AA94"/>' % PAPER_DARK)
    parts.append('<text x="12" y="17" font-family="Inter, Arial, sans-serif" '
                 'font-size="10.5" font-weight="700" fill="#6E685C">'
                 'GLOBAL STORIES: #2 \u00b7 #9</text>')
    for c, (tx, ty), (px, py) in zip(regional, true_pts, placed):
        if math.hypot(px - tx, py - ty) > 2:
            parts.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" '
                         'stroke="#6E685C" stroke-width="1"/>'
                         % (tx, ty, px, py))
        parts.append('<circle cx="%.1f" cy="%.1f" r="2.5" fill="%s"/>'
                     % (tx, ty, RED))
        parts.append('<circle cx="%.1f" cy="%.1f" r="11" fill="%s" '
                     'stroke="#F6F1E3" stroke-width="1.5"/>'
                     % (px, py, RED))
        parts.append('<text x="%.1f" y="%.1f" font-family="Inter, Arial, '
                     'sans-serif" font-size="11" font-weight="700" '
                     'fill="#FFFFFF" text-anchor="middle" '
                     'dominant-baseline="central">%d</text>'
                     % (px, py + 0.5, c["num"]))
    parts.append('</svg>')
    return "".join(parts)


# -------------------------------------------------------------- HTML/CSS ---
CSS = """
*{margin:0;padding:0;box-sizing:border-box;}
body{background:#FFFFFF;}
.page{width:1400px;height:1400px;background:#FFFFFF;color:#141210;
  font-family:'Inter',Arial,sans-serif;padding:0 36px;overflow:hidden;}
.page.probe{height:auto;overflow:visible;}
.topbar{height:30px;background:#1B2A4A;color:#F6F1E3;display:flex;
  justify-content:space-between;align-items:center;padding:0 14px;
  font-size:13px;font-weight:700;letter-spacing:3px;margin:0 -36px;}
.topbar .gold{color:#C89B3C;}
.masthead{font-family:'Playfair Display',Georgia,serif;font-weight:700;
  font-size:76px;line-height:1.0;text-align:center;padding-top:4px;height:80px;}
.meta{text-align:center;font-size:15px;font-weight:700;letter-spacing:2.5px;
  color:#1B2A4A;height:18px;}
.subhead{font-family:'Playfair Display',Georgia,serif;font-style:italic;
  font-size:22px;color:#A63A2A;text-align:center;height:24px;}
.numbers{height:65px;border-top:2px solid #1B2A4A;border-bottom:1px solid #B4AA94;
  padding-top:2px;}
.numbers .nlbl{font-size:12px;font-weight:700;letter-spacing:3px;color:#6E685C;
  text-align:center;height:14px;}
.numrow{display:flex;justify-content:space-between;}
.num{flex:1;text-align:center;border-top:3px solid #A63A2A;}
.num+.num{border-left:1px solid #B4AA94;}
.num .v{font-size:28px;font-weight:800;color:#A63A2A;line-height:1.05;}
.num .l{font-size:11px;font-weight:600;color:#6E685C;letter-spacing:0.5px;}
.timeline{text-align:center;font-size:13px;color:#3A4A6E;height:16px;}
.timeline b{color:#A63A2A;}
.pills{display:flex;flex-wrap:wrap;justify-content:center;gap:5px;height:22px;
  align-items:center;}
.pill{color:#fff;font-size:11.5px;font-weight:700;padding:2px 8px;border-radius:10px;}
.legend{text-align:center;font-size:12.5px;color:#6E685C;height:13px;}
.heroes{display:flex;gap:12px;height:250px;margin-top:2px;}
.hero{flex:1;border:1px solid #B4AA94;background:#FFFFFF;padding:0 0 6px 0;
  display:flex;flex-direction:column;}
.hero .scene{height:88px;overflow:hidden;flex-shrink:0;}
.hero .scene svg{display:block;}
.hero .cat{font-size:12px;font-weight:800;letter-spacing:1.5px;color:#A63A2A;
  padding:5px 10px 0;}
.hero .cat .n{color:#1B2A4A;}
.hero h2{font-family:'Playfair Display',Georgia,serif;font-weight:700;
  font-size:23px;line-height:1.12;padding:2px 10px 0;}
.hero .why{font-size:13px;font-style:italic;color:#3A4A6E;padding:2px 10px 0;}
.hero .whylabel{color:#A63A2A;font-style:normal;font-weight:800;font-size:11px;
  letter-spacing:1.5px;}
.hero .body{font-size:13.5px;line-height:1.28;padding:3px 10px 0;}
.hero .src{margin-top:auto;display:flex;justify-content:space-between;
  align-items:center;padding:4px 10px 0;font-size:11px;color:#6E685C;
  font-weight:600;}
.badge{color:#fff;font-size:10.5px;font-weight:800;padding:2px 7px;
  border-radius:9px;letter-spacing:0.5px;}
.grid{display:flex;flex-wrap:wrap;gap:6px;margin-top:6px;}
.card{width:257px;height:220px;border:1px solid #B4AA94;background:#FFFFFF;
  display:flex;flex-direction:column;padding:0 0 5px 0;}
.card .scene{height:60px;overflow:hidden;flex-shrink:0;}
.card .scene svg{display:block;}
.card .cat{font-size:11px;font-weight:800;letter-spacing:1.2px;color:#A63A2A;
  padding:4px 8px 0;}
.card .cat .n{color:#1B2A4A;}
.card h3{font-family:'Playfair Display',Georgia,serif;font-weight:700;
  font-size:19px;line-height:1.1;padding:1px 8px 0;}
.card .why{font-size:12px;font-style:italic;color:#3A4A6E;padding:1px 8px 0;}
.card .body{font-size:12.5px;line-height:1.24;padding:2px 8px 0;}
.card .src{margin-top:auto;display:flex;justify-content:space-between;
  align-items:center;padding:3px 8px 0;font-size:10.5px;color:#6E685C;
  font-weight:600;}
.bottom2{display:flex;gap:16px;margin-top:6px;}
.bleft{width:459px;flex:none;display:flex;flex-direction:column;gap:6px;}
.bleft .map{width:459px;height:115px;border:1px solid #B4AA94;position:relative;}
.bleft .map svg{display:block;}
.bleft .maplab{position:absolute;left:4px;bottom:2px;background:#EEE7D4;
  font-size:11px;font-weight:700;letter-spacing:1.5px;color:#6E685C;
  padding:1px 5px;}
.rlegend{display:flex;flex-wrap:wrap;}
.rlegend .rl{width:50%;font-size:11px;line-height:14px;color:#141210;}
.rlegend .rl i{display:inline-block;width:8px;height:8px;border-radius:50%;
  margin-right:5px;}
.howsure{border:1.5px solid #A63A2A;background:#FFFEFA;padding:6px 10px;}
.howsure h4{color:#A63A2A;font-size:12px;letter-spacing:2px;margin-bottom:3px;}
.howsure p{font-size:12px;line-height:1.35;}
.howsure .hnote{color:#6E685C;font-size:11px;margin-top:3px;}
.bright{flex:1;min-width:0;}
.also-h{display:flex;justify-content:space-between;align-items:baseline;
  font-size:13px;font-weight:800;letter-spacing:2px;color:#1B2A4A;
  border-top:2px solid #1B2A4A;padding-top:4px;height:20px;}
.also-h .sourced{font-size:11.5px;font-weight:600;letter-spacing:0.5px;
  color:#6E685C;font-style:italic;}
.also-cols{display:flex;gap:24px;margin-top:2px;}
.also-col{flex:1;min-width:0;}
.also-item{font-size:15.5px;line-height:19px;height:19px;white-space:nowrap;
  overflow:hidden;}
.also-item b{color:#141210;}
.also-item .asrc{color:#6E685C;font-size:13px;}
.anum{display:inline-block;width:15px;height:15px;border-radius:50%;color:#fff;
  font-size:10px;font-weight:800;text-align:center;line-height:15px;
  margin-right:5px;vertical-align:1px;}
.datecheck{margin-top:4px;font-size:12.5px;line-height:1.3;color:#141210;
  border-top:1px solid #B4AA94;padding-top:3px;}
.datecheck b{color:#B83227;letter-spacing:1px;}
.footer{display:flex;justify-content:space-between;font-size:11.5px;color:#6E685C;margin-top:3px;}
.statbadge{position:absolute;top:6px;right:6px;background:#181C24;color:#F6F1E3;
  font-size:12px;font-weight:800;padding:3px 8px;}
.scene{position:relative;}"""


def cat_label(c):
    """'N · REGION · LOC' — but once when region and location are identical
    (fixes '2 · GLOBAL · GLOBAL' and '8 · SPACE · SPACE')."""
    if c["region"] == c["loc"]:
        return c["region"]
    return "%s &middot; %s" % (c["region"], c["loc"])


def region_counts(also_n):
    """Count stories per region for the given ALSO count (13 cards + ALSO)."""
    counts = {}
    for c in CARDS:
        counts[c["region"]] = counts.get(c["region"], 0) + 1
    for _loc, _text, _src, reg in ALSO[:also_n]:
        counts[reg] = counts.get(reg, 0) + 1
    return counts


def build_html(also_n, probe=False):
    counts = region_counts(also_n)
    total = 13 + also_n
    _scounts = {}
    for _c in CARDS:
        _scounts[_c["status"]] = _scounts.get(_c["status"], 0) + 1
    breakdown = " &middot; ".join(
        "%d %s" % (_scounts[s], s.title())
        for s in ("OFFICIAL", "CONFIRMED", "REPORTED", "CLAIM")
        if _scounts.get(s))
    pills = "".join(
        '<span class="pill" style="background:%s">%s %d</span>'
        % (CHIP[r], r.upper(), n)
        for r, n in sorted(counts.items(), key=lambda kv: -kv[1]))
    nums = "".join(
        '<div class="num"><div class="v">%s</div><div class="l">%s</div></div>'
        % (v, l) for v, l in NUMBERS)

    heroes_html = []
    for c in CARDS[:3]:
        heroes_html.append(
            '<div class="hero"><div class="scene">%s'
            '<div class="statbadge">%s</div></div>'
            '<div class="cat"><span class="n">%d</span> &middot; %s</div>'
            '<h2>%s</h2>'
            '<div class="body">%s</div>'
            '<div class="why"><span class="whylabel">WHY IT MATTERS</span> &mdash; %s</div>'
            '<div class="src"><span>%s &middot; %s</span>'
            '<span class="badge" style="background:%s">%s</span></div></div>'
            % (SCENES[c["scene"]](434, 88), c["stat"], c["num"],
               cat_label(c), c["headline"], c["body"], c["why"],
               c["source"], c["time"], BADGE[c["status"]], c["status"]))
    grid_html = []
    for c in CARDS[3:]:
        grid_html.append(
            '<div class="card"><div class="scene">%s'
            '<div class="statbadge">%s</div></div>'
            '<div class="cat"><span class="n">%d</span> &middot; %s</div>'
            '<h3>%s</h3><div class="why">%s</div>'
            '<div class="body">%s</div>'
            '<div class="src"><span>%s &middot; %s</span>'
            '<span class="badge" style="background:%s">%s</span></div></div>'
            % (SCENES[c["scene"]](257, 60), c["stat"], c["num"],
               cat_label(c), c["headline"], c["why"], c["body"],
               c["source"], c["time"], BADGE[c["status"]], c["status"]))

    # ALSO list in two columns, numbered from 14.
    items = ALSO[:also_n]
    half = (len(items) + 1) // 2
    cols = [items[:half], items[half:]]
    cols_html = []
    for ci, col in enumerate(cols):
        rows = []
        for i, (loc, text, src, reg) in enumerate(col):
            n = 14 + (i if ci == 0 else half + i)
            rows.append(
                '<div class="also-item"><span class="anum" style="background:%s">%d</span> <b>%s</b> &mdash; %s '
                '<span class="asrc">(%s)</span></div>'
                % (CHIP[reg], n, loc, text, src))
        cols_html.append('<div class="also-col">%s</div>' % "".join(rows))

    # Region colour legend for the left bottom zone (2 columns).
    legend_html = "".join(
        '<span class="rl"><i style="background:%s"></i>%s %d</span>'
        % (CHIP[r], r.upper(), n)
        for r, n in sorted(counts.items(), key=lambda kv: -kv[1]))

    html = """<!DOCTYPE html><html><head><meta charset="utf-8"><style>%s</style></head>
<body><div class="page%s">
<div class="topbar"><span><span class="gold">THE WORLD IN ONE DAY</span></span><span>THURSDAY 3 DECEMBER 2026</span></div>
<div class="masthead">Thursday 3 December 2026</div>
<div class="meta">%d STORIES &middot; %d REGIONS &middot; EVERY ONE DATED THURSDAY 3 DECEMBER 2026</div>
<div class="subhead">%s</div>
<div class="numbers"><div class="nlbl">THE DAY IN NUMBERS</div><div class="numrow">%s</div></div>
<div class="timeline"><b>UTC</b> &nbsp;%s</div>
<div class="pills">%s</div>
<div class="legend">BADGES: <b style="color:#1D3557">OFFICIAL</b> = on the record &middot; <b style="color:#2A6F4E">CONFIRMED</b> = 2+ wires agree &middot; <b style="color:#C97A1E">REPORTED</b> = one outlet &middot; <b style="color:#B83227">CLAIM</b> = one side's account, unverified &mdash; see HOW SURE below</div>
<div class="heroes">%s</div>
<div class="grid">%s</div>
<div class="bottom2">
<div class="bleft">
<div class="map">%s<div class="maplab">WHERE IT HAPPENED &mdash; REGIONAL PINS</div></div>
<div class="rlegend">%s</div>
<div class="howsure"><h4>HOW SURE</h4>
<p><b>OFFICIAL</b> = on the record &middot; <b>CONFIRMED</b> = 2+ wires/outlets agree<br>
<b>REPORTED</b> = one outlet &middot; <b>CLAIM</b> = one side's account, unverified</p>
<p>Card breakdown: <b>%s</b></p>
<p class="hnote">Badges on every card 1&ndash;13. Scenes are drawings, not photos.</p></div>
</div>
<div class="bright">
<div class="also-h"><span>ALSO ON THURSDAY 3 DECEMBER</span><span class="sourced">every item sourced</span></div>
<div class="also-cols">%s</div>
</div>
</div>
<div class="datecheck"><b>DATE CHECK</b> &middot; LEFT OUT &mdash; NOT 3 DECEMBER: %s</div>
<div class="footer"><span>Every story happened or was first reported on Thursday 3 December 2026 (UTC). Sources: Reuters, AP, AFP, BBC, NYT, CNBC, Al Jazeera, Nature, Copernicus, WMO, NASA, Labor Dept.</span><span>Original vector art &amp; map</span></div>
</div></body></html>""" % (
        CSS, " probe" if probe else "", total, len(counts), SUBHEAD, nums,
        TIMELINE, pills, "".join(heroes_html), "".join(grid_html),
        map_svg(459, 115), legend_html, breakdown, "".join(cols_html),
        DATECHECK)
    return html
def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--also", type=int, default=len(ALSO))
    ap.add_argument("--probe", action="store_true")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    # sanity: body lengths + ALSO line lengths
    for c in CARDS:
        lim = 250 if c["num"] <= 3 else 150
        assert len(c["body"]) <= lim, "card %d body %d chars" % (
            c["num"], len(c["body"]))
        assert len(c["why"]) <= 70, "card %d why %d chars" % (
            c["num"], len(c["why"]))
    from PIL import ImageFont as _IF
    _f = _IF.truetype("/home/hatch/.local/share/fonts/Inter.ttf", 15)
    for loc, text, src, _reg in ALSO[:args.also]:
        assert len(loc) + len(text) + len(src) <= 100, "ALSO too long: %s" % loc
        # must fit the 414px ALSO column at 15.5px (circle 15px + 5px gap)
        _w = _f.getlength(loc + " \u2014 " + text + " (" + src + ")")
        assert _w <= 380, "ALSO too wide (%.0fpx at 15px): %s" % (_w, loc)
    html = build_html(args.also, probe=args.probe)
    out = args.out or ("index-probe.html" if args.probe else "index.html")
    with open(os.path.join(HERE, out), "w", encoding="utf-8") as fh:
        fh.write(html)
    print("wrote %s (also=%d, stories=%d, regions=%d, probe=%s)"
          % (out, args.also, 13 + args.also,
             len(region_counts(args.also)), args.probe))


if __name__ == "__main__":
    main()
