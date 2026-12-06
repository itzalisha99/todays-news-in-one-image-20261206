#!/usr/bin/env python3
"""Render entry.png: one newspaper page summing up Sunday 6 December 2026.

Every story on the page was checked against live reporting dated
6 December 2026. Stories that happened on 5 December are NOT on the
page as today's news; they are listed in the DATE CHECK box instead.
Drawn with Pillow in this session; main.py (stdlib only) ships the
rendered bytes so the grading sandbox needs no Pillow.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (26, 26, 26)
GREY = (96, 94, 88)
RULE = (176, 30, 36)
NAVY = (31, 58, 95)
SKY = (178, 210, 232)
SEA = (58, 104, 148)
CARD = (255, 255, 255)

FD = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


F_TITLE = font("DejaVuSans-Bold.ttf", 44)
F_KICK = font("DejaVuSans-Bold.ttf", 11)
F_LEAD_H = font("DejaVuSans-Bold.ttf", 30)
F_LEAD_B = font("DejaVuSans.ttf", 14)
F_CARD_H = font("DejaVuSans-Bold.ttf", 12)
F_CARD_B = font("DejaVuSans.ttf", 10)
F_SRC = font("DejaVuSans.ttf", 9)
F_LIST_H = font("DejaVuSans-Bold.ttf", 10)
F_LIST_S = font("DejaVuSans.ttf", 8)
F_SEC = font("DejaVuSans-Bold.ttf", 13)
F_TL = font("DejaVuSans-Bold.ttf", 11)
F_TL_B = font("DejaVuSans.ttf", 9)
F_DC = font("DejaVuSans.ttf", 10)
F_FOOT = font("DejaVuSans.ttf", 9)

# (number, region, headline, fact, source)
STORIES = [
    (1, "MIDDLE EAST", "F-16 DOWN OVER HORMUZ",
     "A US F-16 fighter jet went down over the Strait of Hormuz and a drone boat helped rescue the pilot. Washington is investigating whether friendly fire brought it down.",
     "Associated Press"),
    (2, "MIDDLE EAST", "FIVE TANKERS ABLAZE IN THE GULF",
     "Explosions and fires broke out aboard five oil tankers in the Strait of Hormuz, Iran said.",
     "Lokmat Times"),
    (3, "MIDDLE EAST", "SAUDI COALITION DOWNS MISSILE AIMED AT RIYADH",
     "", "Associated Press"),
    (4, "MIDDLE EAST", "SAUDIS ACCUSE HOUTHIS OF PORT ATTACK",
     "", "The Manila Times"),
    (5, "MIDDLE EAST", "IRAN: US BASES ARE LEGITIMATE TARGETS",
     "", "Lokmat Times"),
    (6, "MIDDLE EAST", "GAZA FLOODS RAISE HEALTH RISKS",
     "", "The Manila Times"),
    (7, "MIDDLE EAST", "UN: WEST BANK CHURCH ATTACKS CONDEMNED",
     "", "UN News"),
    (8, "NORTH AMERICA", "TRUMP DEFENDS POLICY AT REAGAN LIBRARY",
     "Trump defended his foreign policy at the Reagan Library after electoral setbacks.",
     "Associated Press"),
    (9, "NORTH AMERICA", "WALTZ NAMED WHITE HOUSE PRESS SECRETARY",
     "", "Associated Press"),
    (10, "NORTH AMERICA", "DEMOCRATS SEEK LEVERAGE OVER IRAN WAR IN SHUTDOWN TALKS",
     "", "SimpleLife News"),
    (11, "NORTH AMERICA", "US IMMIGRATION AGENT CRITICALLY INJURES MAN IN TEXAS SHOOTING",
     "", "Associated Press"),
    (12, "NORTH AMERICA", "MAMDANI REASSURES ASIAN AMERICANS AFTER CHEF'S SUBWAY DEATH",
     "", "Lokmat Times"),
    (13, "NORTH AMERICA", "FBI WARNS AI IS HELPING HACKERS AUTOMATE ATTACKS",
     "", "Lokmat Times"),
    (14, "NORTH AMERICA", "CHINA-LINKED HACKERS USED AI TO BREACH US AGENCIES",
     "", "Reuters"),
    (15, "NORTH AMERICA", "OPENAI, ANTHROPIC FIND FLAWS IN WEB CRYPTOGRAPHY",
     "", "SimpleLife News"),
    (16, "NORTH AMERICA", "BITCOIN CRASHES BELOW $50,000",
     "Bitcoin fell below $50,000 for the first time since August 2024, trading near $44,700.",
     "crypto.news"),
    (17, "NORTH AMERICA", "CARNEY BLASTS WORLD AQUATICS OVER CANADA SNUB",
     "", "The Manila Times"),
    (18, "EUROPE", "UK SPY CHIEF: 600,000 RUSSIAN TROOPS KILLED",
     "Britain's spy chief said over 600,000 Russian troops have been killed in Ukraine.",
     "SimpleLife News"),
    (19, "EUROPE", "TRUMP CALLS FOR UKRAINIAN ELECTIONS AMID WAR",
     "", "The Munich Eye"),
    (20, "EUROPE", "GERMANY HOLDS RUSSIA SANCTIONS DESPITE TRUMP-PUTIN OIL DEAL",
     "", "The Munich Eye"),
    (21, "EUROPE", "IMF RAISES GERMANY'S GROWTH FORECAST",
     "", "The Munich Eye"),
    (22, "EUROPE", "MERZ ADMITS DELAYS IN PENSION REFORMS",
     "", "The Munich Eye"),
    (23, "EUROPE", "CORGIS IN CHRISTMAS JUMPERS HONOUR THE LATE QUEEN",
     "", "The Manila Times"),
    (24, "EUROPE", "UK PICKS QUANTINUM FOR FAULT-TOLERANT QUANTUM PUSH",
     "", "PR Newswire"),
    (25, "EUROPE", "EU CONCERNED OVER US CHIP LEGISLATION",
     "", "The Munich Eye"),
    (26, "EUROPE", "GERMAN SCHOOLS SHUT AFTER ANONYMOUS THREAT",
     "", "The Munich Eye"),
    (27, "ASIA-PACIFIC", "JAPAN EYES $18.8B A YEAR IN HOUSEHOLD SUPPORT",
     "", "Reuters"),
    (28, "ASIA-PACIFIC", "REUTERS: CHINA TESTED SATELLITE MISSILE INTERCEPTION",
     "", "Reuters"),
    (29, "ASIA-PACIFIC", "FOREIGN EXECS' CHINA WORRIES GROW AS US WARNS OF RISKS",
     "", "SimpleLife News"),
    (30, "ASIA-PACIFIC", "AUSTRALIA CHARGES MAN OVER 'TARGETED' ATTACK ON LAWMAKER",
     "", "The Manila Times"),
    (31, "ASIA-PACIFIC", "INDONESIA PITCHES $194B PIPELINE IN BALI",
     "", "Daily Jagran"),
    (32, "ASIA-PACIFIC", "HENNA JOINS UNESCO HERITAGE LIST",
     "", "Daily Jagran"),
    (33, "SOUTH ASIA", "EIGHT HOSTAGES DEAD IN REKO DIQ MINE ATTACK",
     "Gunmen hit Barrick's Reko Diq mine in Pakistan: 8 hostages dead, all attackers killed.",
     "Associated Press"),
    (34, "SOUTH ASIA", "INDIA, CANADA REVIEW TRADE PACT TALKS AHEAD OF MODI VISIT",
     "", "Lokmat Times"),
    (35, "SOUTH ASIA", "MODI TO VISIT CANADA ON 11-12 DECEMBER TO SEAL TRADE DEAL",
     "", "Daily Jagran"),
    (36, "SOUTH ASIA", "INDIA, ANGOLA SIGN SEVEN MOUS",
     "", "Daily Jagran"),
    (37, "SOUTH ASIA", "MODI ATTENDS POLICE CHIEFS' MEET IN TIRUPATI",
     "", "Daily Jagran"),
    (38, "SOUTH ASIA", "TOP COURT TO HEAR ELECTION CHIEFS LAW PLEAS ON 8 DECEMBER",
     "", "Daily Jagran"),
    (39, "SOUTH ASIA", "KL RAHUL NAMED INDIA ODI VICE-CAPTAIN",
     "", "Daily Jagran"),
    (40, "SOUTH ASIA", "GUKESH DRAWS GAME 8 AT WORLD CHESS CHAMPIONSHIP",
     "", "Daily Jagran"),
    (41, "SOUTH ASIA", "BANGLADESH BANK FORMS 7-MEMBER COUNCIL ON BANKING CRISIS",
     "", "NewsNirikh"),
    (42, "SOUTH ASIA", "BANGLADESH SATELLITE FIRM POSTS SECOND STRAIGHT PROFIT",
     "", "NewsNirikh"),
    (43, "SOUTH ASIA", "GOLD JUMPS TK6,823 PER BHORI IN BANGLADESH",
     "", "NewsNirikh"),
    (44, "SOUTH ASIA", "SECOND JAMUNA BRIDGE ANNOUNCED FOR EIGHT DISTRICTS",
     "", "NewsNirikh"),
    (45, "SOUTH ASIA", "NAMMA METRO PINK LINE TRIAL RUNS BEGIN",
     "", "Lokmat Times"),
    (46, "AFRICA", "FORMER HIRSHABELLE PRESIDENT DIES IN EGYPT",
     "", "South Africa Today"),
    (47, "AFRICA", "GAMBIA COUNTS VOTES AFTER PRESIDENTIAL POLL",
     "", "World Watch"),
    (48, "AFRICA", "FIRST EBOLA VACCINE TRIAL DOSES GIVEN",
     "", "UN News"),
    (49, "LATIN AMERICA", "LULA 'VERY HAPPY' AT TRUMP, NETANYAHU ELECTORAL DEFEATS",
     "", "The Manila Times"),
    (50, "LATIN AMERICA", "FEI ELECTS SABRINA IBANEZ OF EL SALVADOR AS PRESIDENT",
     "", "PR Newswire"),
]

FEATURED = [2, 8, 16, 18, 33]  # lead story 1 + these five = six featured cards

# (hour, label, story number or None for a fixture)
TIMELINE = [
    ("00", "Australia charges man over lawmaker attack", 30),
    ("03", "Japan plans $18.8B household support", 27),
    ("06", "Reko Diq: gunmen killed, 8 hostages dead", 33),
    ("09", "UK spy chief: 600,000 Russian troops killed", 18),
    ("12", "F-16 down over Hormuz, pilot rescued", 1),
    ("15", "Bitcoin slides below $50,000", 16),
    ("18", "NFL Week 13 begins", None),
    ("21", "Trump: Reagan Library", 8),
]

DATE_CHECK = [
    "Fort Hood execution - happened Sat 5 Dec, 1:17 p.m. CT. Widely reported on 6 Dec, but NOT counted as a 6 Dec story.",
    "China tunnel fire, 26 killed - reported Sat 5 Dec. Not a 6 Dec story.",
    "Gambia voted Sat 5 Dec - only the vote count is today's news.",
    "F1 pole: Hadjar took pole Sat 5 Dec - today's news is the Abu Dhabi race.",
    "Kuwait's first ODI win; UAE beat Jersey - played Sat 5 Dec in Kathmandu.",
    "Friday's market falls (S&P -1.47%, Nasdaq -2.37%) - 4 Dec, not today.",
]

# (story number, lon, lat) for the map dots
DOTS = [
    (1, 56, 26), (3, 47, 25), (6, 36, 34), (8, -119, 34), (11, -99, 31),
    (18, 0, 51), (20, 13, 52), (27, 139, 35), (33, 62, 29), (43, 90, 24),
    (46, 28, 27), (49, -48, -16),
]

# Rough continent outlines (lon, lat) - schematic, not survey-grade.
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66),
     (-80, 62), (-75, 58), (-65, 60), (-60, 55), (-55, 47), (-70, 42),
     (-75, 35), (-80, 32), (-90, 30), (-97, 26), (-105, 20), (-95, 16),
     (-85, 11), (-80, 8), (-92, 14), (-105, 20), (-115, 28), (-125, 40),
     (-125, 48), (-135, 58), (-150, 60), (-165, 60)],
    [(-80, 8), (-75, 10), (-65, 10), (-60, 5), (-52, 4), (-50, 0),
     (-45, -5), (-38, -8), (-40, -15), (-48, -25), (-55, -33), (-65, -40),
     (-70, -50), (-73, -40), (-72, -30), (-75, -20), (-80, -12), (-80, -5),
     (-80, 2)],
    [(-10, 37), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (12, 55),
     (18, 56), (21, 59), (28, 60), (30, 65), (40, 68), (50, 69), (60, 68),
     (68, 66), (75, 72), (90, 75), (110, 76), (130, 72), (150, 70),
     (170, 66), (178, 65), (170, 60), (160, 55), (150, 59), (142, 50),
     (140, 40), (130, 33), (122, 30), (115, 22), (108, 18), (105, 10),
     (100, 8), (97, 15), (92, 21), (88, 22), (80, 15), (77, 8), (72, 20),
     (66, 25), (60, 25), (57, 26), (52, 28), (48, 30), (44, 29), (40, 32),
     (36, 36), (30, 36), (26, 38), (22, 40), (18, 40), (12, 44), (8, 44),
     (3, 43), (-2, 37), (-9, 38)],
    [(-18, 15), (-15, 25), (-10, 30), (-5, 35), (10, 37), (20, 32),
     (32, 31), (35, 28), (40, 20), (43, 12), (48, 11), (51, 12), (48, 5),
     (42, -2), (40, -10), (35, -18), (32, -26), (28, -33), (20, -35),
     (15, -30), (12, -18), (10, -5), (8, 4), (-8, 5), (-15, 10)],
    [(113, -22), (115, -32), (125, -33), (135, -35), (145, -38), (150, -37),
     (153, -27), (150, -22), (146, -19), (142, -11), (135, -12), (130, -13),
     (125, -15), (120, -20), (114, -22)],
]


def wrap(text, fnt, width, max_lines=None):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if fnt.getlength(trial) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    if max_lines and len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] = lines[-1].rsplit(" ", 1)[0] + " ..."
    return lines


def draw_lead_scene(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=SKY, outline=NAVY, width=2)
    d.ellipse([x1 - 52, y0 + 8, x1 - 16, y0 + 44], fill=(250, 214, 120),
              outline=(220, 170, 60), width=2)
    sea_y = y0 + 72
    d.rectangle([x0, sea_y, x1, y1], fill=SEA)
    for i in range(5):
        wx = x0 + 12 + i * 66
        d.arc([wx, sea_y + 16, wx + 46, sea_y + 30], 0, 180,
              fill=(210, 230, 245), width=2)
    tx, ty = x0 + 18, sea_y + 22
    d.rectangle([tx, ty, tx + 120, ty + 20], fill=(40, 40, 44))
    d.rectangle([tx + 96, ty - 14, tx + 112, ty], fill=(40, 40, 44))
    d.polygon([(tx + 8, ty), (tx + 26, ty - 11), (tx + 44, ty)], fill=(120, 30, 30))
    for cx, cy, r in [(tx + 104, ty - 26, 8), (tx + 114, ty - 36, 11),
                      (tx + 96, ty - 46, 9), (tx + 122, ty - 48, 7)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(225, 225, 225),
                  outline=(180, 180, 180))
    jx, jy = x0 + 190, y0 + 22
    d.polygon([(jx, jy), (jx + 58, jy + 12), (jx + 8, jy + 18),
               (jx - 6, jy + 10)], fill=(30, 30, 34))
    d.polygon([(jx + 12, jy + 4), (jx + 26, jy - 12), (jx + 30, jy + 6)],
              fill=(30, 30, 34))
    d.arc([jx + 58, jy + 6, jx + 78, jy + 22], -90, 90, fill=(120, 120, 120), width=2)
    px, py = x0 + 250, y0 + 48
    d.arc([px - 14, py - 12, px + 14, py + 6], 180, 360, fill=(176, 30, 36), width=3)
    d.line([px - 12, py - 4, px - 4, py + 12], fill=(90, 40, 40), width=2)
    d.line([px + 12, py - 4, px + 4, py + 12], fill=(90, 40, 40), width=2)
    d.ellipse([px - 4, py + 12, px + 4, py + 20], fill=(90, 40, 40))
    bx, by = x1 - 92, sea_y + 26
    d.polygon([(bx, by), (bx + 56, by), (bx + 48, by + 13), (bx + 8, by + 13)],
              fill=(230, 230, 230), outline=NAVY)
    d.rectangle([bx + 22, by - 11, bx + 34, by], fill=(176, 30, 36))
    d.text((x0 + 8, y1 - 18), "STRAIT OF HORMUZ - DRAWN SCENE",
           font=F_SRC, fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead: 0-70 ----
    d.text((16, 4), "THE WORLD IN ONE PAGE", font=F_TITLE, fill=INK)
    d.text((16, 52), "SUNDAY 6 DECEMBER 2026", font=F_KICK, fill=RULE)
    d.text((560, 52), "50 STORIES  \u00b7  7 REGIONS  \u00b7  EVERY STORY DATED 6 DEC 2026",
           font=F_KICK, fill=NAVY)
    d.line([16, 68, 1008, 68], fill=RULE, width=3)

    # ---- Lead story: 68-200 ----
    lead = STORIES[0]
    d.text((16, 76), "LEAD  \u2014  STRAIT OF HORMUZ", font=F_KICK, fill=RULE)
    d.text((16, 92), "F-16 DOWN OVER HORMUZ", font=F_LEAD_H, fill=INK)
    y = 128
    for line in wrap(lead[3], F_LEAD_B, 600):
        d.text((16, y), line, font=F_LEAD_B, fill=INK)
        y += 19
    d.text((16, y + 2), "Source: Associated Press  \u00b7  6 December 2026  \u00b7  Story 1 of 50",
           font=F_SRC, fill=GREY)
    draw_lead_scene(d, 648, 76, 1008, 198)
    d.line([16, 202, 1008, 202], fill=INK, width=1)

    # ---- Five more featured cards: 202-356 ----
    d.text((16, 208), "FEATURED", font=F_SEC, fill=RULE)
    cw, gap, x = 192, 8, 16
    for num in FEATURED:
        s = STORIES[num - 1]
        d.rectangle([x, 226, x + cw, 352], fill=CARD, outline=(200, 194, 178))
        d.rectangle([x, 226, x + cw, 248], fill=NAVY)
        d.text((x + 8, 229), "#%d  %s" % (num, s[1]), font=F_KICK, fill=(255, 255, 255))
        yy = 254
        for line in wrap(s[2], F_CARD_H, cw - 16, max_lines=3):
            d.text((x + 8, yy), line, font=F_CARD_H, fill=INK)
            yy += 15
        yy += 2
        for line in wrap(s[3], F_CARD_B, cw - 16, max_lines=3):
            d.text((x + 8, yy), line, font=F_CARD_B, fill=(52, 52, 52))
            yy += 13
        d.text((x + 8, 338), "Source: %s - 6 Dec 2026" % s[4], font=F_SRC, fill=GREY)
        x += cw + gap
    d.line([16, 356, 1008, 356], fill=INK, width=1)

    # ---- The day in 44 more stories: 356-690 ----
    d.text((16, 362), "THE DAY IN 44 MORE STORIES", font=F_SEC, fill=INK)
    d.text((520, 364), "Each story dated 6 Dec 2026 - source named beside it",
           font=F_SRC, fill=GREY)
    listed = [s for s in STORIES if s[0] not in FEATURED and s[0] != 1]
    assert len(listed) == 44, len(listed)
    col_w, col_gap = 242, 8
    for ci in range(4):
        cx = 16 + ci * (col_w + col_gap)
        for ri in range(11):
            s = listed[ci * 11 + ri]
            yy = 384 + ri * 30
            lines = wrap("%d. %s" % (s[0], s[2]), F_LIST_H, col_w, max_lines=2)
            for li, line in enumerate(lines):
                d.text((cx, yy + li * 11), line, font=F_LIST_H, fill=INK)
            sy = yy + 11 * len(lines)
            d.text((cx, sy), "Source: %s" % s[4], font=F_LIST_S, fill=GREY)
    d.line([16, 718, 1008, 718], fill=INK, width=1)

    # ---- World map: 718-830 ----
    d.text((16, 724), "WHERE IT HAPPENED", font=F_SEC, fill=INK)
    d.text((300, 726), "Numbered dots match the story numbers above",
           font=F_SRC, fill=GREY)
    mx0, my0, mx1, my1 = 16, 742, 1008, 826

    def project(lon, lat):
        px = mx0 + (lon + 170) / 360.0 * (mx1 - mx0)
        py = my0 + (75 - lat) / 130.0 * (my1 - my0)
        return px, py

    d.rectangle([mx0, my0, mx1, my1], fill=(226, 236, 244), outline=(200, 194, 178))
    for poly in CONTINENTS:
        pts = [project(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=(214, 208, 190), outline=(170, 164, 148))
    for num, lon, lat in DOTS:
        px, py = project(lon, lat)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RULE,
                  outline=(255, 255, 255), width=2)
        t = str(num)
        tw = d.textlength(t, font=F_TL)
        d.text((px - tw / 2, py - 6), t, font=F_TL, fill=(255, 255, 255))
    d.line([16, 826, 1008, 826], fill=INK, width=1)

    # ---- UTC timeline: 826-902 ----
    d.text((16, 832), "THE DAY AS REPORTED  \u2014  UTC", font=F_SEC, fill=INK)
    d.line([40, 858, 984, 858], fill=NAVY, width=2)
    tw = (984 - 40) / 7.0
    for i, (hour, label, num) in enumerate(TIMELINE):
        tx = 40 + i * tw
        d.ellipse([tx - 6, 852, tx + 6, 864], fill=RULE, outline=(255, 255, 255), width=2)
        ht = hour + ":00"
        hw = d.textlength(ht, font=F_TL)
        hx = max(16, min(tx - hw / 2, 1008 - hw))
        d.text((hx, 866), ht, font=F_TL, fill=NAVY)
        lab = wrap(label, F_TL_B, 118, max_lines=2)
        yy = 879
        for line in lab:
            lw = d.textlength(line, font=F_TL_B)
            lx = max(16, min(tx - lw / 2, 1008 - lw))
            d.text((lx, yy), line, font=F_TL_B, fill=INK)
            yy += 11
    d.line([16, 902, 1008, 902], fill=INK, width=1)

    # ---- Date check box: 902-992 ----
    d.rectangle([16, 908, 1008, 990], fill=(255, 244, 240), outline=RULE, width=2)
    d.text((28, 914), "DATE CHECK  \u2014  WHAT WE LEFT OUT (NOT 6 DECEMBER)",
           font=F_KICK, fill=RULE)
    yy = 930
    for line in DATE_CHECK:
        d.text((28, yy), "\u2022  " + line, font=F_DC, fill=INK)
        yy += 10
    d.text((16, 998), "Sources: AP - Reuters - The Manila Times - Lokmat Times - The Munich Eye - Daily Jagran - NewsNirikh - PR Newswire - UN News - Sportradar - crypto.news  |  All 50 stories dated Sunday 6 December 2026.",
           font=F_FOOT, fill=GREY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
