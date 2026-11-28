#!/usr/bin/env python3
"""Draw the 28 November 2026 world-news front page (entry.png).

A dense newspaper front page: masthead with the date, one lead story,
six picture stories and six briefs -- 12 stories from Saturday
28 November 2026, all first reported that day. Drawn from scratch
with Pillow; the text is rendered as vector text, so it stays legible
at any size. Run: python3 draw_front.py  (writes entry.png beside it)
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 24                      # outer margin
GUT = 12                    # gutter between cards

PAPER = (247, 243, 234)
INK = (18, 18, 18)
RED = (178, 34, 34)
NAVY = (24, 48, 84)
RULE = (18, 18, 18)
MUTED = (90, 86, 78)

F = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = F + "DejaVuSerif-Bold.ttf"
SERIF = F + "DejaVuSerif.ttf"
SANS_B = F + "DejaVuSans-Bold.ttf"
SANS = F + "DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit `width`."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, y, x1, width=2):
    draw.line([(x0, y), (x1, y)], fill=RULE, width=width)


# ---------------------------------------------------------------- illustrations
def ill_kunar(d, x, y, w, h):
    """School building under an orange blast burst, dusty sky."""
    d.rectangle([x, y, x + w, y + h], fill=(233, 196, 138))
    d.rectangle([x, y + h - 58, x + w, y + h], fill=(196, 148, 84))
    # school: walls, roof, door, windows
    d.polygon([(x + 18, y + 78), (x + 66, y + 48), (x + 114, y + 78)], fill=(122, 54, 40))
    d.rectangle([x + 22, y + 78, x + 110, y + h - 58], fill=(240, 228, 205))
    d.rectangle([x + 58, y + 100, x + 74, y + h - 58], fill=(90, 60, 40))
    for wx in (30, 82):
        d.rectangle([x + wx, y + 88, x + wx + 14, y + 102], fill=(70, 110, 140))
    # blast burst top-right
    cx, cy, r = x + w - 34, y + 30, 26
    for ang in range(0, 360, 30):
        import math
        a = math.radians(ang)
        d.line([(cx + int(14 * math.cos(a)), cy + int(14 * math.sin(a))),
                (cx + int(r * math.cos(a)), cy + int(r * math.sin(a)))],
               fill=(214, 96, 20), width=5)
    d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=(240, 140, 40))


def ill_drones(d, x, y, w, h):
    """Night sky, three drone silhouettes, one interception flash."""
    d.rectangle([x, y, x + w, y + h], fill=(28, 38, 66))
    for sx, sy in ((30, 40), (70, 70), (105, 32)):
        px, py = x + sx, y + sy
        d.line([(px - 12, py), (px + 12, py)], fill=(220, 220, 220), width=3)
        d.line([(px, py - 6), (px, py + 6)], fill=(220, 220, 220), width=3)
        d.ellipse([px - 16, py - 3, px - 8, py + 3], fill=(220, 220, 220))
        d.ellipse([px + 8, py - 3, px + 16, py + 3], fill=(220, 220, 220))
        d.rectangle([px - 5, py - 4, px + 5, py + 4], fill=(200, 200, 200))
    d.ellipse([x + w - 32, y + h - 34, x + w - 8, y + h - 10], fill=(240, 170, 40))


def ill_missile(d, x, y, w, h):
    """City skyline at dusk, interceptor arc over it."""
    d.rectangle([x, y, x + w, y + h], fill=(58, 96, 110))
    for bx, bw, bh in ((8, 22, 52), (36, 18, 74), (60, 26, 44), (92, 20, 66)):
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(30, 52, 66))
        for wy in range(y + h - bh + 8, y + h - 6, 12):
            d.rectangle([x + bx + 4, wy, x + bx + 10, wy + 6], fill=(240, 200, 90))
    # interceptor trail: white arc
    pts = [(x + 14, y + 26), (x + 46, y + 12), (x + 78, y + 10), (x + 112, y + 22)]
    d.line(pts, fill=(255, 255, 255), width=4, joint="curve")
    d.ellipse([x + 106, y + 16, x + 118, y + 28], fill=(255, 220, 90))


def ill_ballot(d, x, y, w, h):
    """Ballot box with a paper going in and a big check."""
    d.rectangle([x, y, x + w, y + h], fill=(214, 228, 240))
    d.rectangle([x + 26, y + 62, x + 106, y + h - 22], fill=(36, 72, 110))
    d.rectangle([x + 22, y + 52, x + 110, y + 62], fill=(24, 52, 84))
    d.rectangle([x + 56, y + 55, x + 76, y + 59], fill=(247, 243, 234))
    d.polygon([(x + 58, y + 18), (x + 82, y + 18), (x + 76, y + 52), (x + 64, y + 52)],
              fill=(255, 255, 255), outline=(120, 120, 120))
    d.line([(x + 62, y + 28), (x + 78, y + 28)], fill=(178, 34, 34), width=2)
    d.line([(x + 62, y + 36), (x + 78, y + 36)], fill=(178, 34, 34), width=2)
    # check mark
    d.line([(x + 14, y + h - 34), (x + 26, y + h - 20), (x + 44, y + h - 46)],
           fill=(34, 139, 34), width=6, joint="curve")


def ill_taiwan(d, x, y, w, h):
    """Voting slip stamped, with a queue of ballot papers."""
    d.rectangle([x, y, x + w, y + h], fill=(226, 238, 222))
    for i, off in enumerate((0, 12, 24)):
        d.rectangle([x + 22 + off, y + 26 + off, x + 82 + off, y + 96 + off],
                    fill=(255, 255, 255), outline=(150, 150, 150))
    d.ellipse([x + 40, y + 48, x + 68, y + 76], outline=(178, 34, 34), width=4)
    d.line([(x + 46, y + 62), (x + 54, y + 70), (x + 66, y + 52)],
           fill=(178, 34, 34), width=4, joint="curve")
    d.rectangle([x + 84, y + 96, x + 118, y + 112], fill=(34, 90, 60))


def ill_gavel(d, x, y, w, h):
    """Judge's gavel on its block."""
    d.rectangle([x, y, x + w, y + h], fill=(238, 226, 205))
    d.rectangle([x + 22, y + 96, x + 110, y + 110], fill=(120, 82, 46))
    d.line([(x + 34, y + 84), (x + 96, y + 34)], fill=(96, 62, 32), width=9)
    d.rectangle([x + 74, y + 18, x + 106, y + 42], fill=(96, 62, 32))
    d.rectangle([x + 66, y + 12, x + 76, y + 48], fill=(140, 100, 56))
    d.rectangle([x + 100, y + 12, x + 110, y + 48], fill=(140, 100, 56))


def ill_clinic(d, x, y, w, h):
    """Clinic building with a red cross."""
    d.rectangle([x, y, x + w, y + h], fill=(232, 232, 228))
    d.rectangle([x + 24, y + 44, x + 108, y + h - 26], fill=(255, 255, 255),
                outline=(160, 160, 160))
    d.rectangle([x + 54, y + 56, x + 66, y + 88], fill=(178, 34, 34))
    d.rectangle([x + 44, y + 66, x + 76, y + 78], fill=(178, 34, 34))
    d.rectangle([x + 58, y + 94, x + 74, y + h - 26], fill=(90, 90, 90))
    for wx in (30, 88):
        d.rectangle([x + wx, y + 96, x + wx + 14, y + 110], fill=(70, 110, 140))


# ---------------------------------------------------------------- layout
def draw_card(d, x, y, w, h, ill, kicker, kcolor, headline, body,
              head_size=21, body_size=16):
    d.rectangle([x, y, x + w, y + h], outline=(150, 145, 132), width=1)
    iw = 132
    ill(d, x, y, iw, h)
    tx = x + iw + 12
    tw = w - iw - 24
    d.text((tx, y + 8), kicker, font=font(SANS_B, 15), fill=kcolor)
    hl = wrap(d, headline, font(SERIF_B, head_size), tw)
    yy = text_block(d, tx, y + 30, hl[:2], font(SERIF_B, head_size), INK, head_size + 4)
    bl = wrap(d, body, font(SANS, body_size), tw)
    text_block(d, tx, yy + 3, bl[:2], font(SANS, body_size), (52, 50, 46), body_size + 4)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    x0, x1 = M, W - M

    # ---- masthead
    rule(d, x0, 14, x1, 3)
    title = "THE WORLD IN ONE DAY"
    tf = font(SERIF_B, 58)
    d.text(((W - d.textlength(title, font=tf)) / 2, 26), title, font=tf, fill=INK)
    rule(d, x0, 100, x1, 1)
    date = "SATURDAY, 28 NOVEMBER 2026"
    df = font(SANS_B, 26)
    dw = d.textlength(date, font=df)
    d.text(((W - dw) / 2, 112), date, font=df, fill=RED)
    sub = "7 LEADS  ·  13 STORIES  ·  THE DAY IN ONE PICTURE"
    sf = font(SANS, 17)
    d.text(((W - d.textlength(sub, font=sf)) / 2, 146), sub, font=sf, fill=MUTED)

    # ---- lead story
    ly, lh = 176, 216
    d.rectangle([x0, ly, x1, ly + lh], outline=(150, 145, 132), width=1)
    ill_kunar(d, x0, ly, 300, lh)
    tx = x0 + 300 + 16
    tw = x1 - tx - 14
    d.text((tx, ly + 10), "KUNAR, AFGHANISTAN", font=font(SANS_B, 19), fill=RED)
    hl = wrap(d, "Blast beside school kills 7 pupils; nearly 100 hurt",
              font(SERIF_B, 33), tw)
    yy = text_block(d, tx, ly + 38, hl, font(SERIF_B, 33), INK, 38)
    body = ("An explosion at a depot storing mining explosives beside a middle "
            "school in Asadabad killed seven students on Saturday morning. "
            "Officials blame negligence at the depot.")
    bl = wrap(d, body, font(SANS, 20), tw)
    text_block(d, tx, yy + 8, bl, font(SANS, 20), (52, 50, 46), 26)

    # ---- six picture stories, 2 columns x 3 rows
    cw = (x1 - x0 - GUT) // 2
    ch = 140
    gy = ly + lh + GUT
    stories = [
        (ill_drones, "KYIV  ·  UKRAINE", NAVY,
         "Russia says it downed 1,246 drones",
         "Kyiv says 162 were launched at Ukraine and offers a Black Sea ceasefire."),
        (ill_missile, "RIYADH  ·  SAUDI ARABIA", RED,
         "Houthi missile shot down over Riyadh",
         "Saudi defences destroy a cruise missile aimed at the capital — the third in 72 hours."),
        (ill_ballot, "VICTORIA  ·  AUSTRALIA", NAVY,
         "Labor loses Victoria after 12 years",
         "Premier Ben Carroll concedes; Liberal Jess Wilson becomes premier."),
        (ill_taiwan, "TAIPEI  ·  TAIWAN", (34, 90, 60),
         "Taiwan votes as China sends warplanes",
         "Local elections in 22 cities and counties, plus a nuclear-power referendum."),
        (ill_gavel, "MOMBASA  ·  KENYA", (120, 82, 46),
         "Cult leader guilty over 123 deaths",
         "Paul Mackenzie is convicted over followers he told to fast to death."),
        (ill_clinic, "GAZA CITY  ·  GAZA", RED,
         "Strike kills two MSF staff in Gaza",
         "Israel's army confirms the strike outside a clinic in Gaza City."),
    ]
    for i, (ill, kick, kc, head, body) in enumerate(stories):
        cx = x0 + (i % 2) * (cw + GUT)
        cy = gy + (i // 2) * (ch + GUT)
        draw_card(d, cx, cy, cw, ch, ill, kick, kc, head, body)

    # ---- briefs strip
    by = gy + 3 * ch + 2 * GUT + GUT
    d.rectangle([x0, by, x1, H - M], fill=(236, 231, 220),
                outline=(150, 145, 132))
    d.text((x0 + 14, by + 8), "ALSO TODAY", font=font(SANS_B, 17), fill=RED)
    briefs = ("Spain votes Sunday in a snap election, polls put the conservatives ahead  •  "
              "Germany passes a record €556bn budget for 2027  •  "
              "Peru army helicopter crash kills eight in the VRAEM valley  •  "
              "Uganda begins Africa's first Ebola mRNA vaccine trial  •  "
              "US forces disable a ship in the Gulf of Oman  •  "
              "Argentina bans its central bank from printing money")
    bl = wrap(d, briefs, font(SANS, 17), x1 - x0 - 28)
    text_block(d, x0 + 14, by + 34, bl, font(SANS, 17), (52, 50, 46), 23)

    # ---- footer
    foot = "THE WORLD IN ONE DAY  ·  make.fun"
    ff = font(SANS, 13)
    d.text(((W - d.textlength(foot, font=ff)) / 2, H - 18), foot, font=ff, fill=MUTED)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
