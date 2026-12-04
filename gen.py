#!/usr/bin/env python3
"""Render the Friday 4 December 2026 front page (violet arc edition) to entry.png."""
import math
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (23, 16, 46)
CREAM = (246, 241, 231)
INK = (28, 22, 44)
VIOLET = (124, 58, 237)
MAGENTA = (196, 38, 120)
AMBER = (245, 176, 65)
TEAL = (18, 110, 110)
RED = (190, 40, 48)
GREY = (92, 86, 108)
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANSB = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SERIFB = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
_cache = {}


def F(size, bold=False, serif=False):
    key = (size, bold, serif)
    if key not in _cache:
        path = SERIFB if serif else (SANSB if bold else SANS)
        _cache[key] = ImageFont.truetype(path, size)
    return _cache[key]


def wrap(d, text, font, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=font) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def block(d, x, y, text, font, width, fill, leading=None, max_lines=None):
    lines = wrap(d, text, font, width)
    if max_lines:
        lines = lines[:max_lines]
    step = leading or int(font.size * 1.18)
    for line in lines:
        d.text((x, y), line, font=font, fill=fill)
        y += step
    return y


def panel(d, box, fill, outline=None, radius=10, width=1):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def chip(d, x, y, text, fill, fg=(255, 255, 255)):
    f = F(10, bold=True)
    w = d.textlength(text, font=f) + 14
    d.rounded_rectangle([x, y, x + w, y + 17], radius=8, fill=fill)
    d.text((x + 7, y + 3), text, font=f, fill=fg)
    return x + w


def scene(d, box, kind, accent):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    sky = (38, 28, 78) if kind in ("sub", "missile", "atom") else (214, 226, 240)
    d.rectangle(box, fill=sky)
    cx, cy = x0 + w // 2, y0 + h // 2
    if kind == "sub":
        d.rectangle([x0, y1 - h // 3, x1, y1], fill=(16, 70, 110))
        d.ellipse([cx - 62, cy - 4, cx + 62, cy + 26], fill=(52, 58, 74))
        d.rectangle([cx - 14, cy - 22, cx + 16, cy], fill=(52, 58, 74))
        d.line([cx + 2, cy - 22, cx + 2, cy - 34], fill=(200, 210, 225), width=3)
        d.line([cx + 2, cy - 34, cx + 16, cy - 34], fill=(200, 210, 225), width=3)
        for i in range(-2, 3):
            d.ellipse([cx + i * 22 - 4, cy + 8, cx + i * 22 + 4, cy + 16], fill=AMBER)
        for i in range(6):
            sx = x0 + 14 + i * (w // 6)
            d.arc([sx, y1 - h // 3 - 6, sx + 34, y1 - h // 3 + 8], 180, 360, fill=(150, 200, 235), width=2)
    elif kind == "jobs":
        vals = [0.85, 0.78, 0.66, 0.52, 0.34, 0.16]
        bw = w // 9
        for i, v in enumerate(vals):
            bx = x0 + 26 + i * (bw + 12)
            bh = int((h - 22) * v)
            d.rectangle([bx, y1 - 10 - bh, bx + bw, y1 - 10], fill=RED if i == 5 else VIOLET)
        d.line([x0 + 20, y0 + 12, x1 - 34, y1 - 26], fill=RED, width=4)
        d.polygon([(x1 - 34, y1 - 26), (x1 - 52, y1 - 28), (x1 - 38, y1 - 44)], fill=RED)
        d.text((x0 + 14, y0 + 6), "-6,000", font=F(20, bold=True), fill=RED)
    elif kind == "atom":
        for ang in (0, 60, 120):
            pts = []
            for t in range(0, 361, 10):
                r = math.radians(t)
                ex, ey = 58 * math.cos(r), 20 * math.sin(r)
                a = math.radians(ang)
                pts.append((cx + ex * math.cos(a) - ey * math.sin(a),
                            cy + ex * math.sin(a) + ey * math.cos(a)))
            d.line(pts, fill=(170, 150, 255), width=3)
        d.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=AMBER)
        d.text((x0 + 12, y0 + 6), "radiation normal", font=F(12, bold=True), fill=(220, 230, 255))
    elif kind == "mountain":
        d.ellipse([x1 - 52, y0 + 8, x1 - 18, y0 + 42], fill=AMBER)
        d.polygon([(x0 + 6, y1), (x0 + w // 3, y0 + 12), (x0 + 2 * w // 3, y1)], fill=(70, 96, 74))
        d.polygon([(x0 + w // 3, y1), (x0 + 2 * w // 3, y0 + 22), (x1 - 4, y1)], fill=(48, 74, 58))
        d.polygon([(x0 + w // 3 - 12, y0 + 28), (x0 + w // 3, y0 + 12), (x0 + w // 3 + 12, y0 + 28)], fill=(255, 255, 255))
    elif kind == "factory":
        d.rectangle([x0 + 16, y1 - 30, x1 - 16, y1 - 6], fill=(96, 92, 110))
        for i in range(3):
            bx = x0 + 30 + i * (w // 4)
            d.rectangle([bx, y0 + 14, bx + 14, y1 - 30], fill=(70, 66, 86))
            d.ellipse([bx - 4, y0 + 2, bx + 20, y0 + 18], fill=(200, 200, 210))
        for a in range(0, 360, 30):
            r = math.radians(a)
            d.line([cx, cy, cx + 26 * math.cos(r), cy + 20 * math.sin(r)], fill=AMBER, width=4)
        d.ellipse([cx - 10, cy - 8, cx + 10, cy + 8], fill=RED)
    elif kind == "tents":
        d.rectangle([x0, y1 - 14, x1, y1], fill=(70, 130, 180))
        for i in range(4):
            bx = x0 + 12 + i * (w // 4)
            d.polygon([(bx, y1 - 12), (bx + w // 9, y0 + 14), (bx + 2 * w // 9, y1 - 12)],
                      fill=(232, 222, 200) if i % 2 else (196, 120, 70))
        for i in range(7):
            sx = x0 + 10 + i * (w // 7)
            d.line([sx, y0 + 4, sx - 5, y0 + 16], fill=(90, 140, 200), width=2)
    elif kind == "tanker":
        d.rectangle([x0, y1 - 16, x1, y1], fill=(24, 80, 120))
        d.polygon([(x0 + 18, y1 - 16), (x0 + 34, y1 - 34), (x1 - 40, y1 - 34), (x1 - 14, y1 - 16)], fill=(60, 60, 72))
        d.rectangle([x1 - 62, y0 + 12, x1 - 42, y1 - 34], fill=(220, 220, 226))
        for i, fx in enumerate((cx - 34, cx, cx + 34)):
            d.polygon([(fx - 11, y1 - 34), (fx, y0 + 6 + (i % 2) * 8), (fx + 11, y1 - 34)], fill=AMBER if i % 2 else RED)
    elif kind == "doc":
        d.rectangle([cx - 34, y0 + 6, cx + 34, y1 - 6], fill=(255, 255, 255), outline=GREY)
        for i in range(5):
            ly = y0 + 16 + i * max(7, (h - 34) // 5)
            d.line([cx - 26, ly, cx + 26, ly], fill=(150, 150, 165), width=3)
        d.line([cx - 26, y0 + 10, cx + 26, y1 - 10], fill=RED, width=4)
        d.line([cx + 26, y0 + 10, cx - 26, y1 - 10], fill=RED, width=4)
    elif kind == "bank":
        d.polygon([(x0 + 14, y0 + 20), (cx, y0 + 4), (x1 - 14, y0 + 20)], fill=accent)
        for i in range(5):
            bx = x0 + 22 + i * ((w - 52) // 5)
            d.rectangle([bx, y0 + 24, bx + 10, y1 - 14], fill=(240, 236, 224))
        d.rectangle([x0 + 12, y1 - 14, x1 - 12, y1 - 6], fill=accent)
        d.text((cx - 16, cy - 4), "6.00%", font=F(17, bold=True), fill=RED)
    elif kind == "btc":
        d.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], fill=(247, 147, 26), outline=(190, 105, 10), width=3)
        d.text((cx - 9, cy - 17), "B", font=F(34, bold=True), fill=(255, 255, 255))
        pts = [(x0 + 12, y0 + 12), (x0 + w // 3, y0 + 20), (x0 + 2 * w // 3, cy + 8), (x1 - 16, y1 - 12)]
        d.line(pts, fill=RED, width=4)
    elif kind == "chip":
        d.rectangle([cx - 26, cy - 26, cx + 26, cy + 26], fill=(30, 34, 52), outline=accent, width=3)
        d.rectangle([cx - 12, cy - 12, cx + 12, cy + 12], fill=accent)
        for i in range(-2, 3):
            d.line([cx + i * 12, cy - 26, cx + i * 12, cy - 38], fill=GREY, width=3)
            d.line([cx + i * 12, cy + 26, cx + i * 12, cy + 38], fill=GREY, width=3)
            d.line([cx - 26, cy + i * 12, cx - 38, cy + i * 12], fill=GREY, width=3)
            d.line([cx + 26, cy + i * 12, cx + 38, cy + i * 12], fill=GREY, width=3)
    elif kind == "scales":
        d.line([cx, y0 + 10, cx, y1 - 12], fill=(90, 70, 40), width=5)
        d.line([x0 + 26, y0 + 18, x1 - 26, y0 + 18], fill=(90, 70, 40), width=5)
        for sx, drop in ((x0 + 26, 22), (x1 - 26, 34)):
            d.line([sx, y0 + 18, sx - 18, y0 + 18 + drop], fill=GREY, width=2)
            d.line([sx, y0 + 18, sx + 18, y0 + 18 + drop], fill=GREY, width=2)
            d.arc([sx - 20, y0 + 12 + drop, sx + 20, y0 + 30 + drop], 0, 180, fill=AMBER, width=5)
        d.rectangle([cx - 24, y1 - 14, cx + 24, y1 - 6], fill=(90, 70, 40))
    elif kind == "missile":
        d.arc([x0 + 16, y0 + 6, x1 - 30, y1 + 40], 200, 330, fill=AMBER, width=4)
        d.polygon([(x1 - 52, y0 + 16), (x1 - 26, y0 + 8), (x1 - 40, y0 + 30)], fill=(230, 230, 238))
        d.polygon([(cx - 8, y1 - 8), (cx, y0 + 22), (cx + 8, y1 - 8)], fill=(120, 200, 255))
        d.ellipse([cx - 26, cy - 6, cx + 26, cy + 30], outline=(120, 200, 255), width=3)
    else:
        d.ellipse([cx - 24, cy - 24, cx + 24, cy + 24], fill=accent)


# n, tag, status, headline, deck, source, scene kind, accent
MAIN = [
    (1, "INDONESIA · PAPUA", "OFFICIAL", "62 dead in Papua, 2 in Kendari",
     "Police Fri: 64 series toll, 69 injured, 11,111 displaced; Wamena 39. Riots 1-2 Dec.",
     "Reuters · AP", "mountain", TEAL),
    (2, "RUSSIA · NUCLEAR", "OFFICIAL", "5 killed at Sarov arms centre",
     "Thu-night blast disclosed Fri. Conventional munitions; radiation normal, no public threat.",
     "Reuters · AP", "atom", VIOLET),
    (3, "UKRAINE · WAR", "REPORTED", "Ukraine says it hit Sverdlov explosives plant",
     "Dzerzhinsk overnight to Fri; Arsenal-53 also targeted. Governor: 2 sites drone-damaged.",
     "Reuters · Ukraine General Staff", "factory", RED),
    (4, "GAZA · AID", "REPORTED", "Gaza shelters called 'disaster zones'",
     "Committee Fri urged higher ground. 22,500 tents flooded/damaged Thu; boy, 5, drowned Wed.",
     "Anadolu · ANTARA", "tents", TEAL),
    (5, "IRAN · HORMUZ", "CLAIM", "IRGC claims 3 tankers hit mines, burned",
     "Fri claim: 2 north of Khasab, 1 near Musandam. No names/casualties; unverified.",
     "AP · Arab News", "tanker", RED),
    (6, "RUSSIA · UK/FRANCE", "CONFIRMED", "Burnham-Macron transcript row escalates",
     "Envoy Casey Fri: transcript fake. France summoned senior Russian official. Call alleged 16 Oct.",
     "Reuters · AP", "doc", VIOLET),
    (7, "UNITED STATES · JOBS", "OFFICIAL", "US payrolls fall 6,000 in November",
     "Vs forecast +90,000. Jobless 4.1% to 4.0% as labour force shrank; Oct +144,000.",
     "Reuters · BLS", "jobs", RED),
    (8, "INDIA · RATES", "OFFICIAL", "RBI hikes repo rate 50bp to 6.00%",
     "From 5.50% Fri, MPC 5-1. Oct inflation 6.09% above 6% cap; calibrated tightening.",
     "RBI · Reuters", "bank", TEAL),
    (9, "MARKETS · CRYPTO", "TODAY", "Bitcoin tests $50,000, near $51,100",
     "Lowest since Aug 2024, Fri snapshot not close. Spot BTC ETFs lost $715.6m Thu.",
     "CoinDesk · Reuters", "btc", AMBER),
    (10, "TECH · OPENAI", "REPORTED", "OpenAI revenue about $50bn, flat",
     "WSJ Fri: annualised to Nov flat 2 months, near 20% under Q4 target; Nvidia -4% early.",
     "WSJ · Investopedia", "chip", MAGENTA),
    (11, "SOUTH KOREA · COURTS", "CONFIRMED", "Yoon sentence cut from 30 to 23 years",
     "Seoul court Fri, drone case, 2024 martial-law pretext. Kim 23 yrs; Yeo 10 yrs.",
     "Reuters · Yonhap", "scales", VIOLET),
    (12, "NORTH KOREA · SUBMARINE", "REPORTED", "8,700-ton nuclear sub, final stage",
     "S. Korean intel assessment disclosed Fri: exterior in final construction. Reactor fitted? Unclear.",
     "Reuters · Yonhap", "sub", TEAL),
    (13, "SAUDI ARABIA · HOUTHI", "REPORTED", "Saudi intercepts Houthi cruise missile",
     "Toward Riyadh Fri, 2nd straight night. Debris injuring four was Thu, not Fri.",
     "Al Jazeera · Gulf News/SPA", "missile", MAGENTA),
]
BY_N = {s[0]: s for s in MAIN}

ALSO = [
    "OECD lifts global growth to 3.2% in 2026, 3.3% in 2027-28, published Fri — OECD · Reuters",
    "EU anti-subsidy duties Fri: China tyres 23.89-24.01%, light thermal paper 28.8-70.5%, 5 yrs — Reuters · MLex",
    "Mercosur leaders meet in Montevideo Fri amid Milei-Lula tension, joint vs solo trade talks — Reuters · CNA",
    "Abby Choi ex-husband and 2 ex-in-laws guilty in Hong Kong Fri, life in prison — AP · BBC",
    "Ethiopia parliament Fri: amended constitution effective 8 Dec; amendments passed Thu — Abay Times/Fana · EBC",
    "France and UK lead Paris talks Fri with about 40 nations on Russia 'shadow fleet' sanctions — Reuters · Le Monde",
    "Estonia FM Tsahkna Fri: Estonia would close Baltic Sea to Russia if it attacks EU/NATO — RND · DW",
    "Kyiv mayor declares Fri a day of mourning; city sometimes has 700MW of 1,600MW needed — Reuters · SRN",
    "Bodies of 4 Syrian officers reach Damascus Fri; died Thu in Saudi, officially training accident — SANA · MEE",
    "Trump Fri: Putin not expected at G20 Florida 14-15 Dec; Russia to send senior official — AP · NY Post",
    "John Bolton sentencing Fri 09:30 EST; prosecutors seek 5 yrs + $2.25m fine; outcome unconfirmed — Reuters · AP",
    "Japan weighs 5-yr defence budget about 70tn yen ($439bn) vs 43tn plan; not final — Reuters",
    "France Fri to back EU authorisation of Tesla assisted driving; vote 15 Dec — Reuters",
    "Six EU public banks plan at least 500m euros defence infrastructure funds, 2 funds possible 2027 — Reuters · Euronext",
    "Tesla starts sending assisted-driving upgrade to some China models Fri; ready 2-6 wks after — Reuters",
    "Kioxia files draft US listing registration Fri; buyback up to 25% of shares, 2.2tn yen — Reuters · Morningstar",
    "AirAsia Fri: mandatory carbon surcharge RM2-RM15 on intl flights from 15 Jan — Reuters · AFP",
    "Sensex closes Fri +429.57 (0.52%) at 83,796.94; Nifty +50.40 to 25,698.90 — Hindu BusinessLine · TradeBrains",
    "Europe stocks open lower Fri; STOXX 600 -0.25% to 654.91 at 08:00 GMT after 6 gains — Reuters · Sharecast",
    "Brent about $93, gold about $3,735/oz in Fri snapshot amid US-Iran tension, haven demand — Moneycontrol · HBL",
    "Verstappen fastest in Abu Dhabi GP FP1 Fri, 1:26.381; Leclerc +0.254, Hamilton +0.292 — BBC · F1i",
    "Real Madrid Fri extend captain Fede Valverde contract to 30 Jun 2031 — Real Madrid · Reuters",
    "Andhra chase 204/5, beat Punjab 203/8 by 5 wkts, reach first Syed Mushtaq Ali final Fri — IANS · UniqueScores",
    "BCCI Fri: KL Rahul replaces Shreyas Iyer as India ODI vice-captain vs Sri Lanka 13-27 Dec — Reuters · ESPNcricinfo",
    "Capt Amarinder Singh quits BJP, returns to Congress Fri after five years — Hindu BusinessLine · Devdiscourse",
    "Esther Wanja Muthoni back in Kenya with baby Fri; Saudi 100-lash sentence overturned 28 Nov — People Daily",
    "M5.3 quake 12:47 UTC Fri, 113km NW of Lata, Solomon Islands, depth 10km — USGS",
    "Baroda beat Vidarbha by 7 wkts, 167/3 chasing 162 Fri; face Andhra in Sunday final — Hollywoodbets · TechWordNews",
]


PINS = {1: (438, 122), 2: (302, 40), 3: (276, 52), 4: (284, 74), 5: (322, 80),
        6: (240, 42), 7: (86, 56), 8: (348, 88), 9: (150, 118), 10: (48, 66),
        11: (406, 66), 12: (414, 52), 13: (302, 90)}


def draw_map(d):
    panel(d, [14, 12, 498, 176], (20, 52, 74), radius=12)
    land = (58, 128, 116)
    blobs = [
        [(30, 52), (92, 34), (150, 44), (138, 82), (104, 96), (70, 86), (40, 78)],      # N America
        [(118, 104), (146, 100), (152, 132), (132, 158), (118, 134)],                  # S America
        [(222, 40), (262, 30), (292, 44), (280, 66), (240, 66), (224, 56)],            # Europe
        [(236, 78), (282, 72), (300, 104), (278, 140), (250, 132), (238, 104)],        # Africa
        [(292, 36), (380, 26), (448, 44), (430, 78), (372, 92), (330, 78), (300, 58)],  # Asia
        [(330, 84), (362, 84), (356, 116), (340, 104)],                                # India
        [(398, 116), (452, 110), (458, 140), (410, 146)],                              # Oceania
    ]
    for b in blobs:
        d.polygon(b, fill=land)
    d.text((26, 20), "WORLD MAP · 13 MAIN STORIES PINNED", font=F(12, bold=True), fill=(190, 230, 220))
    for n, (px, py) in PINS.items():
        d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=AMBER, outline=(60, 40, 10), width=1)
        t = str(n)
        d.text((px - d.textlength(t, font=F(10, bold=True)) / 2, py - 6), t,
               font=F(10, bold=True), fill=INK)
    # timeline along the map foot: real dates, no Friday-washing
    ty = 150
    d.line([34, ty, 472, ty], fill=(150, 200, 210), width=2)
    stops = [(52, "1-2 Dec Papua riots"), (196, "Thu 3 Dec Sarov · Gaza tents"),
             (372, "Fri 4 Dec announcements")]
    for sx, label in stops:
        d.ellipse([sx - 4, ty - 4, sx + 4, ty + 4], fill=AMBER)
        d.text((sx - 8, ty + 7), label, font=F(10, bold=True), fill=(210, 235, 230))
    d.text((26, 132), "TIMELINE", font=F(10, bold=True), fill=(150, 200, 210))


def draw_masthead(d):
    panel(d, [510, 12, 1010, 176], CREAM, radius=12)
    for r in (150, 118, 88, 60):
        d.arc([1010 - r, 12 - r // 2, 1010 + r, 12 + r + r // 2], 90, 210, fill=VIOLET, width=10)
    d.arc([930, 96, 1060, 226], 180, 300, fill=MAGENTA, width=8)
    d.text((532, 22), "THE WORLD IN ONE PAGE", font=F(15, bold=True), fill=VIOLET)
    d.text((532, 42), "41 STORIES · 13 PANELS · 6 CONTINENTS", font=F(13, bold=True), fill=GREY)
    d.text((530, 58), "Friday", font=F(54, serif=True), fill=INK)
    d.text((532, 120), "4 December 2026", font=F(30, serif=True), fill=VIOLET)
    d.text((532, 154), "Friday developments verified · earlier events carry real dates",
           font=F(12, bold=True), fill=GREY)


def draw_ticker(d):
    panel(d, [14, 182, 1010, 208], AMBER, radius=8)
    text = ("TICKER  -6,000 US payrolls  ·  6.00% RBI repo  ·  $51,100 Bitcoin test  ·  "
            "8,700t N. Korea sub  ·  64 Papua-Kendari toll  ·  23 yrs Yoon  ·  Hormuz CLAIM")
    size = 16
    while d.textlength(text, font=F(size, bold=True)) > 972 and size > 10:
        size -= 1
    d.text((26, 187), text, font=F(size, bold=True), fill=INK)


STATUS_FILL = {"OFFICIAL": TEAL, "CLAIM": RED, "CONFIRMED": VIOLET,
               "REPORTED": (150, 96, 20), "TODAY": MAGENTA}


def scene_clip(img, box, kind, accent):
    x0, y0, x1, y1 = box
    scale = 4 if (y1 - y0) < 80 else 2
    tmp = Image.new("RGB", ((x1 - x0) * scale, (y1 - y0) * scale), BG)
    scene(ImageDraw.Draw(tmp), [0, 0, tmp.width, tmp.height], kind, accent)
    img.paste(tmp.resize((x1 - x0, y1 - y0), Image.LANCZOS), (x0, y0))


def lead_card(img, d, x, story, dark):
    n, tag, status, head, deck, src, kind, accent = story
    y0, y1, w = 214, 386, 326
    panel(d, [x, y0, x + w, y1], (34, 26, 64) if dark else CREAM, radius=12)
    scene_clip(img, [x + 8, y0 + 8, x + 118, y1 - 8], kind, accent)
    fg = (246, 241, 231) if dark else INK
    sub = (205, 198, 225) if dark else GREY
    tx = x + 128
    d.ellipse([tx, y0 + 10, tx + 28, y0 + 38], fill=accent)
    t = str(n)
    d.text((tx + 14 - d.textlength(t, font=F(16, bold=True)) / 2, y0 + 15), t,
           font=F(16, bold=True), fill=(255, 255, 255))
    block(d, tx + 34, y0 + 10, tag, F(12, bold=True), w - 172, accent if not dark else AMBER,
          leading=14, max_lines=2)
    chip(d, tx, y0 + 44, status, STATUS_FILL[status])
    y = block(d, tx, y0 + 68, head, F(17, bold=True), w - 138, fg, leading=20, max_lines=3)
    block(d, tx, y + 3, deck, F(11), w - 138, sub, leading=13.5, max_lines=4)
    d.text((tx, y1 - 20), src, font=F(11, bold=True), fill=accent if not dark else AMBER)


def grid_card(img, d, x, y0, story):
    n, tag, status, head, deck, src, kind, accent = story
    w, h = 193, 140
    panel(d, [x, y0, x + w, y0 + h], CREAM, radius=9)
    scene_clip(img, [x + 5, y0 + 5, x + w - 5, y0 + 35], kind, accent)
    sw = d.textlength(src, font=F(9, bold=True)) + 12
    d.rounded_rectangle([x + w - 9 - sw, y0 + 9, x + w - 9, y0 + 25], radius=7, fill=(28, 22, 44))
    d.text((x + w - 3 - sw, y0 + 12), src, font=F(9, bold=True), fill=(246, 241, 231))
    d.ellipse([x + 8, y0 + 39, x + 30, y0 + 61], fill=accent)
    t = str(n)
    d.text((x + 19 - d.textlength(t, font=F(13, bold=True)) / 2, y0 + 43), t,
           font=F(13, bold=True), fill=(255, 255, 255))
    d.text((x + 34, y0 + 40), tag, font=F(10, bold=True), fill=accent)
    chip(d, x + 34, y0 + 53, status, STATUS_FILL[status])
    y = block(d, x + 8, y0 + 74, head, F(13, bold=True), w - 16, INK, leading=15, max_lines=2)
    block(d, x + 8, max(y, y0 + 102), deck, F(10), w - 16, GREY, leading=12, max_lines=3)


def draw_datecheck(d, y0):
    panel(d, [14, y0, 1010, y0 + 34], (84, 24, 34), radius=8)
    d.text((26, y0 + 4), "DATE CHECK — NOT FRIDAY NEWS:", font=F(12, bold=True), fill=AMBER)
    line1 = ("Kyiv mall attack · Nepal 3,915 · WMO El Nino · Kim Jong Un return · "
             "Huang Senate · UBS · Europa Clipper = Thu 3 Dec.")
    line2 = ("Papua riots 1-2 Dec · Sarov blast Thu night · Gaza tents Thu, drowning Wed · Hormuz "
             "1-tanker claim Thu (3-tanker claim also 1 Dec) · Riyadh debris injuries Thu — dated above.")
    x = 26 + d.textlength("DATE CHECK — NOT FRIDAY NEWS:  ", font=F(12, bold=True))
    d.text((x, y0 + 4), line1, font=F(11), fill=(255, 240, 230))
    d.text((26, y0 + 19), line2, font=F(11), fill=(255, 240, 230))


def draw_also(d, y0):
    panel(d, [14, y0, 1010, y0 + 248], (34, 26, 64), radius=10)
    d.text((26, y0 + 5), "ALSO ON FRIDAY — 28 MORE, EACH WITH ITS SOURCE",
           font=F(14, bold=True), fill=AMBER)
    col_w, row_h = 242, 32
    for i, item in enumerate(ALSO):
        col, row = i // 7, i % 7
        x = 24 + col * col_w
        y = y0 + 26 + row * row_h
        d.text((x, y), str(i + 14), font=F(11, bold=True), fill=AMBER)
        block(d, x + 24, y, item, F(9), col_w - 32, (240, 236, 248), leading=10.5, max_lines=3)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    # violet arc sweep behind the whole page, top-left to bottom-right
    for r in (980, 900, 820):
        d.arc([-r // 2, -r // 2, r, r], 20, 95, fill=(52, 36, 104), width=26)
    draw_map(d)
    draw_masthead(d)
    draw_ticker(d)
    for i, n in enumerate((12, 7, 2)):
        lead_card(img, d, 14 + i * 338, BY_N[n], dark=(i == 1))
    rest = [1, 3, 4, 5, 6, 8, 9, 10, 11, 13]
    for i, n in enumerate(rest):
        x = 14 + (i % 5) * 201
        y = 392 + (i // 5) * 148
        grid_card(img, d, x, y, BY_N[n])
    draw_datecheck(d, 686)
    draw_also(d, 726)
    d.text((26, 986), "Every story above carries its source. Friday developments only as Friday news; "
           "earlier events are dated. Hormuz tanker report is an unverified claim.",
           font=F(11, bold=True), fill=(215, 208, 235))
    img.save("entry.png", optimize=True)
    print("entry.png written")


if __name__ == "__main__":
    main()
