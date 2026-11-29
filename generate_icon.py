"""Generate ResumeInt.icns — magnifying glass with neural nodes inside."""
from PIL import Image, ImageDraw
import os, subprocess, shutil, math

SIZE = 1024
img = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
draw = ImageDraw.Draw(img)

def rounded_rect(draw, xy, radius, fill):
    x0, y0, x1, y1 = xy
    draw.rectangle([x0+radius, y0, x1-radius, y1], fill=fill)
    draw.rectangle([x0, y0+radius, x1, y1-radius], fill=fill)
    draw.ellipse([x0, y0, x0+radius*2, y0+radius*2], fill=fill)
    draw.ellipse([x1-radius*2, y0, x1, y0+radius*2], fill=fill)
    draw.ellipse([x0, y1-radius*2, x0+radius*2, y1], fill=fill)
    draw.ellipse([x1-radius*2, y1-radius*2, x1, y1], fill=fill)

# ── Background ────────────────────────────────────────────────────────────────
rounded_rect(draw, [0, 0, SIZE, SIZE], 180, (6, 6, 6, 255))

# Subtle grid
for i in range(0, SIZE, 52):
    draw.line([(i, 0), (i, SIZE)], fill=(18, 18, 18, 255), width=1)
    draw.line([(0, i), (SIZE, i)], fill=(18, 18, 18, 255), width=1)

GREEN      = (0, 255, 65, 255)
GREEN_DIM  = (0, 180, 46, 255)
GREEN_DARK = (0, 80, 20, 255)
WHITE      = (255, 255, 255, 255)
GRAY       = (40, 40, 40, 255)

# ── Magnifying glass ──────────────────────────────────────────────────────────
CX, CY = 430, 420   # lens centre
R_OUTER = 270       # outer radius
R_INNER = 220       # inner (glass) radius
RING    = 38        # ring thickness

# Lens ring
draw.ellipse([CX-R_OUTER, CY-R_OUTER, CX+R_OUTER, CY+R_OUTER], fill=GREEN)
draw.ellipse([CX-R_INNER, CY-R_INNER, CX+R_INNER, CY+R_INNER], fill=(10, 10, 10, 255))

# Handle — thick rounded bar at ~45°
angle = math.radians(135)
h_start_x = int(CX + R_OUTER * math.cos(angle))
h_start_y = int(CY + R_OUTER * math.sin(angle))
h_end_x   = int(CX + (R_OUTER + 230) * math.cos(angle))
h_end_y   = int(CY + (R_OUTER + 230) * math.sin(angle))

# Draw handle as thick line (multiple passes)
for w in range(36, 0, -2):
    alpha = int(255 * (w / 36))
    handle_img = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    hd = ImageDraw.Draw(handle_img)
    hd.line([(h_start_x, h_start_y), (h_end_x, h_end_y)],
            fill=(*GREEN[:3], alpha), width=w)
    img = Image.alpha_composite(img, handle_img)

draw = ImageDraw.Draw(img)

# Round cap at end of handle
draw.ellipse([h_end_x-22, h_end_y-22, h_end_x+22, h_end_y+22], fill=GREEN)

# ── Neural network nodes inside lens ─────────────────────────────────────────
nodes = [
    (CX - 90, CY - 80),   # input 1
    (CX - 90, CY + 20),   # input 2
    (CX - 90, CY + 110),  # input 3
    (CX + 10, CY - 40),   # hidden 1
    (CX + 10, CY + 60),   # hidden 2
    (CX + 110, CY + 10),  # output
]

connections = [
    (0, 3), (0, 4),
    (1, 3), (1, 4),
    (2, 3), (2, 4),
    (3, 5), (4, 5),
]

# Connection lines (dim green)
for a, b in connections:
    x1, y1 = nodes[a]
    x2, y2 = nodes[b]
    draw.line([(x1, y1), (x2, y2)], fill=GREEN_DARK, width=4)

# Node circles
node_r = [16, 16, 16, 18, 18, 22]
for i, (nx, ny) in enumerate(nodes):
    r = node_r[i]
    draw.ellipse([nx-r-2, ny-r-2, nx+r+2, ny+r+2], fill=(10, 10, 10, 255))
    draw.ellipse([nx-r, ny-r, nx+r, ny+r], fill=GREEN)
    draw.ellipse([nx-r+6, ny-r+6, nx+r-6, ny+r-6], fill=(10, 10, 10, 255))

# Pulse ring on output node
ox, oy = nodes[5]
for pr in [34, 48]:
    pulse_img = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    pd = ImageDraw.Draw(pulse_img)
    alpha = 120 if pr == 34 else 50
    pd.ellipse([ox-pr, oy-pr, ox+pr, oy+pr],
               outline=(*GREEN[:3], alpha), width=3)
    img = Image.alpha_composite(img, pulse_img)

draw = ImageDraw.Draw(img)

# ── Bottom label ──────────────────────────────────────────────────────────────
try:
    from PIL import ImageFont
    font = ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", 68)
    label = "RESUMEINT"
    bbox = draw.textbbox((0, 0), label, font=font)
    lw = bbox[2] - bbox[0]
    draw.text(((SIZE - lw) // 2, SIZE - 145), label,
              fill=(45, 45, 45, 255), font=font)
except Exception:
    pass

# ── Save & build iconset ──────────────────────────────────────────────────────
master = "/tmp/icon_1024.png"
img.save(master)

iconset = "/tmp/ResumeInt.iconset"
os.makedirs(iconset, exist_ok=True)

sizes = [16, 32, 64, 128, 256, 512, 1024]
for s in sizes:
    resized = img.resize((s, s), Image.LANCZOS)
    resized.save(f"{iconset}/icon_{s}x{s}.png")
    if s <= 512:
        img.resize((s*2, s*2), Image.LANCZOS).save(f"{iconset}/icon_{s}x{s}@2x.png")

out = "/Users/admin/resume-screener/ResumeInt.icns"
subprocess.run(["iconutil", "-c", "icns", iconset, "-o", out], check=True)
shutil.rmtree(iconset)
print(f"Icon created: {out}")
