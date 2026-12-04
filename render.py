#!/usr/bin/env python3
"""Render entry.png for news-image-20261204.

Build-time only: draws a one-page newspaper front page summarising the
world news of Friday 4 December 2026, from the researched stories below.
Every story was first reported on 4 December 2026 in some time zone;
stories first reported earlier are listed in the DATE CHECK box instead.
Layout: masthead, three lead stories, a dotted world map with numbered
region markers, a 40-story numbered index grouped by region/field, and a
UTC timeline strip. Run: python3 render.py -> writes entry.png
(1024x1024, <= 1 MiB).
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (253, 252, 247)
INK = (18, 18, 18)
RED = (178, 34, 34)
BLUE = (20, 60, 110)
GREY = (90, 90, 90)
RULE = (180, 180, 170)
MAPDOT = (120, 130, 150)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

LEAD = [
    ("KYIV MALL HIT ON THIRD DAY",
     "A Russian drone strikes the Oasis mall in Kyiv before 9am; four die "
     "there, five across the city, 26 hurt — day three of bombing as winter "
     "sets in.",
     "Guardian"),
    ("GAZA DROWNS IN WINTER STORM",
     "Floods swamp 22,500 tents; a five-year-old boy drowns. The UN chief is "
     "'alarmed' and urges Israel to admit tents, pumps and machinery.",
     "UN"),
    ("TRUMP HAILS IRAN BLOCKADE",
     "'The best blockade in naval history,' Trump says, as tankers hit mines "
     "in the Strait of Hormuz and the US marks 100 days of 'Operation "
     "Economic Outcast'.",
     "Washington Post"),
]

# (chip, section, headline, source) -- every story first reported 4 Dec 2026.
# Chips: 1-9 = map regions, $ = markets, T = tech & science, S = sport.
ITEMS = [
    ("3", "EUROPE", "Russia bombs Kyiv mall for third day; 5 killed, 26 hurt", "Guardian"),
    ("3", "EUROPE", "Germany rushes IRIS-T missiles to Ukraine", "Kyiv Independent"),
    ("3", "EUROPE", "Russia summons UK, French envoys over 'fake' transcript", "Malay Mail"),
    ("3", "EUROPE", "Russia claims 918 Ukrainian drones downed overnight", "Reuters"),
    ("3", "EUROPE", "UN: 91 nations back return of deported Ukrainian children", "UN"),
    ("3", "EUROPE", "EU proposes EUR 90bn for Ukraine from frozen Russian assets", "European Commission"),
    ("3", "EUROPE", "Germany first in Europe to deploy Arrow missile shield", "NATO"),
    ("4", "EUROPE", "Estonia opens first embassy in sub-Saharan Africa, Nairobi", "Bytes Europe"),
    ("3", "EUROPE", "Man Utd face relegation fight; Opta gives 41% drop odds", "AFP"),
    ("5", "MIDDLE EAST", "Gaza floods: UN chief urges Israel to open aid access", "UN"),
    ("5", "MIDDLE EAST", "500-troop Gaza force could deploy within 60 days", "Media Line"),
    ("5", "MIDDLE EAST", "21,000+ Gazans wait for medical evacuation", "Gaza health officials"),
    ("5", "MIDDLE EAST", "Trump hails Iran blockade as tankers hit mines in Hormuz", "Washington Post"),
    ("5", "MIDDLE EAST", "Israeli MPs enter talks with Eisenkot after Bennett veto bid", "Knesset"),
    ("1", "AMERICAS", "Trump: Fed Chair Warsh called to praise economy; cut rates", "ANI"),
    ("1", "AMERICAS", "US jobless claims lowest in almost 57 years", "Labor Dept"),
    ("1", "AMERICAS", "Senate grills Nvidia's Huang over China chip smuggling", "USA Today"),
    ("1", "AMERICAS", "Trump open to GOP probe of Huang: 'I want the total truth'", "NY Post"),
    ("1", "AMERICAS", "Senate votes to subpoena Commerce chief Lutnick", "USA Today"),
    ("1", "AMERICAS", "Trump nominates four to TVA board", "Knox News"),
    ("7", "ASIA-PACIFIC", "China stages combat-readiness patrols; Japan stays alert", "Reuters"),
    ("6", "ASIA-PACIFIC", "India passes women's reservation, delimitation bills", "Parliament"),
    ("6", "ASIA-PACIFIC", "RBI decision awaited as rupee firms to 92.74", "RBI"),
    ("8", "ASIA-PACIFIC", "South Korea launches EV plan: 2m cars by 2030", "Korea News"),
    ("7", "ASIA-PACIFIC", "AI-assisted proof of Riemann Hypothesis stirs prize row", "Korea News"),
    ("6", "ASIA-PACIFIC", "Nepal flood death toll jumps to 5,366", "disaster authority"),
    ("4", "AFRICA", "UN seeks $2.8bn to fight hunger in Horn of Africa", "UN"),
    ("4", "AFRICA", "AU, UN set 3-month timeline for South Sudan peace deal", "Peace News"),
    ("4", "AFRICA", "Hakimi, Chawinga named Africa's 2026 Players of the Year", "CAF"),
    ("$", "MARKETS", "Wall Street mixed: Nasdaq +0.34%, S&P +0.06%, Dow -0.20%", "NYSE"),
    ("$", "MARKETS", "Bitcoin breaks below $52,000, a two-year low", "CNBC"),
    ("$", "MARKETS", "Gold +2.2% to $3,759; silver +4% to $46.29", "TradingView"),
    ("$", "MARKETS", "FTSE 100 hits record 10,974.68", "LSE"),
    ("$", "MARKETS", "AMD +7.1%, Micron +5.8% lead chip rally", "NYSE"),
    ("T", "TECH & SCIENCE", "DeepSeek tightens open releases with red-line risk checks", "Reuters"),
    ("T", "TECH & SCIENCE", "Amazon's Ergo tops US open models, trails China's Kimi", "Amazon"),
    ("T", "TECH & SCIENCE", "Rockwell demos offline agentic AI for factories with Nvidia", "PR Newswire"),
    ("T", "TECH & SCIENCE", "US lawmaker questions Nvidia's Mellanox approval in China", "aiandtech"),
    ("S", "SPORT", "Tiger Woods shoots 77 on PGA Tour return", "BBC"),
    ("S", "SPORT", "MLS unveils single-table format for new season", "MLS"),
]

# Big stories deliberately NOT counted as 4 Dec news (first reported earlier).
DATE_CHECK = [
    ("Turkey Corum M5.5 quake, felt in Ankara", "3 Dec"),
    ("WMO: strongest El Nino on record, peaks Dec-Jan", "announced 3 Dec"),
    ("UAE quits Sudan Quad peace group", "announced 2 Dec"),
    ("Newcastle 2-1 Man Utd; Gukesh draws game 7", "3 Dec"),
    ("Estonia closes Russia border for six months", "1 Dec"),
    ("Trump imposes new tariffs; inflation 3.8%", "25 Nov"),
]

# (UTC time, event) for the timeline strip.
TIMELINE = [
    ("00:04", "21,000 Gazans await medical evacuation"),
    ("01:05", "Trump hails Iran blockade"),
    ("01:30", "UN chief 'alarmed' by Gaza flooding"),
    ("02:00", "500-troop Gaza force within 60 days"),
    ("03:30", "Germany rushes IRIS-T to Ukraine"),
    ("07:00", "Russian drone hits Kyiv mall"),
]

# Coarse equirectangular land mask: 40 rows (lat ~72N to -56S), 96 cols
# (lon -180 to +180). Intervals are inclusive column ranges of land.
LAND = [
    [(6, 30), (33, 37), (45, 92)],
    [(8, 30), (33, 36), (44, 93)],
    [(8, 31), (43, 94)],
    [(9, 32), (43, 95)],
    [(10, 33), (42, 95)],
    [(11, 27), (28, 33), (40, 95)],
    [(12, 27), (29, 33), (38, 94)],
    [(13, 24), (29, 33), (38, 48), (50, 93)],
    [(14, 25), (29, 33), (37, 49), (52, 92)],
    [(15, 26), (29, 32), (37, 50), (54, 91)],
    [(16, 27), (37, 50), (54, 90)],
    [(17, 27), (37, 50), (51, 60), (61, 89)],
    [(18, 27), (37, 50), (51, 61), (62, 88)],
    [(18, 24), (37, 51), (52, 58), (62, 70), (72, 86)],
    [(19, 23), (37, 51), (52, 57), (62, 69), (71, 85)],
    [(20, 22), (38, 51), (63, 68), (72, 84)],
    [(20, 22), (39, 51), (63, 67), (73, 83)],
    [(22, 27), (39, 52), (64, 66), (74, 82)],
    [(22, 28), (40, 52), (75, 81)],
    [(22, 29), (41, 52), (76, 80)],
    [(22, 30), (42, 51), (76, 84)],
    [(23, 30), (42, 51), (76, 85)],
    [(23, 30), (43, 50), (77, 86)],
    [(23, 30), (43, 50), (87, 90)],
    [(24, 30), (43, 49), (87, 91)],
    [(24, 30), (44, 49), (82, 91)],
    [(24, 29), (44, 49), (81, 92)],
    [(25, 29), (44, 48), (80, 92)],
    [(25, 29), (44, 48), (80, 92)],
    [(25, 28), (45, 48), (80, 91)],
    [(25, 28), (45, 47), (81, 90)],
    [(26, 28), (45, 47), (82, 89)],
    [(26, 28), (45, 47), (83, 88)],
    [(26, 27), (91, 93)],
    [(26, 27), (91, 92)],
    [(26, 26)],
    [(26, 26)],
    [(26, 26)],
    [(26, 26)],
    [(26, 26)],
]

# (chip label, col, row) for numbered region markers on the map.
MARKERS = [
    ("1", 20, 7), ("2", 26, 22), ("3", 42, 9), ("4", 46, 16),
    ("5", 56, 13), ("6", 66, 14), ("7", 80, 10), ("8", 78, 18),
    ("9", 87, 27),
]

LEGEND = ("1 N. AMERICA   2 S. AMERICA   3 EUROPE   4 AFRICA   5 MIDDLE EAST   "
          "6 S. ASIA   7 E. ASIA   8 SE ASIA   9 OCEANIA")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for w in words:
            trial = (cur + " " + w).strip()
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def draw_center(draw, y, text, fnt, fill=INK):
    draw.text((W // 2, y), text, font=fnt, fill=fill, anchor="ma")


def draw_map(d, x0, y0, w, h):
    """Dotted world map with numbered region markers."""
    col_w = w / 96.0
    row_h = h / 40.0
    for r, intervals in enumerate(LAND):
        cy = y0 + r * row_h + row_h / 2
        for c0, c1 in intervals:
            for c in range(c0, c1 + 1):
                cx = x0 + c * col_w + col_w / 2
                d.ellipse([cx - 1.6, cy - 1.6, cx + 1.6, cy + 1.6], fill=MAPDOT)
    fnum = font(SANS_B, 11)
    for label, c, r in MARKERS:
        cx = x0 + c * col_w + col_w / 2
        cy = y0 + r * row_h + row_h / 2
        d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=RED, outline=(255, 255, 255), width=1)
        d.text((cx, cy - 6), label, font=fnum, fill=(255, 255, 255), anchor="ma")


def render(item_size):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 30
    cw = W - 2 * mx
    y = 18

    # Kicker
    fk = font(SANS_B, 13)
    draw_center(d, y, "THE WORLD IN ONE PAGE  |  ALL STORIES FIRST REPORTED TODAY", fk, RED)
    y += 22
    d.line([(mx, y), (W - mx, y)], fill=INK, width=3)
    y += 8

    # Masthead
    fm = font(SERIF, 40)
    draw_center(d, y, "FRIDAY 4 DECEMBER 2026", fm)
    y += 50
    fs = font(SERIF_R, 15)
    draw_center(d, y, "Forty stories from one day, dated and sourced — map, index and UTC timeline.",
                fs, GREY)
    y += 24
    d.line([(mx, y), (W - mx, y)], fill=INK, width=3)
    d.line([(mx, y + 4), (W - mx, y + 4)], fill=INK, width=1)
    y += 12

    # Lead stories
    fh = font(SERIF, 18)
    fb = font(SANS, 11)
    fsrc = font(SANS_B, 10)
    for head, body, src in LEAD:
        d.text((mx, y), head, font=fh, fill=INK)
        sw = d.textlength("  (" + src + ")", font=fsrc)
        d.text((W - mx - sw, y + 6), "(" + src + ")", font=fsrc, fill=GREY)
        y += 24
        for ln in wrap(d, body, fb, cw):
            d.text((mx, y), ln, font=fb, fill=INK)
            y += 15
        y += 3
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=1)
    y += 8

    # World map
    fmap = font(SANS_B, 12)
    d.text((mx, y), "THE DAY ON THE MAP — numbers match the index", font=fmap, fill=BLUE)
    y += 18
    map_top = y
    draw_map(d, mx, map_top, cw, 172)
    y = map_top + 172 + 4
    fleg = font(SANS, 10)
    draw_center(d, y, LEGEND, fleg, GREY)
    y += 16
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=1)
    y += 8

    # Two-column numbered index
    col_w = (cw - 24) // 2
    fitem = font(SANS, item_size)
    fsec = font(SANS_B, 11)
    fchip = font(SANS_B, 9)
    line_h = item_size + 2
    half = (len(ITEMS) + 1) // 2
    cols = [ITEMS[:half], ITEMS[half:]]
    col_bottom = y
    for ci, col in enumerate(cols):
        x = mx + ci * (col_w + 24)
        cy = y
        cur_sec = None
        for idx, (chip, sec, head, src) in enumerate(col):
            if sec != cur_sec:
                if cur_sec is not None:
                    cy += 2
                d.text((x, cy), sec, font=fsec, fill=BLUE)
                cy += 14
                d.line([(x, cy), (x + col_w, cy)], fill=BLUE, width=1)
                cy += 4
                cur_sec = sec
            n = idx + 1 if ci == 0 else half + idx + 1
            # chip circle
            cx, cy0 = x + 8, cy + 6
            d.ellipse([cx - 8, cy0 - 8, cx + 8, cy0 + 8], fill=RED)
            d.text((cx, cy0 - 5), chip, font=fchip, fill=(255, 255, 255), anchor="ma")
            text = "%d. %s  (%s)" % (n, head, src)
            lines = wrap(d, text, fitem, col_w - 22)
            for ln in lines:
                d.text((x + 20, cy), ln, font=fitem, fill=INK)
                cy += line_h
            cy += 1
        col_bottom = max(col_bottom, cy)
    y = col_bottom + 4
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=1)
    y += 8

    # DATE CHECK box
    fdc = font(SANS_B, 12)
    fdi = font(SANS, 10)
    box_top = y
    d.rectangle([(mx, y), (W - mx, y + 20)], fill=RED)
    d.text((mx + 8, y + 3), "DATE CHECK — big stories NOT from today (first reported earlier)",
           font=fdc, fill=(255, 255, 255))
    y += 25
    dc_half = (len(DATE_CHECK) + 1) // 2
    dc_cols = [DATE_CHECK[:dc_half], DATE_CHECK[dc_half:]]
    dc_bottom = y
    for ci, col in enumerate(dc_cols):
        x = mx + 8 + ci * (col_w + 8)
        cy = y
        for head, when in col:
            lines = wrap(d, head + " — " + when, fdi, col_w - 8)
            for ln in lines:
                d.text((x, cy), ln, font=fdi, fill=(60, 60, 60))
                cy += 12
            cy += 0
        dc_bottom = max(dc_bottom, cy)
    y = dc_bottom + 4
    d.rectangle([(mx, box_top), (W - mx, y)], outline=RED, width=2)
    y += 8

    # UTC timeline strip
    ftl = font(SANS_B, 11)
    ftt = font(SANS, 10)
    d.text((mx, y), "THE DAY IN UTC", font=ftl, fill=BLUE)
    y += 15
    tl_y = y
    d.line([(mx, tl_y + 4), (W - mx, tl_y + 4)], fill=RULE, width=2)
    n = len(TIMELINE)
    for i, (t, ev) in enumerate(TIMELINE):
        tx = mx + i * (cw / (n - 1))
        d.ellipse([tx - 4, tl_y, tx + 4, tl_y + 8], fill=RED)
        d.text((tx, tl_y + 10), t, font=ftt, fill=INK, anchor="ma")
        # event label under the time; first anchored left, last right so
        # nothing runs off the page.
        if i == 0:
            anchor, lx = "la", mx
        elif i == n - 1:
            anchor, lx = "ra", W - mx
        else:
            anchor, lx = "ma", tx
        for j, ln in enumerate(wrap(d, ev, ftt, 112)):
            d.text((lx, tl_y + 24 + j * 12), ln, font=ftt, fill=GREY, anchor=anchor)
    y = tl_y + 24 + 24

    # Footer (one line)
    ff = font(SANS, 10)
    draw_center(d, y, "Sources: Reuters, Guardian, UN, USA Today, AFP, Kyiv Independent, "
                       "CNBC, ANI, Knesset, CAF — compiled 4 Dec 2026.",
                ff, GREY)
    y += 13
    return img, y


def main():
    for size in (11, 10, 9):
        img, used = render(size)
        if used <= H - 6:
            print(f"rendered with item font {size}, used height {used}/{H}")
            break
    else:
        print(f"WARNING: overflow, used height {used}/{H}")
    img.save("entry.png", optimize=True)
    import os
    print("entry.png bytes:", os.path.getsize("entry.png"))


if __name__ == "__main__":
    main()
