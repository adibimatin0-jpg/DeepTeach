"""Generate DeepTeach logo SVGs (neo-brutalist comic style).
Wordmark is converted to outlines so the SVGs need no fonts."""
import glob
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FONT = glob.glob("/usr/share/fonts/truetype/sand-box/google/Unbounded/Unbounded-VariableFont_wght.ttf")[0]
font = instantiateVariableFont(TTFont(FONT), {"wght": 800})
gs, cmap, upm = font.getGlyphSet(), font.getBestCmap(), font["head"].unitsPerEm
cap = font["OS/2"].sCapHeight / upm

INK, CREAM, YELLOW, COBALT, PINK, MINT = "#0D0D0D", "#FFF6E0", "#FFD60A", "#3D5AFE", "#FF4F81", "#2BD9A0"

def text_paths(text, size, tracking=-0.02):
    scale = size / upm
    x, out = 0, []
    for ch in text:
        g = cmap[ord(ch)]
        pen = SVGPathPen(gs, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
        gs[g].draw(TransformPen(pen, (scale, 0, 0, -scale, x, 0)))
        out.append((ch, pen.getCommands(), x))
        x += gs[g].width * scale + tracking * size
    return out, x - tracking * size

BUBBLE = "M19 3H71A16 16 0 0 1 87 19V63A16 16 0 0 1 71 79H38L17 94L22 79H19A16 16 0 0 1 3 63V19A16 16 0 0 1 19 3Z"

def mark(shadow):
    """speech-bubble tile + three nested D's (Medium / Advanced / Veteran) = depth"""
    return f'''<path d="{BUBBLE}" transform="translate(7 7)" fill="{shadow}"/>
<path d="{BUBBLE}" fill="{YELLOW}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>
<g stroke="{INK}" stroke-linejoin="round" stroke-width="4.5" transform="translate(-3 -1.5) scale(1.1)  translate(-1.5 .5)">
<path d="M23 17H43A23 23 0 0 1 43 63H23Z" fill="{COBALT}"/>
<path d="M23 27H41A13 13 0 0 1 41 53H23Z" fill="{PINK}" stroke-width="4"/>
<path d="M23 35H38A5 5 0 0 1 38 45H23Z" fill="{MINT}" stroke-width="3.6"/>
</g>'''

def write_mark():
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 101" width="100" height="101" role="img" aria-label="DeepTeach mark"><title>DeepTeach</title>
{mark(INK)}
</svg>'''
    open("assets/brand/logo-mark.svg", "w").write(svg)

def write_logo(name, dark):
    size = 40
    chars, w = text_paths("DeepTeach", size)
    shadow = CREAM if dark else INK
    c1 = CREAM if dark else INK
    deep_w = chars[4][2]            # x where "Teach" starts
    base = 41 + cap * size / 2
    x0 = 118
    pad_x, pad_h = 9, cap * size + 22
    GAP = 12
    px = x0 + deep_w + GAP - pad_x + 2
    pw = (w - deep_w) + 2 * pad_x - 4
    py = 41 - pad_h / 2
    deep = "".join(f'<path d="{d}" transform="translate({x0} {base:.1f})" fill="{c1}"/>' for ch, d, x in chars[:4])
    teach = "".join(f'<path d="{d}" transform="translate({x0 + GAP} {base:.1f})" fill="{INK}"/>' for ch, d, x in chars[4:])
    W = px + pw + 14
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} 101" width="{W:.0f}" height="101" role="img" aria-label="DeepTeach"><title>DeepTeach</title>
{mark(shadow)}
{deep}
<g transform="rotate(-2.5 {px + pw/2:.1f} 41)">
<rect x="{px + 5:.1f}" y="{py + 5:.1f}" width="{pw:.1f}" height="{pad_h:.1f}" rx="7" fill="{shadow}"/>
<rect x="{px:.1f}" y="{py:.1f}" width="{pw:.1f}" height="{pad_h:.1f}" rx="7" fill="{YELLOW}" stroke="{INK}" stroke-width="4"/>
{teach}
</g>
</svg>'''
    open(f"assets/brand/{name}", "w").write(svg)

write_mark(); write_logo("logo.svg", False); write_logo("logo-dark.svg", True)
