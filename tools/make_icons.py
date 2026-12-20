#!/usr/bin/env python3
"""Generate FoodSafetyQuiz app icons (PWA + iOS AppIcon) from one vector-style design."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = 2048  # supersampled master
OUT = "/workspace/builds/food-safety-quiz-app/web/icons"
IOS_OUT = "/workspace/builds/food-safety-quiz-app/ios/Assets.xcassets/AppIcon.appiconset"
FONT = "/workspace/.fonts/NanumGothic-Bold.ttf"


def lerp(a, b, t):
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))


def diagonal_bg(size, c1, c2, c3):
    """Diagonal 3-stop gradient background (RGB)."""
    img = Image.new("RGB", (size, size))
    px = img.load()
    # precompute rows for speed using linear per-column base
    for y in range(size):
        for x in range(size):
            t = (x + y) / (2 * (size - 1))
            if t < 0.55:
                c = lerp(c1, c2, t / 0.55)
            else:
                c = lerp(c2, c3, (t - 0.55) / 0.45)
            px[x, y] = c
    return img


def radial_glow(img, cx, cy, radius, color, strength):
    """Additive soft radial highlight."""
    glow = Image.new("RGB", img.size, (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    steps = 40
    for i in range(steps, 0, -1):
        r = int(radius * i / steps)
        a = (1 - i / steps) ** 1.6 * strength
        col = tuple(int(c * a) for c in color)
        gd.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
    glow = glow.filter(ImageFilter.GaussianBlur(radius * 0.05))
    from PIL import ImageChops
    return ImageChops.add(img, glow)


def draw_check(draw, cx, cy, size, color, width):
    pts = [
        (cx - size * 0.42, cy + size * 0.02),
        (cx - size * 0.10, cy + size * 0.34),
        (cx + size * 0.46, cy - size * 0.32),
    ]
    draw.line(pts, fill=color, width=width, joint="curve")
    r = width // 2
    for (px, py) in pts:
        draw.ellipse((px - r, py - r, px + r, py + r), fill=color)


def build_master():
    img = diagonal_bg(S, (9, 22, 52), (18, 52, 132), (37, 99, 235))
    img = radial_glow(img, int(S * 0.22), int(S * 0.16), int(S * 0.75), (60, 130, 246), 0.55)
    img = radial_glow(img, int(S * 0.88), int(S * 0.95), int(S * 0.6), (16, 185, 129), 0.18)
    img = img.convert("RGBA")
    shadow = Image.new("RGBA", (S, S), (0, 0, 0, 0))

    # --- White note card with soft drop shadow ---
    card = (int(S * 0.215), int(S * 0.165), int(S * 0.785), int(S * 0.835))
    rad = int(S * 0.115)
    sd = ImageDraw.Draw(shadow)
    sd.rounded_rectangle(
        (card[0] + int(S * 0.012), card[1] + int(S * 0.030), card[2] + int(S * 0.012), card[3] + int(S * 0.030)),
        radius=rad, fill=(2, 10, 30, 130),
    )
    shadow = shadow.filter(ImageFilter.GaussianBlur(S * 0.028))
    img = Image.alpha_composite(img, shadow)

    d = ImageDraw.Draw(img)
    d.rounded_rectangle(card, radius=rad, fill=(255, 255, 255, 255))
    # subtle inner top highlight line
    d.rounded_rectangle(
        (card[0] + 8, card[1] + 8, card[2] - 8, card[3] - 8),
        radius=rad - 8, outline=(226, 232, 240, 255), width=10,
    )

    # --- Big "식" glyph in deep navy ---
    font = ImageFont.truetype(FONT, int(S * 0.40))
    text = "식"
    bbox = d.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    tx = (card[0] + card[2]) / 2 - tw / 2 - bbox[0]
    ty = (card[1] + card[3]) / 2 - th / 2 - bbox[1] - int(S * 0.035)
    # soft offset shadow under glyph
    d.text((tx + 6, ty + 10), text, font=font, fill=(15, 42, 95, 40))
    d.text((tx, ty), text, font=font, fill=(15, 42, 95, 255))

    # --- Green accent bar under the glyph ---
    bar_w, bar_h = int(S * 0.20), int(S * 0.026)
    bx = (card[0] + card[2]) / 2 - bar_w / 2
    by = int(S * 0.655)
    d.rounded_rectangle((bx, by, bx + bar_w, by + bar_h), radius=bar_h // 2, fill=(22, 163, 74, 255))
    d.rounded_rectangle((bx + bar_w * 0.62, by, bx + bar_w, by + bar_h), radius=bar_h // 2, fill=(74, 222, 128, 255))

    # --- Green check badge overlapping lower-right of card ---
    badge_r = int(S * 0.125)
    bcx, bcy = int(S * 0.735), int(S * 0.775)
    # badge shadow
    sh = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    sd2 = ImageDraw.Draw(sh)
    sd2.ellipse((bcx - badge_r, bcy - badge_r + int(S * 0.018), bcx + badge_r, bcy + badge_r + int(S * 0.018)),
                fill=(2, 10, 30, 110))
    sh = sh.filter(ImageFilter.GaussianBlur(S * 0.02))
    img = Image.alpha_composite(img, sh)
    d = ImageDraw.Draw(img)
    # white ring + green disc
    ring = int(S * 0.022)
    d.ellipse((bcx - badge_r - ring, bcy - badge_r - ring, bcx + badge_r + ring, bcy + badge_r + ring),
              fill=(255, 255, 255, 255))
    d.ellipse((bcx - badge_r, bcy - badge_r, bcx + badge_r, bcy + badge_r), fill=(22, 163, 74, 255))
    draw_check(d, bcx, bcy - int(S * 0.004), int(S * 0.145), (255, 255, 255, 255), int(S * 0.030))

    return img


def save_flat(img, size, path):
    """Opaque RGB PNG (no alpha) — required for apple-touch-icon & iOS AppIcon."""
    out = img.convert("RGB").resize((size, size), Image.LANCZOS)
    out.save(path, "PNG", optimize=True)


def main():
    master = build_master()
    # PWA icons — full-bleed opaque (maskable-safe, content well within 80% safe zone)
    for name, size in [("icon-192.png", 192), ("icon-512.png", 512), ("apple-touch-icon.png", 180)]:
        save_flat(master, size, f"{OUT}/{name}")
    # iOS AppIcon 1024 (opaque)
    save_flat(master, 1024, f"{IOS_OUT}/AppIcon-1024.png")
    # preview
    master.convert("RGB").resize((512, 512), Image.LANCZOS).save("/workspace/builds/food-safety-quiz-app/tools/icon-preview.png")
    print("icons written")


if __name__ == "__main__":
    main()
