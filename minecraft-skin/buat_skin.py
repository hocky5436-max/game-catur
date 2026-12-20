"""Generator skin Minecraft 64x64: "Astral Arcanist".

Anime cowok berambut perak-lavender dengan helai cyan kosmik, mata heterokromia
(cyan & emas) yang menyala, jubah nebula bertabur bintang, sigil sihir di dada,
lambang bulan sabit di punggung, serta "partikel" sihir di lapisan luar.

Jalankan:  python3 buat_skin.py
Hasil   :  astral_arcanist.png (skin) dan preview.png (pratinjau depan/belakang)
"""
import random
from PIL import Image

OUT_DIR = __file__.rsplit("/", 1)[0]
random.seed(7)

PAL = {
    ".": (0, 0, 0, 0),
    # rambut
    "H": (236, 232, 255, 255), "h": (184, 170, 240, 255), "d": (124, 92, 214, 255),
    "e": (79, 210, 255, 255),
    # kulit
    "S": (250, 221, 200, 255), "s": (230, 190, 168, 255), "m": (205, 150, 140, 255),
    # mata
    "L": (24, 18, 48, 255), "W": (255, 255, 255, 255),
    "C": (60, 230, 255, 255), "Y": (255, 205, 70, 255),
    # pakaian
    "G": (232, 193, 90, 255), "g": (160, 122, 42, 255),
    "K": (14, 12, 28, 255), "k": (30, 26, 54, 255),
    "c": (150, 245, 255, 255), "b": (40, 110, 200, 255),
    "P": (190, 90, 255, 255), "p": (120, 50, 190, 255),
    "B": (28, 26, 66, 255), "r": (255, 140, 220, 255),
}

img = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
px = img.load()


def nebula(x, y):
    """Warna jubah nebula: gradasi halus navy-ungu-biru + bintang jarang."""
    import math
    if random.random() < 0.035:
        return random.choice([(255, 255, 255, 255), (170, 240, 255, 255)])
    v = (math.sin(x * 0.55 + y * 0.25) + math.sin(y * 0.45 - x * 0.2 + 1.3)) / 2  # -1..1
    a, b2, c2 = (16, 14, 44), (58, 30, 118), (26, 54, 120)
    t = (v + 1) / 2
    base = [int(a[i] + (b2[i] - a[i]) * t) if t < 0.7 else int(b2[i] + (c2[i] - b2[i]) * (t - 0.7) / 0.3)
            for i in range(3)]
    j = random.randint(-4, 4)
    return (max(0, base[0] + j), max(0, base[1] + j), max(0, base[2] + j), 255)


def put(x0, y0, rows):
    for dy, row in enumerate(rows):
        for dx, ch in enumerate(row):
            if ch == " ":
                continue
            px[x0 + dx, y0 + dy] = nebula(x0 + dx, y0 + dy) if ch == "N" else PAL[ch]


def fill(x0, y0, w, h, ch):
    put(x0, y0, [ch * w] * h)


def faces(ox, oy, w, h, d):
    """Koordinat tiap sisi kotak pada peta UV skin."""
    return {
        "top": (ox + d, oy), "bottom": (ox + d + w, oy),
        "right": (ox, oy + d), "front": (ox + d, oy + d),
        "left": (ox + d + w, oy + d), "back": (ox + d + w + d, oy + d),
    }


def sparkle(x0, y0, w, h, n, colors="WcCrPY"):
    """Partikel sihir (piksel terang) di lapisan luar."""
    for _ in range(n):
        x, y = x0 + random.randrange(w), y0 + random.randrange(h)
        px[x, y] = PAL[random.choice(colors)]


# ---------------- KEPALA ----------------
f = faces(0, 0, 8, 8, 8)
put(*f["top"], ["HHhHHeHH", "HhHHHeHh", "HHHhHeHH", "hHHHHeHH",
                "HHhHHHeH", "HHHHhHeH", "HhHHHHHH", "HHHhHHHH"])
put(*f["bottom"], ["SSSSSSSS"] * 6 + ["ssssssss"] * 2)
put(*f["front"], [
    "HHHHHeHH",
    "HHhHHeHh",
    "HSHHShHH",
    "hSSSSSSh",
    "hLLSSLLh",
    "SWCSSYWS",
    "SSSSSScS",
    "SSSSmSSS",
])
put(*f["right"], ["HHHHHHHH", "HHhHHHHH", "HHHHHHhH", "HHHhHHHh",
                  "HHHHsSSh", "hHHHsmSS", "HHHHsSSS", "HhHHSSSS"])
put(*f["left"], ["HHHHHHHH", "HHHHHhHH", "HhHHHHHH", "hHHHhHHH",
                 "hSSsHHHH", "SSmsHHHh", "SSSsHHHH", "SSSSHHhH"])
put(*f["back"], ["HHHHHHHH", "HHhHHHHH", "HeHHHhHH", "HeHHHHHH",
                 "hHeHHHhH", "hhHehHhh", "dhhhhhhd", "dddhdddd"])

# lapisan rambut (hat) — rambut runcing + ujung ungu
f = faces(32, 0, 8, 8, 8)
put(*f["top"], ["HH.hH.HH", "H.HHHeH.", "hHH..eHH", "HH.HHHeH",
                "H.HHh.HH", "HHH.HH.H", ".HhHH.HH", "HH.HHHhH"])
put(*f["front"], ["HhHHHehH", "HH.hHe.H", "d..d...d", "........",
                  "........", "........", "........", "........"])
put(*f["right"], ["HHHHHHHH", "HHhHHHHH", "dHHHHHdH", "HdHH...d",
                  ".dH.....", "..d.....", "........", "c......."])
put(*f["left"], ["HHHHHHHH", "HHHHHhHH", "HdHHHHHd", "d...HHdH",
                 ".....Hd.", ".....d..", "........", ".......W"])
put(*f["back"], ["HHHHHHHH", "HhHHHHhH", "HHeHHHHH", "HHHeHhHH",
                 "hHHHHHHd", "HdHHdHH.", "d.dH.d.d", "...d...."])

# ---------------- BADAN ----------------
f = faces(16, 16, 8, 12, 4)
put(*f["top"], ["NNNNNNNN", "NGKKKKGN", "NGKKKKGN", "NNNNNNNN"])
put(*f["bottom"], ["NKKKKKKN"] * 4)
put(*f["front"], [
    "NGKKKKGN",
    "NGkKKkGN",
    "NGKCCKGN",
    "NGCcWCGN",
    "NGCWcCGN",
    "NGKCCKGN",
    "NGKKKKGN",
    "NgGPPGgN",
    "NGKkkKGN",
    "NGKKKKGN",
    "NGKKKKGN",
    "GGGKKGGG",
])
for k in ("right", "left"):
    put(*f[k], ["NNNN"] * 11 + ["GGGG"])
put(*f["back"], [
    "NNNNNNNN",
    "NNNNNNNN",
    "NNNNNNNN",
    "NNGGGNNN",
    "NGGNNNNN",
    "NGNNNNcN",
    "NGNNNcWc",
    "NGGNNNcN",
    "NNGGGNNN",
    "NNNNNNNN",
    "NNNNNNNN",
    "GGGGGGGG",
])

# lapisan jaket: kerah tinggi, ujung jubah, partikel
f = faces(16, 32, 8, 12, 4)
put(*f["front"], ["GG....GG", "G......G", "........", "........", "........",
                  "........", "........", "........", "........", "........",
                  "N......N", "NG....GN"])
sparkle(f["front"][0], f["front"][1] + 8, 8, 2, 2, "Wc")
put(*f["back"], ["GGGGGGGG", "........", "........", "........", "........",
                 "........", "........", "........", "........", "........",
                 "NNNNNNNN", "NdNNdNNd"])
sparkle(f["back"][0], f["back"][1] + 1, 8, 9, 3, "WcP")
for k in ("right", "left"):
    put(*f[k], ["GGGG"] + ["...."] * 9 + ["NNNN", "NdNd"])

# ---------------- LENGAN ----------------
# tangan kanan = sihir cyan, tangan kiri = sihir ungu
for (ox, oy, glow, dark) in ((40, 16, "C", "b"), (32, 48, "P", "p")):
    f = faces(ox, oy, 4, 12, 4)
    put(*f["top"], ["NNNN", "NNNN", "NNNN", "NNNN"])
    put(*f["bottom"], ["SSSS", "S" + glow + glow + "S", "S" + glow + glow + "S", "SSSS"])
    sleeve = ["NNNN"] * 4 + [glow * 4] + ["NNNN"] * 4 + ["GGGG", "SSSS", "Ss" + glow + "S"]
    for k in ("right", "front", "left", "back"):
        put(*f[k], sleeve)

for (ox, oy, glow) in ((40, 32, "cCWb"), (48, 48, "PprW")):
    f = faces(ox, oy, 4, 12, 4)
    for k in ("right", "front", "left", "back"):
        x0, y0 = f[k]
        put(x0, y0 + 8, ["GgGg"])
        sparkle(x0, y0 + 9, 4, 3, 3, glow)     # aura sihir di tangan
        sparkle(x0, y0, 4, 8, 1, "Wc")          # partikel di lengan

# ---------------- KAKI ----------------
for (ox, oy, stripe) in ((0, 16, "right"), (16, 48, "left")):
    f = faces(ox, oy, 4, 12, 4)
    put(*f["top"], ["KKKK"] * 4)
    put(*f["bottom"], ["BBBB", "BccB", "BccB", "BBBB"])
    leg = ["kKKk"] * 7 + ["GGGG"] + ["BBBB", "BbBB", "BBBB", "cccc"]
    for k in ("right", "front", "left", "back"):
        put(*f[k], leg)
    put(*f[stripe], ["kPPk"] * 7)

for (ox, oy) in ((0, 32), (0, 48)):
    f = faces(ox, oy, 4, 12, 4)
    for k in ("right", "front", "left", "back"):
        x0, y0 = f[k]
        sparkle(x0, y0 + 8, 4, 4, 2, "cWP")   # jejak bintang di sepatu

img.save(f"{OUT_DIR}/astral_arcanist.png")

# ---------------- PRATINJAU ----------------
S = 12


def crop(x, y, w, h):
    return img.crop((x, y, x + w, y + h))


def doll(view):
    """Rakit tampak depan/belakang (base + overlay)."""
    c = Image.new("RGBA", (16, 32), (0, 0, 0, 0))
    k = "front" if view == "front" else "back"
    parts = [  # (base origin, overlay origin, w,h,d, posisi di boneka)
        ((0, 0), (32, 0), 8, 8, 8, (4, 0)),
        ((16, 16), (16, 32), 8, 12, 4, (4, 8)),
        ((40, 16), (40, 32), 4, 12, 4, (0, 8) if view == "front" else (12, 8)),
        ((32, 48), (48, 48), 4, 12, 4, (12, 8) if view == "front" else (0, 8)),
        ((0, 16), (0, 32), 4, 12, 4, (4, 20) if view == "front" else (8, 20)),
        ((16, 48), (0, 48), 4, 12, 4, (8, 20) if view == "front" else (4, 20)),
    ]
    for base, over, w, h, d, pos in parts:
        for o in (base, over):
            fx, fy = faces(o[0], o[1], w, h, d)[k]
            c.alpha_composite(crop(fx, fy, w, h), pos)
    return c.resize((16 * S, 32 * S), Image.NEAREST)


bg = Image.new("RGBA", (16 * S * 2 + 3 * 40 + 64 * 6, 32 * S + 80), (10, 8, 26, 255))
bpx = bg.load()
for _ in range(500):  # latar bintang
    x, y = random.randrange(bg.width), random.randrange(bg.height)
    bpx[x, y] = random.choice([(255, 255, 255, 255), (150, 230, 255, 255), (230, 160, 255, 255)])
bg.alpha_composite(doll("front"), (40, 40))
bg.alpha_composite(doll("back"), (80 + 16 * S, 40))
bg.alpha_composite(img.resize((64 * 6, 64 * 6), Image.NEAREST), (120 + 32 * S, (bg.height - 384) // 2))
bg.save(f"{OUT_DIR}/preview.png")
print("ok")
