#!/usr/bin/env python3
"""One Image: The Fridge at 3 A.M. — make.fun bounty entry.

Pure standard library. Rasterises one 1024x1024 scene into an RGB
buffer and writes it as a PNG to /output/entry.png.

Scene: 3 a.m. inside the fridge. A wall clock reads 3:00. The milk
carton stands guard, flashlight catching a startled pickle jar.
Below, a noodle bowl and a cheese wedge hold a secret meeting around
a tiny table with a red chart. On the bottom shelf a cake slice with
one bite missing pretends it was never touched, crumbs beside it.
"""
import os
import struct
import zlib

W = H = 1024
buf = bytearray(W * H * 3)


def px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        buf[i:i + 3] = bytes(c)


def rect(x0, y0, x1, y1, c):
    for y in range(max(0, y0), min(H, y1)):
        row = y * W * 3
        for x in range(max(0, x0), min(W, x1)):
            i = row + x * 3
            buf[i:i + 3] = bytes(c)


def ellipse(cx, cy, rx, ry, c):
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                px(x, y, c)


def tri(p1, p2, p3, c):
    xs = [p1[0], p2[0], p3[0]]
    ys = [p1[1], p2[1], p3[1]]
    d = (p2[1] - p3[1]) * (p1[0] - p3[0]) + (p3[0] - p2[0]) * (p1[1] - p3[1])
    if d == 0:
        return
    for y in range(min(ys), max(ys) + 1):
        for x in range(min(xs), max(xs) + 1):
            a = ((p2[1] - p3[1]) * (x - p3[0]) + (p3[0] - p2[0]) * (y - p3[1])) / d
            b = ((p3[1] - p1[1]) * (x - p3[0]) + (p1[0] - p3[0]) * (y - p3[1])) / d
            if a >= 0 and b >= 0 and a + b <= 1:
                px(x, y, c)


def line(x0, y0, x1, y1, c, w=6):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        x = x0 + (x1 - x0) * s // steps
        y = y0 + (y1 - y0) * s // steps
        ellipse(x, y, w // 2, w // 2, c)


def eyes(cx, cy, gap=26, r=11, look=0):
    for s in (-1, 1):
        ellipse(cx + s * gap, cy, r + 5, r + 7, (255, 255, 255))
        ellipse(cx + s * gap + look, cy + 2, r - 4, r - 3, (25, 25, 35))


NIGHT = (16, 20, 44)
INNER = (240, 249, 255)
SHELF = (170, 205, 230)
DARK = (25, 25, 35)

# Dark kitchen, cold glow spilling from the open fridge.
rect(0, 0, W, H, NIGHT)
for r in range(560, 0, -40):
    ellipse(512, 520, r, int(r * 0.92), (30 + (560 - r) // 14, 42 + (560 - r) // 12, 84))
rect(0, 880, W, H, (24, 28, 58))

# Fridge body and swung-open door with jars.
rect(212, 70, 812, 930, (150, 180, 210))
rect(232, 90, 792, 910, INNER)
tri((812, 110), (960, 190), (960, 900), (190, 214, 235))
tri((812, 110), (812, 910), (960, 900), (168, 198, 224))
rect(852, 300, 922, 470, (225, 240, 250))
rect(866, 330, 892, 430, (240, 120, 90))
rect(896, 350, 918, 430, (120, 200, 120))

for y in (360, 590, 820):
    rect(232, y, 792, y + 16, SHELF)

# Wall clock reading 3:00.
ellipse(120, 150, 74, 74, (245, 245, 240))
ellipse(120, 150, 62, 62, (255, 255, 255))
line(120, 150, 120, 102, DARK, 9)
line(120, 150, 162, 150, DARK, 9)
ellipse(120, 150, 9, 9, (220, 60, 60))

# Top shelf: milk carton on guard duty, flashlight on the pickle jar.
rect(300, 190, 430, 360, (250, 250, 252))
tri((300, 190), (365, 128), (430, 190), (210, 225, 240))
rect(300, 262, 430, 360, (70, 140, 220))
ellipse(365, 312, 30, 24, (255, 255, 255))
eyes(365, 222, gap=30, look=6)
line(348, 248, 382, 248, DARK, 6)
line(430, 300, 505, 340, DARK, 12)
rect(492, 326, 540, 362, (240, 190, 60))
tri((540, 330), (770, 250), (770, 470), (255, 244, 170))
rect(620, 216, 730, 360, (190, 230, 200))
rect(612, 196, 738, 222, (90, 160, 90))
for cx, cy in ((652, 280), (692, 262), (672, 322)):
    ellipse(cx, cy, 20, 34, (70, 160, 80))
eyes(675, 252, gap=24, look=-6)
ellipse(675, 292, 12, 16, DARK)

# Middle shelf: leftovers' secret meeting around a tiny table.
ellipse(512, 560, 170, 30, (150, 110, 80))
rect(496, 560, 528, 592, (120, 86, 60))
tri((340, 460), (520, 460), (480, 560), (230, 80, 80))
tri((340, 460), (480, 560), (380, 560), (230, 80, 80))
rect(340, 452, 520, 476, (245, 230, 190))
for x in range(370, 500, 26):
    line(x, 452, x + 12, 420, (245, 210, 120), 9)
eyes(430, 512, gap=30)
line(414, 540, 446, 540, DARK, 6)
tri((590, 560), (740, 560), (740, 440), (250, 200, 70))
for cx, cy, r in ((700, 520, 20), (660, 545, 14), (722, 478, 12)):
    ellipse(cx, cy, r, r, (230, 170, 50))
eyes(688, 505, gap=22, look=-5)
rect(548, 452, 612, 520, (255, 255, 255))
line(558, 500, 578, 472, (220, 60, 60), 6)
line(578, 472, 592, 486, (220, 60, 60), 6)
line(592, 486, 604, 460, (220, 60, 60), 6)

# Bottom shelf: cake slice pretending it was never touched.
ellipse(512, 812, 250, 34, (200, 220, 238))
tri((330, 800), (690, 800), (690, 620), (250, 220, 190))
tri((330, 800), (690, 800), (690, 760), (245, 150, 170))
tri((330, 800), (690, 800), (690, 700), (255, 245, 225))
ellipse(690, 620, 46, 46, INNER)
ellipse(648, 648, 34, 34, INNER)
ellipse(660, 600, 30, 30, INNER)
ellipse(598, 652, 29, 29, (215, 40, 70))
line(598, 626, 622, 598, (90, 140, 70), 7)
eyes(500, 716, gap=34, look=8)
line(478, 752, 522, 744, DARK, 6)
for cx, cy in ((430, 660), (600, 740), (400, 760)):
    ellipse(cx, cy, 10, 8, (210, 170, 120))

# Guard cap and badge on the milk; cheese points at its chart;
# a nervous sweat drop gives the cake away.
rect(318, 150, 412, 176, (40, 60, 120))
rect(300, 170, 430, 186, (40, 60, 120))
ellipse(365, 163, 12, 12, (250, 210, 70))
line(640, 520, 600, 492, DARK, 8)
ellipse(452, 668, 12, 20, (110, 190, 240))
tri((440, 660), (464, 660), (452, 640), (110, 190, 240))

# Cold mist pooling at the bottom.
for cx, cy, rx in ((330, 890, 130), (540, 905, 160), (720, 890, 120)):
    ellipse(cx, cy, rx, 30, (225, 242, 252))


def write_png(path):
    raw = b"".join(b"\x00" + bytes(buf[y * W * 3:(y + 1) * W * 3]) for y in range(H))

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 9))
           + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(png)


def main():
    os.makedirs("/output", exist_ok=True)
    write_png("/output/entry.png")


if __name__ == "__main__":
    main()
