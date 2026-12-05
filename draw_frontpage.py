#!/usr/bin/env python3
"""Draw 'THE SUNDAY GLOBE' — a 1024x1024 newspaper front page summing up
Sunday 6 December 2026, using only the five verified stories in the brief.
Flat-color Pillow vector art only; no photos, no network, no external images.
Output: entry.png (1024x1024) next to this script."""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 36                      # side margin
CW = W - 2 * M              # content width = 952

PAPER = (248, 244, 233)
INK = (27, 27, 27)
MUTED = (90, 84, 72)
RED = (169, 50, 38)
BLUE = (31, 78, 121)
TEAL = (46, 125, 107)
TEAL_DARK = (31, 92, 79)
GOLD = (201, 162, 39)
SKY = (207, 224, 234)
SAND = (232, 214, 178)
RULE = (27, 27, 27)
LIGHT_RULE = (180, 172, 156)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, fnt, max_w, draw):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_para(d, x, y, text, fnt, max_w, fill, line_h):
    """Draw wrapped paragraph; return y just below last line."""
    for line in wrap(text, fnt, max_w, d):
        d.text((x, y), line, font=fnt, fill=fill)
        y += line_h
    return y


def text_w(d, text, fnt):
    return d.textlength(text, font=fnt)


# ---------------------------------------------------------------- canvas
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ================================================================ MASTHEAD
# y 22 .. 136
f_title = font(SERIF_B, 62)
title = "THE SUNDAY GLOBE"
d.text(((W - text_w(d, title, f_title)) / 2, 22), title, font=f_title, fill=INK)

f_date = font(SANS_B, 20)
f_tag = font(SANS, 15)
date_txt = "SUNDAY 6 DECEMBER 2026"
d.text((M, 96), date_txt, font=f_date, fill=RED)
tag_txt = "ONE PAGE  ·  THE WHOLE DAY  ·  SUNDAY EDITION"
d.text((W - M - text_w(d, tag_txt, f_tag), 99), tag_txt, font=f_tag, fill=MUTED)

d.line([(M, 128), (W - M, 128)], fill=RULE, width=3)
d.line([(M, 133), (W - M, 133)], fill=RULE, width=1)

# ================================================================ LEAD: F1
# y 144 .. 436 ; divider at 448
f_kick = font(SANS_B, 15)
f_lead_head = font(SERIF_B, 40)
f_lead_body = font(SERIF, 20)
f_src = font(SANS_B, 14)

ly = 144
d.text((M, ly), "FORMULA 1  ·  ABU DHABI GRAND PRIX  ·  SEASON FINALE",
       font=f_kick, fill=RED)
ly += 20
lead_head = "Formula 1 closes its season today in Abu Dhabi"
ly = draw_para(d, M, ly, lead_head, f_lead_head, CW, INK, 46)
ly += 4

# --- lead scene: Yas Marina, 952 x 100
sx, sy, sw, sh = M, ly, CW, 100
d.rectangle([sx, sy, sx + sw, sy + sh], fill=SKY)
d.ellipse([sx + sw - 108, sy + 10, sx + sw - 58, sy + 60], fill=(240, 196, 90))
for gx in range(sx + 20, sx + 420, 86):
    d.rectangle([gx, sy + 18, gx + 76, sy + 54], fill=(120, 130, 140))
    d.rectangle([gx + 6, sy + 26, gx + 70, sy + 34], fill=(240, 240, 235))
    d.rectangle([gx + 6, sy + 40, gx + 70, sy + 48], fill=(240, 240, 235))
d.rectangle([sx, sy + 62, sx + sw, sy + sh], fill=(58, 58, 58))
d.line([(sx, sy + 62), (sx + sw, sy + 62)], fill=(250, 250, 250), width=2)
for dx in range(sx + 8, sx + sw, 46):
    d.rectangle([dx, sy + 80, dx + 24, sy + 85], fill=(250, 250, 250))
# F1 car (flat red)
cx, cy = sx + 430, sy + 66
d.polygon([(cx, cy + 22), (cx + 26, cy + 22), (cx + 40, cy + 10),
           (cx + 96, cy + 8), (cx + 128, cy + 18), (cx + 150, cy + 18),
           (cx + 150, cy + 26), (cx, cy + 26)], fill=RED)
d.polygon([(cx + 96, cy + 8), (cx + 108, cy - 6), (cx + 126, cy - 6),
           (cx + 128, cy + 18)], fill=(120, 30, 24))
d.rectangle([cx - 12, cy + 2, cx + 2, cy + 26], fill=(120, 30, 24))
d.rectangle([cx + 146, cy + 14, cx + 162, cy + 26], fill=(120, 30, 24))
d.ellipse([cx + 22, cy + 20, cx + 52, cy + 36], fill=(20, 20, 20))
d.ellipse([cx + 108, cy + 20, cx + 138, cy + 36], fill=(20, 20, 20))
d.ellipse([cx + 30, cy + 24, cx + 44, cy + 32], fill=(200, 200, 200))
d.ellipse([cx + 116, cy + 24, cx + 130, cy + 32], fill=(200, 200, 200))
# checkered flag on a pole, right
fx = sx + sw - 190
d.rectangle([fx, sy + 6, fx + 4, sy + 62], fill=INK)
for r in range(3):
    for c in range(4):
        col = INK if (r + c) % 2 == 0 else (255, 255, 255)
        d.rectangle([fx + 4 + c * 13, sy + 6 + r * 13,
                     fx + 4 + c * 13 + 13, sy + 6 + r * 13 + 13], fill=col)
d.rectangle([fx + 4, sy + 6, fx + 56, sy + 45], outline=INK, width=1)
ly = sy + sh + 8

lead_body = ("The finale runs today at the Yas Marina Circuit, the final round "
             "of the 2026 championship, after the series confirmed on 10 November "
             "that the Gulf finale would go ahead.")
n = len(wrap(lead_body, f_lead_body, CW, d))
print("lead body lines:", n)
assert n <= 2, "lead body overflow"
ly = draw_para(d, M, ly, lead_body, f_lead_body, CW, INK, 25)
ly += 4
d.text((M, ly), "Source: Formula 1 / BBC Sport  ·  6 December 2026",
       font=f_src, fill=BLUE)
ly += 18
assert ly <= 448, f"lead overruns divider: {ly}"

d.line([(M, 448), (W - M, 448)], fill=RULE, width=2)

# ================================================================ ROW 2: two cards
# y 458 .. 728  (270 tall), each 466 wide
ROW2_Y, ROW2_H = 458, 270
CARD_W = (CW - 20) // 2   # 466
f_card_head = font(SERIF_B, 25)
f_card_body = font(SERIF, 16)
f_card_src = font(SANS_B, 13)


def scene_gambia(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 238, 232))
    dx, dy = x + w // 2 - 50, y + 8
    d.ellipse([dx, dy, dx + 100, dy + 20], fill=TEAL)
    d.rectangle([dx, dy + 10, dx + 100, dy + 40], fill=TEAL)
    d.ellipse([dx, dy + 30, dx + 100, dy + 50], fill=TEAL_DARK)
    d.ellipse([dx + 16, dy + 3, dx + 84, dy + 15], fill=(210, 230, 224))
    for mx, my, col in [(dx + 6, y + 0, RED), (dx + 42, y + 0, GOLD),
                        (dx + 78, y + 2, BLUE), (dx - 30, y + 24, RED),
                        (dx + 112, y + 20, GOLD)]:
        d.ellipse([mx, my, mx + 12, my + 12], fill=col)
    bx = x + 18
    d.rectangle([bx, y + 26, bx + 52, y + h - 4], fill=(196, 164, 110))
    d.polygon([(bx - 5, y + 26), (bx + 26, y + 10), (bx + 57, y + 26)],
              fill=(150, 118, 70))
    d.rectangle([bx + 18, y + 36, bx + 34, y + 42], fill=INK)
    rx = x + w - 82
    d.ellipse([rx, y + 30, rx + 56, y + 44], fill=(120, 130, 140))
    d.rectangle([rx, y + 37, rx + 56, y + h - 4], fill=(120, 130, 140))
    d.ellipse([rx, y + h - 14, rx + 56, y + h], fill=(90, 100, 110))


def scene_israel(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    bx = x + 26
    # dome sits on the entablature
    d.pieslice([bx + 62, y - 2, bx + 122, y + 30], 180, 360, fill=(120, 130, 140))
    d.rectangle([bx + 90, y - 8, bx + 94, y + 2], fill=(120, 130, 140))
    d.rectangle([bx - 8, y + 22, bx + 192, y + 32], fill=(210, 198, 170))
    d.rectangle([bx, y + 32, bx + 184, y + h], fill=(232, 222, 196))
    for i in range(5):
        cx0 = bx + 10 + i * 37
        d.rectangle([cx0, y + 34, cx0 + 14, y + h - 2],
                    fill=(250, 244, 226), outline=(170, 160, 140), width=1)
    # deadline clock, right
    kx, ky = x + w - 116, y + 6
    d.ellipse([kx, ky, kx + 58, ky + 58], fill=(255, 252, 244), outline=INK, width=2)
    d.line([(kx + 29, ky + 29), (kx + 29, ky + 11)], fill=INK, width=3)
    d.line([(kx + 29, ky + 29), (kx + 45, ky + 29)], fill=INK, width=3)
    d.ellipse([kx + 26, ky + 26, kx + 32, ky + 32], fill=RED)


def draw_card(x, y, w, h, kicker, headline, body, source, scene_fn):
    d.rectangle([x, y, x + w, y + h], outline=RULE, width=1)
    px = x + 14
    cy = y + 10
    d.text((px, cy), kicker, font=f_kick, fill=RED)
    cy += 18
    cy = draw_para(d, px, cy, headline, f_card_head, w - 28, INK, 28)
    cy += 2
    scene_fn(px, cy, w - 28, 56)
    cy += 56 + 4
    lines = wrap(body, f_card_body, w - 28, d)
    print(f"card '{kicker[:20]}' body lines:", len(lines))
    assert len(lines) <= 5, f"card body overflow: {kicker}"
    cy = draw_para(d, px, cy, body, f_card_body, w - 28, INK, 19)
    cy += 2
    d.text((px, cy), source, font=f_card_src, fill=BLUE)
    cy += 16
    assert cy <= y + h - 4, f"card overruns bottom: {kicker} ends {cy}, bottom {y + h}"
    return cy


gambia_head = "Gambians await tonight's election result"
gambia_body = ("Voters await the result of Saturday's presidential vote, due "
               "Sunday night. Incumbent Adama Barrow, seeking a third term, led "
               "pre-vote surveys against challenger Ousainou Darboe; voters cast "
               "marbles into drums at 1,773 polling stations.")
draw_card(M, ROW2_Y, CARD_W, ROW2_H,
          "THE GAMBIA  ·  RESULTS TONIGHT", gambia_head, gambia_body,
          "Source: Reuters / AP  ·  6 December 2026", scene_gambia)

israel_head = "Eisenkot's mandate to form a government expires today"
israel_body = ("His bloc holds 48 of the Knesset's 120 seats, with ultra-Orthodox "
               "support still undecided. He has said he could seek a 14-day "
               "extension or form a minority emergency government, aiming to "
               "swear in a cabinet on Monday.")
draw_card(M + CARD_W + 20, ROW2_Y, CARD_W, ROW2_H,
          "ISRAEL  ·  DEADLINE DAY", israel_head, israel_body,
          "Source: AP / Reuters  ·  6 December 2026", scene_israel)

# ================================================================ ROW 3
# y 738 .. 1000  (262 tall)
ROW3_Y, ROW3_H = 738, 262

# ---- Chess card (left, 466 wide)
chx = M
d.rectangle([chx, ROW3_Y, chx + CARD_W, ROW3_Y + ROW3_H], outline=RULE, width=1)
px = chx + 14
cy = ROW3_Y + 10
d.text((px, cy), "CHESS  ·  WORLD CHAMPIONSHIP", font=f_kick, fill=RED)
cy += 18
cy = draw_para(d, px, cy, "Gukesh draws game eight of the World Championship",
               f_card_head, CARD_W - 28, INK, 28)
cy += 4
scx, scy, scw, sch = px, cy, CARD_W - 28, 68
d.rectangle([scx, scy, scx + scw, scy + sch], fill=(238, 230, 208))
sq = 15
bx0, by0 = scx + 10, scy + 4
for r in range(4):
    for c in range(8):
        col = (255, 252, 244) if (r + c) % 2 == 0 else (90, 84, 72)
        d.rectangle([bx0 + c * sq, by0 + r * sq,
                     bx0 + c * sq + sq, by0 + r * sq + sq], fill=col)
kx1, ky1 = bx0 + 2 * sq, by0 + 1 * sq
d.ellipse([kx1, ky1, kx1 + sq, ky1 + sq], fill=(255, 255, 255), outline=INK, width=1)
d.text((kx1 + 4, ky1 - 1), "K", font=font(SANS_B, 11), fill=INK)
kx2, ky2 = bx0 + 5 * sq, by0 + 2 * sq
d.ellipse([kx2, ky2, kx2 + sq, ky2 + sq], fill=INK)
d.text((kx2 + 4, ky2 - 1), "K", font=font(SANS_B, 11), fill=(255, 255, 255))
d.text((bx0 + 8 * sq + 16, scy + 8), "½ – ½", font=font(SERIF_B, 26), fill=INK)
d.text((bx0 + 8 * sq + 16, scy + 40), "a draw in game eight",
       font=font(SANS, 13), fill=MUTED)
cy = scy + sch + 6
chess_body = ("D. Gukesh draws the eighth game of the World Chess Championship "
              "against Uzbekistan's Javokhir Sindarov.")
n = len(wrap(chess_body, f_card_body, CARD_W - 28, d))
print("chess body lines:", n)
assert n <= 3, "chess body overflow"
cy = draw_para(d, px, cy, chess_body, f_card_body, CARD_W - 28, INK, 20)
cy += 6
d.text((px, cy), "Source: Daily Jagran  ·  6 December 2026",
       font=f_card_src, fill=BLUE)
cy += 16
assert cy <= ROW3_Y + ROW3_H - 4, f"chess card overruns: {cy}"

# ---- Yesterday strip (right, 466 wide)
ysx = M + CARD_W + 20
d.rectangle([ysx, ROW3_Y, ysx + CARD_W, ROW3_Y + ROW3_H], outline=RULE, width=1)
d.rectangle([ysx, ROW3_Y, ysx + CARD_W, ROW3_Y + 30], fill=INK)
d.text((ysx + 14, ROW3_Y + 6),
       "SATURDAY 5 DECEMBER — YESTERDAY IN BRIEF",
       font=font(SANS_B, 14), fill=(255, 252, 244))
yy = ROW3_Y + 38
f_yest = font(SERIF, 15)
f_yest_src = font(SANS_B, 12)
yesterday = [
    ("US fighter jet downed in the Strait of Hormuz; pilot rescued.",
     "BBC  ·  5 December 2026"),
    ("Militants seize foreign hostages at the Reko Diq mine in Pakistan; "
     "five killed.", "BBC  ·  5 December 2026"),
    ("Truck fire in a highway tunnel in Guangdong, China, kills 26.",
     "AP  ·  5 December 2026"),
    ("Nvidia delays its quarterly 10-Q and discloses material weaknesses "
     "in financial controls.", "Reuters  ·  5 December 2026"),
]
for text, src in yesterday:
    lines = wrap(text, f_yest, CARD_W - 28, d)
    print("yesterday item lines:", len(lines))
    assert len(lines) <= 2, "yesterday item overflow"
    yy = draw_para(d, ysx + 14, yy, text, f_yest, CARD_W - 28, INK, 18)
    d.text((ysx + 14, yy), src, font=f_yest_src, fill=BLUE)
    yy += 12 + 7
    if text is not yesterday[-1][0]:
        d.line([(ysx + 14, yy - 3), (ysx + CARD_W - 14, yy - 3)],
               fill=LIGHT_RULE, width=1)
assert yy <= ROW3_Y + ROW3_H - 4, f"yesterday strip overruns: {yy}"

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
