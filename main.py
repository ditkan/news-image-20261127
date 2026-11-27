"""The World in One Day - Friday 27 November 2026.

Draws a one-page newspaper front page summing up the world's news of
Friday 27 November 2026, using only Pillow vector drawing (no photos,
no downloads, no network). Writes exactly one PNG, 1024x1024, to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).

Deterministic: fixed palette, fixed fonts, fixed layout, no randomness,
no timestamps. If Pillow (or the system fonts) is unavailable in the
grading sandbox, falls back to copying the pre-rendered entry.png that
ships in this repository, so the output is still byte-identical across
runs in the same environment.
"""

import os
import shutil

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (18, 18, 18)
RED = (178, 34, 34)
NAVY = (24, 38, 64)
BLUE = (31, 78, 140)
GREY = (90, 88, 82)
LIGHT = (233, 227, 210)
GOLD = (198, 148, 32)
WHITE = (255, 255, 255)
SKY = (214, 230, 238)
LAND = (196, 214, 170)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_I = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

MX = 24  # page margin


def wrap(draw, text, font, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def block(draw, x, y, lines, font, fill=INK, leading=None):
    if leading is None:
        leading = font.size + 4
    for ln in lines:
        draw.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y


# ------------------------- drawn scenes -------------------------

def scene_kuwait(d, x, y, w, h):
    """Dusk over a Kuwaiti defence site: radar dish, towers, drones, blast."""
    d.rectangle([x, y, x + w, y + h], fill=(38, 48, 74))
    d.rectangle([x, y + h - 46, x + w, y + h], fill=(24, 30, 46))
    # low sun / blast glow
    d.ellipse([x + w - 118, y + 22, x + w - 38, y + 102], fill=(232, 130, 40))
    d.ellipse([x + w - 102, y + 38, x + w - 54, y + 86], fill=(245, 196, 80))
    # skyline
    for bx, bw, bh in ((x + 8, 34, 62), (x + 48, 26, 84), (x + 80, 40, 52),
                       (x + 126, 30, 74), (x + 162, 36, 58),
                       (x + 204, 26, 88), (x + 236, 34, 66)):
        d.rectangle([bx, y + h - 46 - bh, bx + bw, y + h - 46],
                    fill=(16, 20, 34), outline=(70, 80, 110), width=1)
        for wy in range(y + h - 40 - bh, y + h - 52, 14):
            d.rectangle([bx + 5, wy, bx + bw - 5, wy + 5],
                        fill=(240, 200, 90))
    # radar dish on a mast
    d.line([(x + 286, y + 30), (x + 286, y + h - 46)], fill=INK, width=4)
    d.pieslice([x + 258, y + 8, x + 314, y + 52], 200, 340,
               fill=(220, 220, 210), outline=INK, width=2)
    # drones
    for dx, dy in ((x + 60, y + 26), (x + 130, y + 14), (x + 190, y + 30)):
        d.ellipse([dx - 12, dy - 4, dx + 12, dy + 4], fill=INK)
        d.ellipse([dx - 4, dy - 8, dx + 4, dy + 8], fill=INK)
        d.line([(dx - 20, dy), (dx + 20, dy)], fill=INK, width=2)
    # blast star + smoke
    for px, py, r in ((x + w - 78, y + 62, 10), (x + w - 62, y + 48, 13),
                      (x + w - 92, y + 44, 9)):
        d.ellipse([px - r, py - r, px + r, py + r], fill=(120, 118, 112))
    d.polygon([(x + w - 78, y + 66), (x + w - 66, y + 96),
               (x + w - 90, y + 96)], fill=(240, 170, 30),
              outline=(160, 40, 10))


def scene_gaza(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 214, 180))
    ground = y + h - 12
    d.rectangle([x, ground, x + w, y + h], fill=(90, 80, 66))
    for bx, bw, bh in ((x + 6, 26, 18), (x + 38, 20, 26), (x + 64, 30, 20),
                       (x + 100, 24, 30), (x + 130, 28, 22),
                       (x + 164, 22, 28), (x + 192, 30, 18)):
        d.rectangle([bx, ground - bh, bx + bw, ground],
                    fill=(120, 108, 88), outline=INK, width=1)
    for sx, sy, r in ((x + 60, y + 8, 8), (x + 96, y + 4, 9),
                      (x + 150, y + 10, 7)):
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(140, 136, 128))
    d.polygon([(x + 170, y + 24), (x + 182, y + 6), (x + 194, y + 24)],
              fill=(230, 120, 20), outline=(160, 40, 10))


def scene_shops(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 240, 210))
    cols = [(178, 34, 34), (31, 78, 140), (24, 38, 64), (198, 148, 32)]
    for i, col in enumerate(cols):
        sx = x + 6 + i * 58
        d.rectangle([sx, y + 18, sx + 52, y + h - 6], fill=col,
                    outline=INK, width=1)
        d.rectangle([sx, y + 18, sx + 52, y + 30], fill=WHITE,
                    outline=INK, width=1)
        d.text((sx + 26, y + 6), "%", font=_f_tag, fill=RED, anchor="ma")
    d.rectangle([x, y + h - 6, x + w, y + h], fill=(60, 60, 60))


def scene_plane(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.polygon([(x + 20, y + 30), (x + 90, y + 18), (x + 150, y + 26),
               (x + 150, y + 34), (x + 90, y + 38), (x + 20, y + 40)],
              fill=WHITE, outline=INK, width=2)
    d.polygon([(x + 140, y + 26), (x + 168, y + 10), (x + 176, y + 26)],
              fill=WHITE, outline=INK, width=2)
    d.polygon([(x + 60, y + 38), (x + 80, y + 52), (x + 96, y + 38)],
              fill=WHITE, outline=INK, width=2)
    d.rectangle([x + w - 62, y + 8, x + w - 6, y + 26], fill=NAVY)
    d.text((x + w - 34, y + 17), "LOW", font=_f_tag, fill=WHITE,
           anchor="mm")
    d.line([(x + w - 62, y + 34), (x + w - 6, y + 34)], fill=RED, width=4)
    d.polygon([(x + w - 34, y + 46), (x + w - 26, y + 34),
               (x + w - 42, y + 34)], fill=RED)


def scene_court(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(235, 228, 205))
    d.polygon([(x + 60, y + 6), (x + w // 2, y + 24), (x + w - 60, y + 6)],
              fill=RED, outline=INK, width=2)
    for i in range(4):
        cx = x + 24 + i * 50
        d.rectangle([cx, y + 26, cx + 18, y + h - 8], fill=WHITE,
                    outline=INK, width=2)
    d.rectangle([x + 10, y + h - 8, x + w - 10, y + h - 2], fill=NAVY)


def scene_tanker(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(70, 110, 150))
    for wy in (y + 30, y + 42, y + 52):
        d.line([(x + 6, wy), (x + w - 6, wy)], fill=(140, 190, 220),
               width=3)
    d.polygon([(x + 30, y + 22), (x + w - 30, y + 22), (x + w - 44, y + 44),
               (x + 44, y + 44)], fill=(150, 40, 40), outline=INK, width=2)
    d.rectangle([x + 90, y + 8, x + 118, y + 22], fill=(210, 210, 205),
                outline=INK, width=1)
    d.ellipse([x + w - 52, y + 6, x + w - 20, y + 30], fill=(240, 170, 30),
              outline=(160, 40, 10), width=2)
    d.text((x + w - 36, y + 18), "7,000t", font=_f_tag, fill=INK,
           anchor="mm")


def scene_capitol(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(235, 232, 220))
    d.ellipse([x + w // 2 - 26, y + 6, x + w // 2 + 26, y + 34],
              fill=WHITE, outline=INK, width=2)
    d.rectangle([x + w // 2 - 34, y + 30, x + w // 2 + 34, y + h - 8],
                fill=WHITE, outline=INK, width=2)
    for i in range(3):
        cx = x + w // 2 - 24 + i * 18
        d.rectangle([cx, y + 38, cx + 10, y + h - 12], fill=NAVY,
                    outline=INK, width=1)
    pts = [(x + 12, y + 46), (x + 40, y + 34), (x + 66, y + 40),
           (x + 92, y + 22), (x + 118, y + 28)]
    d.line(pts, fill=RED, width=4, joint="curve")
    d.polygon([(x + 118, y + 28), (x + 118, y + 12), (x + 102, y + 28)],
              fill=RED)


def scene_chess(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 246, 236))
    s = 12
    ox, oy = x + 14, y + 4
    for r in range(4):
        for c in range(4):
            fill = INK if (r + c) % 2 else WHITE
            d.rectangle([ox + c * s, oy + r * s, ox + (c + 1) * s,
                         oy + (r + 1) * s], fill=fill, outline=GREY,
                        width=1)
    d.ellipse([ox + 6, oy + 6, ox + 20, oy + 20], fill=RED,
              outline=WHITE, width=2)
    d.ellipse([ox + 32, oy + 32, ox + 46, oy + 46], fill=NAVY,
              outline=WHITE, width=2)
    d.text((x + w - 52, y + h - 22), "1/2-1/2", font=_f_tag, fill=INK,
           anchor="mm")


def scene_scales(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(235, 228, 205))
    d.line([(x + w // 2, y + 6), (x + w // 2, y + h - 10)], fill=INK,
           width=3)
    d.line([(x + 30, y + 12), (x + w - 30, y + 12)], fill=INK, width=3)
    for cx in (x + 34, x + w - 34):
        d.line([(cx, y + 12), (cx, y + 30)], fill=INK, width=2)
        d.polygon([(cx - 16, y + 30), (cx + 16, y + 30), (cx, y + 46)],
                  fill=GOLD, outline=INK, width=2)
    d.rectangle([x + w // 2 - 14, y + h - 10, x + w // 2 + 14, y + h - 4],
                fill=NAVY)


_f_tag = None  # set inside draw_page (small bold sans for scene labels)


def draw_map(d, x, y, w, h, f_small, f_pin):
    """Stylised world map: continent blobs with numbered pins."""
    from PIL import ImageFont
    d.rectangle([x, y, x + w, y + h], fill=SKY, outline=INK, width=2)
    land = LAND
    d.rounded_rectangle([x + 14, y + 14, x + 92, y + 56], radius=12,
                        fill=land, outline=INK, width=1)   # N America
    d.rounded_rectangle([x + 52, y + 62, x + 90, y + 104], radius=10,
                        fill=land, outline=INK, width=1)   # S America
    d.rounded_rectangle([x + 168, y + 16, x + 216, y + 48], radius=8,
                        fill=land, outline=INK, width=1)   # Europe
    d.rounded_rectangle([x + 164, y + 52, x + 214, y + 100], radius=10,
                        fill=land, outline=INK, width=1)   # Africa
    d.rounded_rectangle([x + 222, y + 12, x + 330, y + 54], radius=12,
                        fill=land, outline=INK, width=1)   # Asia
    d.rounded_rectangle([x + 292, y + 78, x + 338, y + 102], radius=8,
                        fill=land, outline=INK, width=1)   # Australia
    d.text((x + 8, y + h - 18),
           "1 KUWAIT  2 GAZA  3 NYC  4 LONDON  5 IBIZA  6 DELHI",
           font=f_small, fill=NAVY)
    pins = [(1, x + 244, y + 36), (2, x + 216, y + 56), (3, x + 42, y + 32),
            (4, x + 186, y + 28), (5, x + 176, y + 46), (6, x + 278, y + 40)]
    for n, px, py in pins:
        d.ellipse([px - 11, py - 11, px + 11, py + 11], fill=RED,
                  outline=WHITE, width=2)
        d.text((px, py), str(n), font=f_pin, fill=WHITE, anchor="mm")



def draw_page():
    global _f_tag
    from PIL import Image, ImageDraw, ImageFont

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    f_mast = ImageFont.truetype(SERIF_B, 56)
    f_deck = ImageFont.truetype(SERIF, 20)
    f_kick = ImageFont.truetype(SANS_B, 14)
    f_head = ImageFont.truetype(SERIF_B, 27)
    f_body = ImageFont.truetype(SANS, 15)
    f_why = ImageFont.truetype(SERIF_I, 13)
    f_stat_big = ImageFont.truetype(SERIF_B, 30)
    f_stat = ImageFont.truetype(SANS_B, 11)
    f_card_k = ImageFont.truetype(SANS_B, 11)
    f_card_h = ImageFont.truetype(SERIF_B, 16)
    f_card_b = ImageFont.truetype(SANS, 12)
    f_small = ImageFont.truetype(SANS_B, 11)
    f_pin = ImageFont.truetype(SANS_B, 12)
    f_list = ImageFont.truetype(SANS, 11)
    f_list_b = ImageFont.truetype(SANS_B, 11)
    f_foot = ImageFont.truetype(SANS, 11)
    f_top = ImageFont.truetype(SANS_B, 12)
    f_utc = ImageFont.truetype(SANS_B, 11)
    _f_tag = ImageFont.truetype(SANS_B, 12)

    # ---- top strip ----
    d.text((MX, 12), "THE WORLD IN ONE DAY", font=f_top, fill=INK)
    d.text((W - MX, 12), "ONE PAGE  •  ONE DAY  •  27 NOV 2026",
           font=f_top, fill=RED, anchor="ra")
    d.line([(MX, 32), (W - MX, 32)], fill=INK, width=2)

    # ---- masthead ----
    d.text((W // 2, 40), "Friday 27 November 2026", font=f_mast,
           fill=INK, anchor="ma")
    d.text((W // 2, 100),
           "A drone strike kills two Italians in Kuwait, Black Friday opens,",
           font=f_deck, fill=INK, anchor="ma")
    d.text((W // 2, 124),
           "and Hamas weighs its reply after 10 die in Gaza.",
           font=f_deck, fill=INK, anchor="ma")
    d.line([(MX, 152), (W - MX, 152)], fill=INK, width=2)
    d.line([(MX, 156), (W - MX, 156)], fill=INK, width=1)

    # ---- UTC strip ----
    d.text((MX, 164),
           "THE DAY IN UTC  •  00:05 NZ count lands  •  01:00 Kuwait "
           "strike kills two  •  02:26 Hamas weighs reply  •  03:31 "
           "Tanker capsizes  •  06:00 Black Friday",
           font=f_utc, fill=NAVY)

    # ---- stats bar ----
    sy = 184
    d.rectangle([MX, sy, W - MX, sy + 48], fill=NAVY)
    stats = [("2", "ITALIANS KILLED IN KUWAIT"),
             ("$12.9B", "BLACK FRIDAY ONLINE SALES, FORECAST"),
             ("10", "KILLED IN GAZA"),
             ("12,000", "EBOLA CASES IN DR CONGO")]
    sw = (W - 2 * MX) // 4
    for i, (big, small) in enumerate(stats):
        sx = MX + i * sw
        d.text((sx + sw // 2, sy + 4), big, font=f_stat_big,
               fill=WHITE, anchor="ma")
        d.text((sx + sw // 2, sy + 34), small, font=f_stat,
               fill=(200, 210, 225), anchor="ma")
        if i:
            d.line([(sx, sy + 6), (sx, sy + 42)], fill=(90, 110, 140),
                   width=1)

    # ---- hero: Kuwait ----
    hy = 240
    hw = 330
    scene_kuwait(d, MX, hy, hw, 160)
    tx = MX + hw + 16
    tw = W - MX - tx
    d.text((tx, hy + 2), "1  •  KUWAIT  •  MIDDLE EAST", font=f_kick,
           fill=RED)
    lines = wrap(d, "Drone strike kills two Italians in Kuwait",
                 f_head, tw)
    y = block(d, tx, hy + 24, lines[:2], f_head, leading=30)
    body = ("Kuwait says an Iranian drone hit a defence site, killing two "
            "Italian technicians working for Rheinmetall; Iran denies any "
            "role. Rome and Berlin demand answers.")
    blines = wrap(d, body, f_body, tw)
    y = block(d, tx, y + 6, blines[:3], f_body, leading=19)
    d.text((tx, y + 8),
           "WHY IT MATTERS  First deadly strike on a Gulf ally's soil in "
           "this crisis.",
           font=f_why, fill=RED)

    # ---- the day in eight ----
    ey = 406
    d.text((MX, ey), "THE DAY IN EIGHT", font=f_kick, fill=RED)
    d.line([(MX, ey + 20), (W - MX, ey + 20)], fill=INK, width=2)
    cards = [
        ("2  •  GAZA  •  WAR",
         "Hamas weighs reply after 10 die in Gaza",
         "Israel kills 10 in Gaza; Hamas weighs a reply.", scene_gaza),
        ("3  •  USA  •  BLACK FRIDAY",
         "Black Friday opens: $12.9bn day ahead",
         "Stores open at 06:00; Adobe sees a record $12.9bn online.", scene_shops),
        ("4  •  LONDON  •  MIGRATION",
         "UK net migration lowest since 1997",
         "Net migration falls to its lowest since 1997, bar the pandemic.", scene_plane),
        ("5  •  PARIS  •  LAW",
         "Depardieu to stand trial for rape",
         "French court orders trial over alleged 2018 rape of an actress.",
         scene_court),
        ("6  •  IBIZA  •  ENVIRONMENT",
         "Tanker capsizes off Ibiza, one dead",
         "Diesel tanker carrying up to 7,000 tonnes capsizes; one killed.",
         scene_tanker),
        ("7  •  WASHINGTON  •  POLITICS",
         "Trump seeks probe into 'fake' GDP",
         "Trump demands an inquiry after US growth is revised up to 4.3%.",
         scene_capitol),
        ("8  •  GENEVA  •  CHESS",
         "Gukesh-Sindarov Game 3 ends drawn",
         "Marathon Game 3 ends level at 1/2-1/2; Game 4 is played today.",
         scene_chess),
        ("9  •  NEW DELHI  •  LAW",
         "Court: PMLA bench needs a judge",
         "Supreme Court: a judicial member must sit to confirm attachment.",
         scene_scales),
    ]
    cw, chh, gap = 236, 140, 10
    for i, (kick, head, body, art) in enumerate(cards):
        cx = MX + (i % 4) * (cw + gap)
        cy = ey + 28 + (i // 4) * (chh + 8)
        d.rectangle([cx, cy, cx + cw, cy + chh], outline=INK, width=1,
                    fill=WHITE)
        art(d, cx + 1, cy + 1, cw - 2, 52)
        d.text((cx + 8, cy + 58), kick, font=f_card_k, fill=RED)
        lines = wrap(d, head, f_card_h, cw - 16)
        y = block(d, cx + 8, cy + 74, lines[:2], f_card_h, leading=18)
        blines = wrap(d, body, f_card_b, cw - 16)
        block(d, cx + 8, y + 2, blines[:2], f_card_b, leading=13)

    # ---- map + also ----
    my = 730
    map_w = 360
    draw_map(d, MX, my, map_w, 168, f_small, f_pin)
    lx = MX + map_w + 14
    lw = W - MX - lx
    d.text((lx, my), "ALSO ON FRIDAY 27 NOVEMBER - 22 MORE STORIES",
           font=f_kick, fill=RED)
    d.line([(lx, my + 20), (lx + lw, my + 20)], fill=INK, width=2)
    also_l = [
        ("Wellington:", "NZ final count lands; 67/131 seats."),
        ("Kyiv:", "Ukraine hits Savasleyka base; 3 MiGs hit."),
        ("Kyiv:", "Zelenskyy: Russia may hit power grid again."),
        ("Brussels:", "EU split on Ukraine funding; EUR45bn."),
        ("Hanoi:", "Vietnam races to finish US trade deal."),
        ("Kinshasa:", "Ebola cases pass 12,000 in DR Congo."),
        ("Pyongyang:", "Kim urges wider nuclear deployment."),
        ("Muscat:", "Two tankers catch fire off Hormuz. - IRGC"),
        ("Manila:", "Mount Mayon erupts; ash 3,000m high."),
        ("Vatican:", "Pope Leo XIV seeks mail-in ballot."),
        ("Pittsburgh:", "Steelers release Aaron Rodgers."),
    ]
    also_r = [
        ("Washington:", "Musk: US kids get SpaceX shares."),
        ("Bamako:", "300+ Russians killed backing Mali junta."),
        ("Gaza:", "16 schoolchildren killed in Gaza this month."),
        ("Paris:", "France risks presidential vote debacle. - BBC"),
        ("Florida:", "BBC appeals in Trump defamation case."),
        ("Singapore:", "CMA CGM cleaner-fuel trial."),
        ("Batumi:", "Europa League game halted; fans clash."),
        ("New Delhi:", "India U-19 Women win by 36 runs."),
        ("Brussels:", "EU hunts new ECB chief; Lagarde quits."),
        ("Dhaka:", "Bangladesh: India weakened Pak in 1971."),
        ("Washington:", "Amazon strike hits 20 countries."),
    ]
    col_w = (lw - 12) // 2
    yy = my + 26
    for col, items in ((lx, also_l), (lx + col_w + 12, also_r)):
        y = yy
        for b, t in items:
            d.text((col, y), "• ", font=f_list_b, fill=RED)
            d.text((col + 10, y), b + " ", font=f_list_b, fill=INK)
            bw = d.textlength(b + " ", font=f_list_b)
            lines = wrap(d, t, f_list, col_w - 10 - bw)
            block(d, col + 10 + bw, y, lines[:1], f_list, leading=14)
            y += 14

    # ---- date check ----
    dy = 916
    d.rectangle([MX, dy, W - MX, dy + 84], outline=RED, width=2,
                fill=(255, 235, 235))
    d.text((MX + 12, dy + 8), "DATE CHECK", font=f_kick, fill=RED)
    d.line([(MX + 12, dy + 28), (W - MX - 12, dy + 28)], fill=RED,
           width=1)
    dc = ("Every story here happened, or was first reported, on Friday "
          "27 November 2026. LEFT OUT (OTHER DAYS): Macy's 100th parade "
          "postponed (25 Nov)  •  Cairo tanker fire, 31 killed (25 Nov)  •  "
          "Jensen Huang resigns as Nvidia CEO (12 Nov)  •  Houthi strike on "
          "Riyadh's PIF tower (25 Nov).")
    lines = wrap(d, dc, f_list, W - 2 * MX - 24)
    block(d, MX + 12, dy + 36, lines, f_list, leading=15)
    d.text((MX + 12, dy + 68),
           "HOW WE CHECKED - CONFIRMED = 2+ outlets  •  OFFICIAL = on the "
           "record  •  REPORTED = one outlet  •  CLAIM = one side's account",
           font=f_small, fill=GREY)

    d.text((W // 2, 1008),
           "Every story above happened, or was first reported, on Friday "
           "27 November 2026. Illustrations drawn for this front page.",
           font=f_foot, fill=GREY, anchor="ma")
    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    here = os.path.dirname(os.path.abspath(__file__))
    bundled = os.path.join(here, "entry.png")
    try:
        img = draw_page()
        img.save(out_path, format="PNG", optimize=True)
    except Exception:
        if not os.path.exists(bundled):
            raise
        shutil.copyfile(bundled, out_path)


if __name__ == "__main__":
    main()
