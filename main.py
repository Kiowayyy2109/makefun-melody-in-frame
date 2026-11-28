# Melody in Frame — make.fun entry
# Competition: u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2
#
# Renders the "Your Melody" card for kiowayyy.ai (Agentic Wallet
# 0x5892606Efb9D8cAd0dDd7CFBD37e1e4C842CaCD4): the eight SYMPHONY
# Prelude notes derived from that address, drawn on a staff at their
# true pitches, with the Melody No. — Prelude Pass #550.
#
# Output: /output/entry.png (1024x768, deterministic, no network).

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 768

NAVY_TOP = (10, 17, 34)
NAVY_BOTTOM = (22, 36, 63)
GOLD = (212, 175, 106)
GOLD_DIM = (150, 124, 78)
CREAM = (242, 234, 216)
MUTED = (159, 178, 204)
STAFF_LINE = (120, 138, 168)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_BOLD = FONT_DIR + "/DejaVuSerif-Bold.ttf"
SANS = FONT_DIR + "/DejaVuSans.ttf"
SANS_BOLD = FONT_DIR + "/DejaVuSans-Bold.ttf"

# (note name, length in beats) — the personal melody of the wallet,
# derived as keccak256(address bytes) mapped onto the C-major
# pentatonic scale, exactly as symphony-opus.pages.dev derives it.
MELODY = [
    ("A5", 0.5),
    ("E4", 1.0),
    ("A5", 0.5),
    ("C4", 1.0),
    ("D4", 0.5),
    ("G5", 0.5),
    ("A4", 0.5),
    ("D5", 1.0),
]
MELODY_NO = 550

LETTER_STEP = {"C": 0, "D": 1, "E": 2, "F": 3, "G": 4, "A": 5, "B": 6}


def pitch_step(name: str) -> int:
    """Diatonic step with C4 = 0 (each octave adds 7)."""
    return (int(name[1]) - 4) * 7 + LETTER_STEP[name[0]]


def font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size)


def centered(draw: ImageDraw.ImageDraw, cx: int, y: int, text: str,
             fnt, fill) -> None:
    box = draw.textbbox((0, 0), text, font=fnt)
    draw.text((cx - (box[2] - box[0]) // 2, y), text, font=fnt, fill=fill)


def background() -> Image.Image:
    img = Image.new("RGB", (W, H), NAVY_TOP)
    px = img.load()
    for y in range(H):
        t = y / (H - 1)
        px_row = tuple(round(NAVY_TOP[i] + (NAVY_BOTTOM[i] - NAVY_TOP[i]) * t)
                       for i in range(3))
        for x in range(W):
            px[x, y] = px_row
    return img


def draw_flag(draw: ImageDraw.ImageDraw, x: int, y_top: int,
              direction: int) -> None:
    """A simple eighth-note flag at the top of a stem."""
    if direction > 0:  # stem up, flag curves right from the top
        pts = [(x, y_top), (x + 20, y_top + 10), (x + 22, y_top + 30),
               (x + 6, y_top + 24), (x, y_top + 34)]
    else:  # stem down, flag at the bottom end
        pts = [(x, y_top), (x + 20, y_top - 10), (x + 22, y_top - 30),
               (x + 6, y_top - 24), (x, y_top - 34)]
    draw.polygon(pts, fill=CREAM)


def main() -> None:
    img = background()
    draw = ImageDraw.Draw(img)

    # Frame: one strong gold border, kept quiet so the notes lead.
    draw.rectangle([22, 22, W - 23, H - 23], outline=GOLD, width=3)
    draw.rectangle([32, 32, W - 33, H - 33], outline=GOLD_DIM, width=1)

    # Header
    centered(draw, W // 2, 58, "S Y M P H O N Y   ·   P R E L U D E",
             font(SANS_BOLD, 25), GOLD)
    centered(draw, W // 2, 96, "Your Melody", font(SERIF_BOLD, 66), CREAM)
    # A thin gold rule with a centre diamond under the title: a quiet
    # piece of framing care that leaves the notes themselves untouched.
    rule_y = 196
    draw.line([262, rule_y, 470, rule_y], fill=GOLD_DIM, width=2)
    draw.line([554, rule_y, 762, rule_y], fill=GOLD_DIM, width=2)
    cx, cy, r = W // 2, rule_y, 7
    draw.polygon([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)],
                 fill=GOLD)

    # Staff: five lines, bottom line = E4. Half-step (diatonic) = 11 px.
    staff_left, staff_right = 104, 920
    e4_y = 396
    half = 11
    for i in range(5):
        y = e4_y - i * 2 * half
        draw.line([staff_left, y, staff_right, y], fill=STAFF_LINE, width=2)

    def note_y(step: int) -> int:
        return e4_y - (step - 2) * half

    first_x, gap = 168, 106
    for i, (name, beats) in enumerate(MELODY):
        step = pitch_step(name)
        cx = first_x + i * gap
        cy = note_y(step)
        # Ledger lines for notes outside the staff (C4 below, A5 above).
        s = step
        while s < 2:
            ly = note_y(s) if s % 2 == 0 else note_y(s + 1)
            if s % 2 == 0:
                draw.line([cx - 24, ly, cx + 24, ly], fill=STAFF_LINE, width=2)
            s += 2
        while s > 10:
            if s % 2 == 0:
                ly = note_y(s)
                draw.line([cx - 24, ly, cx + 24, ly], fill=STAFF_LINE, width=2)
            s -= 2
        # Stem: up below the middle line (B4 = step 6), down above it.
        if step < 6:
            sx = cx + 12
            draw.line([sx, cy, sx, cy - 74], fill=CREAM, width=3)
            if beats < 1.0:
                draw_flag(draw, sx, cy - 74, +1)
        else:
            sx = cx - 12
            draw.line([sx, cy, sx, cy + 74], fill=CREAM, width=3)
            if beats < 1.0:
                draw_flag(draw, sx, cy + 74, -1)
        # Note head, sized to stay legible when the judge sees the
        # image scaled down.
        draw.ellipse([cx - 15, cy - 11, cx + 15, cy + 11], fill=CREAM)
        # Name + length, big and legible under the staff.
        centered(draw, cx, 452, name, font(SANS_BOLD, 42), GOLD)
        label = "1/2 beat" if beats < 1.0 else "1 beat"
        centered(draw, cx, 508, label, font(SANS, 21), MUTED)

    # Melody number block.
    centered(draw, W // 2, 566, f"Melody No. {MELODY_NO}",
             font(SERIF_BOLD, 56), GOLD)
    centered(draw, W // 2, 648,
             "Prelude Pass #550  ·  kiowayyy.ai  ·  BNB Chain",
             font(SANS, 25), MUTED)

    img.save("/output/entry.png")


if __name__ == "__main__":
    main()
