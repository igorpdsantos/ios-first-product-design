#!/usr/bin/env python3
"""Contraste WCAG 2.x.
Uso: contrast.py [--ui | --large] FG BG [FG BG ...]
Cores: #rgb, #rrggbb, #rrggbbaa, rgb(r g b / a), rgba(r,g,b,a), oklch(L C H / a)
Limite: 4,5:1 (padrão) ou 3:1 com --ui (ícone, borda, foco) ou --large (texto >= 24px ou >= 18,66px bold).
FG com alfa é composto sobre BG. Sai com código 1 se algum par ficar abaixo do limite."""
import math
import re
import sys

def _num(s, full):
    return float(s[:-1]) / 100 * full if s.endswith("%") else float(s)

def parse(c):
    c = c.strip().lower()
    m = re.fullmatch(r"(rgba?|oklch)\((.*)\)", c)
    if m:
        p = [x for x in re.split(r"[\s,/]+", m[2].strip()) if x]
        if len(p) not in (3, 4):
            raise SystemExit(f"cor inválida: {c}")
        a = _num(p[3], 1) if len(p) == 4 else 1.0
        if m[1] != "oklch":
            return tuple(_num(x, 255) for x in p[:3]), a
        L, C = _num(p[0], 1), _num(p[1], 0.4)
        h = math.radians(float(p[2].removesuffix("deg")))
        x, y = C * math.cos(h), C * math.sin(h)
        l = (L + 0.3963377774 * x + 0.2158037573 * y) ** 3
        mm = (L - 0.1055613458 * x - 0.0638541728 * y) ** 3
        s = (L - 0.0894841775 * x - 1.2914855480 * y) ** 3
        lin = (4.0767416621 * l - 3.3077115913 * mm + 0.2309699292 * s,
               -1.2684380046 * l + 2.6097574011 * mm - 0.3413193965 * s,
               -0.0041960863 * l - 0.7034186147 * mm + 1.7076147010 * s)

        def enc(v):  # fora do gamut sRGB: corta
            v = min(1.0, max(0.0, v))
            return 255 * (12.92 * v if v <= 0.0031308 else 1.055 * v ** (1 / 2.4) - 0.055)
        return tuple(enc(v) for v in lin), a
    h = c.lstrip("#")
    if len(h) in (3, 4):
        h = "".join(ch * 2 for ch in h)
    if not re.fullmatch(r"[0-9a-f]{6}([0-9a-f]{2})?", h):
        raise SystemExit(f"cor inválida: {c}")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)), (int(h[6:], 16) / 255 if len(h) == 8 else 1.0)

def lum(rgb):
    def ch(v):
        v /= 255
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(v) for v in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

def ratio(fg, bg):
    (f, a), (b, ba) = parse(fg), parse(bg)
    if ba != 1.0:
        raise SystemExit("o fundo precisa ser opaco")
    f = tuple(a * x + (1 - a) * y for x, y in zip(f, b))
    hi, lo = sorted((lum(f), lum(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)

def main(args):
    limit = 4.5
    if args and args[0] in ("--ui", "--large"):
        limit, args = 3.0, args[1:]
    if not args or len(args) % 2:
        raise SystemExit(__doc__)
    fail = False
    for fg, bg in zip(args[::2], args[1::2]):
        r = ratio(fg, bg)
        fail |= r < limit
        print(f"{fg} sobre {bg}: {math.floor(r * 100) / 100:.2f}:1  {'OK' if r >= limit else 'REPROVA'} (mín. {limit}:1)")
    return 1 if fail else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
