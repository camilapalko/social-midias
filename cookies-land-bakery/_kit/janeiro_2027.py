"""Janeiro/2027 · Cookies Land Bakery (lote gerado em 2026-12-20).
Aplica os 5 padrões visuais aprovados:
1. Tipografia híbrida: Quicksand-Bold + Sacramento cursiva nos destaques afetivos
2. Zona segura 1:1 (bottom >= 185px nos textos principais de capa/cards)
3. Indicador de deslize refinado com borda dourada (#E8C382) na capa dos carrosséis
4. Appetite appeal (contraste, saturação sutil, nitidez refinada e correção de tom)
5. Cards de vidro fosco com filete dourado (#E8C382) e textura sutil artesanal
"""
import math
import pathlib
import random
import shutil
import numpy as np
from PIL import Image, ImageOps, ImageFilter, ImageEnhance, ImageDraw, ImageChops
from playwright.sync_api import sync_playwright

KIT = pathlib.Path(__file__).parent
BASE = KIT.parent
FOTOS = BASE / "fotos"
PREP = KIT / "prep"
OUT = BASE / "2026-12-20"

CSS = """
@font-face{font-family:Quicksand;font-weight:600;src:url(quicksand-latin-600-normal.woff2)}
@font-face{font-family:Quicksand;font-weight:700;src:url(quicksand-latin-700-normal.woff2)}
@font-face{font-family:Nunito;font-weight:400;src:url(nunito-latin-400-normal.woff2)}
@font-face{font-family:Nunito;font-weight:700;src:url(nunito-latin-700-normal.woff2)}
@font-face{font-family:Sacramento;src:url(sacramento-latin-400-normal.woff2)}
:root{
  --rosa:#FFE9F7;--rosaT:255,233,247;
  --creme:#F5E6D3;--cremeT:245,230,211;
  --borda:#EBD3DF;--cacau:#857055;--esc:#5A4636;
  --manteiga:#F8D080;--pessego:#F2B08C;--pforte:#D9825A;
  --ouro:#E8C382;
}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;overflow:hidden}
body{font-family:Nunito;color:var(--esc);background:var(--rosa);position:relative}
body.creme{background:var(--creme)}
.bg{position:absolute;inset:0;background-size:cover;background-repeat:no-repeat}
.fade{position:absolute;left:0;right:0;bottom:0}
.sobre{font-family:Quicksand;font-weight:700;font-size:26px;letter-spacing:.16em;text-transform:uppercase;color:var(--pforte)}
.tit{font-family:Quicksand;font-weight:700;font-size:70px;line-height:1.05;color:var(--esc);letter-spacing:-.015em}
.tit.m{font-size:58px}
.corpo{font-size:40px;line-height:1.36;color:var(--esc)}
.dots{position:absolute;bottom:48px;left:72px;display:flex;gap:10px;z-index:10}
.dots i{width:12px;height:12px;border-radius:50%;background:var(--cacau);opacity:.28}
.dots i.on{opacity:.92;width:36px;border-radius:6px}
.spark{position:absolute;z-index:4}
.tag{display:inline-block;font-family:Quicksand;font-weight:700;font-size:28px;padding:6px 20px;border-radius:40px;background:var(--manteiga);border:1.5px solid var(--ouro);color:var(--esc)}
.cursiva{font-family:Sacramento;font-weight:400;display:inline-block;line-height:.85}
"""

TEXTURE = (
    '<svg style="position:fixed;inset:0;width:100%;height:100%;pointer-events:none;'
    'opacity:0.04;mix-blend-mode:multiply;z-index:99">'
    '<filter id="paper"><feTurbulence type="fractalNoise" baseFrequency="0.75" '
    'numOctaves="3" stitchTiles="stitch"/></filter>'
    '<rect width="100%" height="100%" filter="url(#paper)"/></svg>'
)


def spark(x, y, s=56, c="#F8D080"):
    return (
        f'<svg class="spark" style="left:{x}px;top:{y}px" width="{s}" height="{s}" viewBox="0 0 40 40">'
        f'<path d="M20 2 C22 14 26 18 38 20 C26 22 22 26 20 38 C18 26 14 22 2 20 C14 18 18 14 20 2Z" '
        f'fill="{c}" stroke="#857055" stroke-width="1.4" stroke-linejoin="round"/></svg>'
    )


def page(body, cls=""):
    return (
        f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head>'
        f'<body class="{cls}">{body}{TEXTURE}</body></html>'
    )


def dots(i, n, cor="#5A4636"):
    if n <= 1:
        return ""
    items = "".join(
        f'<i class="{"on" if k == i else ""}" style="background:{cor}"></i>' for k in range(n)
    )
    return f'<div class="dots">{items}</div>'


def pill_sobre(texto, bg="#F8D080", cor="#5A4636"):
    return (
        f'<div style="display:inline-flex;align-items:center;padding:7px 22px;border-radius:26px;'
        f'background:{bg};border:1.5px solid #E8C382;margin-bottom:18px">'
        f'<span style="font-family:Quicksand;font-weight:700;font-size:23px;letter-spacing:.13em;'
        f'text-transform:uppercase;color:{cor}">{texto}</span></div>'
    )


def badge_deslize():
    return (
        '<div style="position:absolute;right:72px;bottom:40px;z-index:10;display:flex;align-items:center;'
        'gap:10px;padding:9px 22px;border-radius:24px;background:rgba(255,246,236,0.84);'
        'border:1.5px solid #E8C382;backdrop-filter:blur(8px);box-shadow:0 6px 16px rgba(70,45,35,0.14)">'
        '<span style="font-family:Quicksand;font-weight:700;font-size:22px;letter-spacing:.09em;'
        'color:#D9825A;text-transform:uppercase">deslize</span>'
        '<span style="font-size:24px;color:#D9825A;line-height:1">➔</span></div>'
    )


def logo_selo(pos="right:56px;top:48px", width=155, glow=True, halo=True):
    fl = "filter:drop-shadow(0 0 14px rgba(255,255,255,.9));" if glow else ""
    hl = (
        '<div style="position:absolute;right:0;top:0;width:360px;height:240px;'
        'background:radial-gradient(ellipse at 74% 34%, rgba(255,250,245,.68), rgba(255,250,245,0) 68%);z-index:8;pointer-events:none"></div>'
    ) if (halo and "right:" in pos and "top:" in pos) else ""
    return f'{hl}<img src="prep/logo-t.png" style="position:absolute;{pos};width:{width}px;opacity:.86;{fl}z-index:9">'


CORES = {
    "rosa": ("255,233,247", "#5A4636", "#D9825A", "#F8D080", "#5A4636"),
    "creme": ("245,230,211", "#5A4636", "#D9825A", "#F8D080", "#5A4636"),
    "cacau": ("78,56,42", "#FFF6EC", "#F8D080", "#E8C382", "#FFF6EC"),
}


def capa_v2(foto, sobre, titulo_html, i=0, n=4, pos="center 35%", h=670, cor="rosa",
            logo_pos="right:56px;top:48px", logo_glow=True):
    rgb, txt_c, acc_c, pill_bg, dot_c = CORES[cor]
    pill_txt = "#5A4636"
    fade_html = (
        f'<div class="fade" style="height:{h}px;background:linear-gradient(to top, '
        f'rgba({rgb},1) 0%, rgba({rgb},0.97) 44%, rgba({rgb},0.68) 68%, rgba({rgb},0) 100%)"></div>'
    )
    return page(
        f'<div class="bg" style="background-image:url(prep/{foto}.jpg);background-position:{pos}"></div>'
        f'{fade_html}'
        f'{logo_selo(logo_pos, 150, glow=logo_glow)}'
        f'<div style="position:absolute;left:72px;right:72px;bottom:185px;z-index:8">'
        f'{pill_sobre(sobre, pill_bg, pill_txt)}'
        f'<div class="tit" style="font-size:66px;line-height:1.08;color:{txt_c}">{titulo_html}</div>'
        f'</div>'
        f'{badge_deslize() if (n > 1 and i == 0) else ""}'
        f'{dots(i, n, dot_c)}'
    )


def vidro_card(foto, sobre, titulo_html, corpo_html, i=0, n=1, pos="center",
               top_pct="50%", logo_pos="right:56px;top:48px", dark_bg=False, extra_dots_cor="#5A4636"):
    """Card de vidro fosco com filete dourado (#E8C382) na zona segura 1:1."""
    bg_card = "rgba(255,246,236,0.90)"
    return page(
        f'<div class="bg" style="background-image:url(prep/{foto}.jpg);background-position:{pos}"></div>'
        f'{spark(80, 180, 52, "#F8D080")}{spark(945, 250, 44, "#F2B08C")}'
        f'{logo_selo(logo_pos, 150, glow=True)}'
        f'<div style="position:absolute;left:76px;right:76px;top:{top_pct};transform:translateY(-50%);'
        f'background:{bg_card};backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);'
        f'border-radius:40px;border:2.5px solid #E8C382;box-shadow:0 24px 50px rgba(70,45,35,0.26);'
        f'padding:54px 52px;z-index:8">'
        f'<div style="text-align:center">'
        f'<div class="sobre" style="font-size:24px;color:#D9825A">{sobre}</div>'
        f'<div class="tit" style="font-size:58px;margin-top:10px;line-height:1.1">{titulo_html}</div>'
        f'</div>'
        f'<div style="width:100%;height:1.5px;background:linear-gradient(to right,transparent,#E8C382,transparent);margin:26px 0 28px"></div>'
        f'{corpo_html}'
        f'</div>'
        f'{dots(i, n, "#F8D080" if dark_bg else extra_dots_cor)}'
    )


def diario_v2(foto, etiqueta, legenda, i, n, pos="center"):
    """Diário de produção refinado com etiqueta em vidro fosco e filete dourado dentro da zona 1:1."""
    return page(
        f'<div class="bg" style="background-image:url(prep/{foto}.jpg);background-position:{pos}"></div>'
        f'{logo_selo("right:56px;top:48px", 150, glow=True)}'
        f'<div style="position:absolute;left:72px;right:140px;bottom:185px;z-index:8;'
        f'background:rgba(255,248,241,0.92);backdrop-filter:blur(14px);border-radius:28px;'
        f'border:2px solid #E8C382;padding:28px 40px 32px;box-shadow:0 18px 38px rgba(60,40,30,0.26)">'
        f'<div style="font-family:Sacramento;font-size:88px;line-height:.88;color:#D9825A">{etiqueta}</div>'
        f'<div style="font-size:38px;line-height:1.3;margin-top:10px;color:#5A4636">{legenda}</div>'
        f'</div>'
        f'{dots(i, n, "#FFF6EC")}'
    )


def cta_v2(frase, i, n, sub="Peça pelo WhatsApp · Link na bio", nota="Retiradas na Vila Regente Feijó ou entrega por aplicativo", cls="rosa"):
    bg = "#FFE9F7" if cls == "rosa" else "#F5E6D3"
    return page(
        f'<div style="position:absolute;inset:0;background:{bg}"></div>'
        f'{spark(120, 210, 64, "#F8D080")}{spark(890, 250, 50, "#F2B08C")}{spark(920, 980, 44, "#F8D080")}'
        f'<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;'
        f'justify-content:center;padding:0 96px;text-align:center;z-index:8">'
        f'<img src="prep/logo-t.png" style="width:450px;opacity:.86">'
        f'<div style="font-family:Sacramento;font-size:90px;color:#857055;line-height:1;margin-top:14px">com afeto em cada mordida</div>'
        f'<div style="font-family:Quicksand;font-weight:700;font-size:50px;line-height:1.18;color:#5A4636;margin-top:54px">{frase}</div>'
        f'<div style="display:inline-flex;align-items:center;margin-top:36px;padding:14px 38px;border-radius:40px;'
        f'background:#F8D080;border:2px solid #E8C382;box-shadow:0 12px 28px rgba(217,130,90,0.22)">'
        f'<span style="font-family:Quicksand;font-weight:700;font-size:30px;color:#5A4636">{sub}</span></div>'
        f'<div style="font-size:30px;color:#857055;margin-top:24px">{nota}</div>'
        f'</div>'
        f'{dots(i, n, "#5A4636")}',
        cls=cls,
    )


def foto_pura_v2(foto, pos="center", logo_pos="right:56px;top:48px", halo=False):
    glow = (
        '<div style="position:absolute;right:0;top:0;width:440px;height:300px;'
        'background:radial-gradient(ellipse at 70% 34%, rgba(255,255,255,.65), rgba(255,255,255,0) 64%);z-index:5"></div>'
    ) if halo else ""
    return page(
        f'<div class="bg" style="background-image:url(prep/{foto}.jpg);background-position:{pos}"></div>'
        f'{glow}'
        f'{logo_selo(logo_pos, 185, glow=True)}'
    )


def _cv(W, H, fx, fy):
    sc = 1080 / W
    h = H * sc
    return fx * 1080, fy * h - (h - 1350) / 2


def seta(sx, sy, tx, ty, laco=True):
    dx, dy = tx - sx, ty - sy
    L = math.hypot(dx, dy) or 1
    nx, ny = -dy / L, dx / L
    c1 = (sx + dx * .25 + nx * L * .30, sy + dy * .25 + ny * L * .30)
    c2 = (sx + dx * .75 - nx * L * .22, sy + dy * .75 - ny * L * .22)
    d = f"M{sx:.0f},{sy:.0f} "
    if laco:
        ux, uy = dx / L, dy / L
        p1 = (sx + ux * 30 + nx * 26, sy + uy * 30 + ny * 26)
        p2 = (sx + ux * 10 - nx * 10, sy + uy * 10 - ny * 10)
        d += f"C{sx+ux*36:.0f},{sy+uy*36:.0f} {p1[0]+ux*8:.0f},{p1[1]+uy*8:.0f} {p1[0]:.0f},{p1[1]:.0f} "
        d += f"C{p1[0]-ux*26:.0f},{p1[1]-uy*26:.0f} {p2[0]:.0f},{p2[1]:.0f} {sx+ux*20:.0f},{sy+uy*20:.0f} "
    d += f"C{c1[0]:.0f},{c1[1]:.0f} {c2[0]:.0f},{c2[1]:.0f} {tx:.0f},{ty:.0f}"
    ang = math.atan2(ty - c2[1], tx - c2[0])
    a1 = (tx - 26 * math.cos(ang - .5), ty - 26 * math.sin(ang - .5))
    a2 = (tx - 26 * math.cos(ang + .5), ty - 26 * math.sin(ang + .5))
    d += f" M{a1[0]:.0f},{a1[1]:.0f} L{tx:.0f},{ty:.0f} L{a2[0]:.0f},{a2[1]:.0f}"
    return f'<path d="{d}" fill="none" stroke="#FFF6EC" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>'


def anotado_v2(foto, WH, titulo_html, notas, tpos=(0.5, 0.84), pos="center"):
    W, H = WH
    svg = ""
    labels = ""
    for txt, lp, sp, tp in notas:
        lx, ly = _cv(W, H, *lp)
        sx, sy = _cv(W, H, *sp)
        tx, ty = _cv(W, H, *tp)
        svg += seta(sx, sy, tx, ty)
        labels += (
            f'<div style="position:absolute;left:{lx:.0f}px;top:{ly:.0f}px;transform:translate(-50%,-50%);'
            f'font-family:Quicksand;font-weight:700;font-size:38px;line-height:1.15;text-align:center;'
            f'color:#5A4636;white-space:nowrap;padding:12px 26px;border-radius:36px;'
            f'background:rgba(255,246,236,0.90);border:2px solid #E8C382;'
            f'backdrop-filter:blur(12px);box-shadow:0 10px 24px rgba(60,40,30,0.22);z-index:8">{txt}</div>'
        )
    tx, ty = _cv(W, H, *tpos)
    tt = (
        f'<div style="position:absolute;left:{tx:.0f}px;top:{ty:.0f}px;transform:translate(-50%,-50%);'
        f'font-family:Quicksand;font-weight:700;font-size:60px;line-height:1.2;white-space:nowrap;text-align:center;'
        f'color:#5A4636;padding:16px 48px 24px;border-radius:54px;background:rgba(255,233,247,0.93);'
        f'border:2.5px solid #E8C382;backdrop-filter:blur(14px);box-shadow:0 16px 36px rgba(60,40,30,0.24);z-index:9">{titulo_html}</div>'
    )
    return page(
        f'<div class="bg" style="background-image:url(prep/{foto}.jpg);background-position:{pos}"></div>'
        f'<svg style="position:absolute;inset:0;filter:drop-shadow(0 3px 8px rgba(40,25,15,.65));z-index:7" width="1080" height="1350">{svg}</svg>'
        f'{labels}{tt}'
        f'{logo_selo("right:48px;top:40px", 138, glow=True, halo=True)}'
    )


def isto_ou_aquilo_v2(f1, f2, a, b, pergunta_html, p1="center", p2="center"):
    def rot(t, lado):
        return (
            f'<div style="position:absolute;{lado}:0;width:540px;bottom:185px;text-align:center;z-index:8">'
            f'<span style="display:inline-block;font-family:Quicksand;font-weight:700;font-size:44px;'
            f'color:#5A4636;padding:12px 34px;border-radius:40px;background:rgba(255,246,236,0.92);'
            f'border:2px solid #E8C382;backdrop-filter:blur(10px);box-shadow:0 10px 24px rgba(60,40,30,0.22)">{t}</span></div>'
        )
    return page(
        f'<div class="bg" style="right:540px;background-image:url(prep/{f1}.jpg);background-position:{p1}"></div>'
        f'<div class="bg" style="left:540px;background-image:url(prep/{f2}.jpg);background-position:{p2}"></div>'
        f'<div style="position:absolute;left:538px;top:0;bottom:0;width:4px;background:rgba(232,195,130,0.85);z-index:6"></div>'
        f'<div style="position:absolute;left:0;right:0;top:178px;text-align:center;z-index:8">'
        f'<span style="display:inline-block;font-family:Quicksand;font-weight:700;font-size:56px;line-height:1.15;'
        f'color:#5A4636;padding:14px 44px 20px;border-radius:50px;background:rgba(255,246,236,0.93);'
        f'border:2.5px solid #E8C382;backdrop-filter:blur(14px);box-shadow:0 16px 36px rgba(60,40,30,0.24)">{pergunta_html}</span></div>'
        f'<div style="position:absolute;left:50%;top:56%;transform:translate(-50%,-50%);width:142px;height:142px;'
        f'border-radius:50%;background:#FFE9F7;border:3px solid #E8C382;box-shadow:0 12px 28px rgba(60,40,30,0.26);'
        f'display:flex;align-items:center;justify-content:center;font-family:Sacramento;font-size:88px;color:#D9825A;padding-top:10px;z-index:9">ou</div>'
        f'{rot(a, "left")}{rot(b, "right")}'
        f'{logo_selo("right:44px;top:34px", 120, glow=True, halo=True)}'
    )


def cardapio_vidro(foto, sobre, titulo_html, linhas, nota, pos="center 35%", fh=410):
    rows = "".join(
        f'<tr><td style="font-size:33px;padding:13px 0;border-bottom:1.5px solid #EBD3DF;color:#5A4636">{a}</td>'
        f'<td style="text-align:right;font-family:Quicksand;font-weight:700;font-size:33px;padding:13px 0;'
        f'border-bottom:1.5px solid #EBD3DF;color:#D9825A;white-space:nowrap">{b}</td></tr>'
        for a, b in linhas
    )
    return page(
        f'<div class="bg" style="height:{fh+130}px;background-image:url(prep/{foto}.jpg);background-position:{pos}"></div>'
        f'<div class="fade" style="bottom:auto;top:{fh-190}px;height:320px;'
        f'background:linear-gradient(to bottom, rgba(245,230,211,0), rgba(245,230,211,1) 72%)"></div>'
        f'{logo_selo("right:56px;top:44px", 145, glow=True)}'
        f'<div style="position:absolute;left:68px;right:68px;top:{fh-20}px;bottom:145px;'
        f'background:rgba(255,246,236,0.92);backdrop-filter:blur(14px);border-radius:36px;'
        f'border:2.5px solid #E8C382;box-shadow:0 20px 44px rgba(70,45,35,0.18);padding:38px 46px;z-index:8">'
        f'<div class="sobre" style="font-size:23px;color:#D9825A">{sobre}</div>'
        f'<div class="tit" style="font-size:58px;margin:6px 0 18px">{titulo_html}</div>'
        f'<table style="width:100%;border-collapse:collapse">{rows}</table>'
        f'<div style="font-size:28px;color:#857055;margin-top:20px;line-height:1.35">{nota}</div>'
        f'</div>',
        cls="creme",
    )


def prep_foto(rel_path, nome, brilho=1.0, appetite=True):
    im = ImageOps.exif_transpose(Image.open(FOTOS / rel_path)).convert("RGB")
    # Correção sutil de amarelado
    r, g, b = im.split()
    b = b.point(lambda v: min(255, int(v * 1.03)))
    r = r.point(lambda v: int(v * 0.985))
    im = Image.merge("RGB", (r, g, b))
    if brilho != 1.0:
        im = ImageEnhance.Brightness(im).enhance(brilho)
    if appetite:
        im = ImageEnhance.Color(im).enhance(1.09)
        im = ImageEnhance.Contrast(im).enhance(1.13)
        im = im.filter(ImageFilter.UnsharpMask(radius=2.0, percent=75, threshold=2))
    if max(im.size) > 2000:
        im.thumbnail((2000, 2000), Image.LANCZOS)
    if min(im.size) < 1100:
        k = 1100 / min(im.size)
        im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
        im = im.filter(ImageFilter.UnsharpMask(1.8, 55, 2))
    out = PREP / f"{nome}.jpg"
    im.save(out, quality=94)
    return im.size


def bokeh_ouro(nome="j_bokeh_ouro"):
    random.seed(17)
    W, H = 1600, 2000
    a = np.linspace(0, 1, H)[:, None, None]
    top, bot = (72, 46, 35), (148, 98, 68)
    base = (np.array(top)[None, None, :] * (1 - a) + np.array(bot)[None, None, :] * a) * np.ones((H, W, 3))
    im = Image.fromarray(base.astype("uint8"))
    cores = [(238, 200, 120), (242, 176, 140), (255, 245, 235)]
    for blur, cnt, rmin, rmax, alpha in [(40, 35, 90, 200, 70), (14, 35, 40, 110, 120), (5, 22, 14, 40, 170)]:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 255))
        d = ImageDraw.Draw(lay)
        for _ in range(cnt):
            x, y = random.randint(-100, W + 100), random.randint(-100, H + 100)
            r = random.randint(rmin, rmax)
            c = random.choice(cores)
            k = alpha / 255
            d.ellipse((x - r, y - r, x + r, y + r), fill=tuple(int(v * k) for v in c) + (255,))
        lay = lay.filter(ImageFilter.GaussianBlur(blur)).convert("RGB")
        im = ImageChops.screen(im, lay)
    im.save(PREP / f"{nome}.jpg", quality=93)


def bullet(tit, desc):
    return (
        f'<div style="display:flex;align-items:flex-start;gap:18px;margin-bottom:20px">'
        f'<span style="width:14px;height:14px;border-radius:50%;background:#D9825A;margin-top:16px;flex-shrink:0"></span>'
        f'<div style="font-size:36px;line-height:1.38;color:#5A4636"><strong>{tit}</strong> {desc}</div></div>'
    )


def main():
    PREP.mkdir(parents=True, exist_ok=True)
    bokeh_ouro()

    # Preparar todas as fotos selecionadas com appetite appeal
    prep_foto("prdoucao-fotos/photo-2026-10-05-22-55-02_1JS-pv.jpg", "j01_fouet_rosa")
    prep_foto("cookies/vic04264_1TcBL9.jpg", "j02_cookie_partido")
    prep_foto("cookies/vic04233_1DLAcY.jpg", "j02_cookie_mix")
    prep_foto("cookies/vic04226_1aT0qg.jpg", "j02_cookie_closeup")
    prep_foto("cookies/vic04238_1q1duP.jpg", "j03_cookies_grade")
    prep_foto("bolo-cenoura-70g/vic00449_1VukAo.jpg", "j05_bolo_cenoura")
    prep_foto("prdoucao-fotos/photo-2026-10-05-22-47-01_11DB_8.jpg", "j06_fio_massa", brilho=1.06)
    prep_foto("prdoucao-fotos/photo-2026-10-05-22-55-00-1_1n4g9D.jpg", "j06_espatula", brilho=1.05)
    prep_foto("prdoucao-fotos/photo-2026-10-05-22-55-00-3_1R-GIP.jpg", "j06_gotas", brilho=1.05)
    wh_kinder = prep_foto("cookies/vic04256_1e1qdc.jpg", "j07_kinder_aberto")
    prep_foto("cookies/vic04225_1tqZZw.jpg", "j09_pistache")
    prep_foto("cookies/vic04251_1Ezxj4.jpg", "j09_nutella")
    prep_foto("brownies/vic00479_117zBj.jpg", "j10_brownie_embalado")
    prep_foto("brownies/vic00524-1_1nHnjf.jpg", "j10_brownie_forma")
    prep_foto("prdoucao-fotos/photo-2026-10-05-22-55-00-2_1tm2UY.jpg", "j11_massa_forma", brilho=1.05)
    prep_foto("bolo/vic00352_12HZL9.jpg", "j13_naked_inteiro")
    prep_foto("cookies/vic04237_12Wy_1.jpg", "j14_cookies_sp")
    prep_foto("brownies/vic00555_1Blzh1.jpg", "j14_samurai")
    prep_foto("bolo/vic00369_1QF_eq.jpg", "j15_naked_fatia")
    prep_foto("cookies/dsc02204_1ChgA5.jpg", "j17_cookies_grade")

    P = {}

    # 01 · Sex 01/01 · Foto Pura · A mão na massa
    P["01"] = [foto_pura_v2("j01_fouet_rosa", pos="center 40%", logo_pos="right:56px;top:48px")]

    # 02 · Seg 04/01 · Carrossel (4) · O que vai dentro de cada um
    P["02"] = [
        capa_v2(
            "j02_cookie_partido",
            "Cookies Artesanais · 90g",
            'Casquinha crocante<br>e centro <span class="cursiva" style="font-size:102px;color:#F8D080;transform:translateY(10px)">que derrete</span>',
            0, 4, pos="center 25%", h=690, cor="cacau",
        ),
        vidro_card(
            "j02_cookie_mix",
            "O que vai dentro",
            'Sete sabores <span class="cursiva" style="font-size:84px;color:#D9825A">inesquecíveis</span>',
            (
                bullet("Recheados por dentro:", "Brigadeiro ao Leite, Oreo Cream, Nutella, Kinder Bueno, Ovomaltine e Churros.")
                + bullet("Para quem ama pistache:", "Massa amanteigada, gotas de chocolate branco e pistache por cima.")
                + bullet("Feito à mão:", "Sem conservantes artificiais, com manteiga pura e chocolate nobre.")
            ),
            1, 4, pos="center",
        ),
        vidro_card(
            "j02_cookie_closeup",
            "Na medida certa",
            '90g em cada <span class="cursiva" style="font-size:84px;color:#D9825A">unidade</span>',
            (
                bullet("Descanso da massa:", "A massa descansa antes de assar para ganhar textura e sabor marcante.")
                + bullet("Forno na temperatura exata:", "Borda dourada e levemente crocante, com o miolo ainda macio.")
                + bullet("Fornada por fornada:", "Produzidos com carinho na Vila Regente Feijó, em São Paulo.")
            ),
            2, 4, pos="center",
        ),
        cta_v2("Qual sabor você vai abrir primeiro?", 3, 4, sub="Conta nos comentários", nota="Disponível sob consulta de pronta entrega"),
    ]

    # 03 · Qua 06/01 · Estático Vidro · Como pedir o seu
    P["03"] = [
        vidro_card(
            "j03_cookies_grade",
            "Vila Regente Feijó · SP",
            'Encomendas de janeiro <span class="cursiva" style="font-size:84px;color:#D9825A">abertas</span>',
            (
                bullet("Pronta entrega:", "Cookies (90g) e brownies (110g) disponíveis sob consulta.")
                + bullet("Retirada:", "Na Vila Regente Feijó, todos os dias das 9h às 21h.")
                + bullet("Entrega:", "Uber ou 99 com horário combinado (taxa conforme a distância).")
                + bullet("Pagamento:", "Pix (50% no pedido e 50% na entrega, ou integral) ou cartão no link Mercado Pago.")
            ),
            0, 1, pos="center",
        )
    ]

    # 05 · Sex 08/01 · Foto Pura · Para o seu negócio
    P["05"] = [foto_pura_v2("j05_bolo_cenoura", pos="center 45%", logo_pos="right:56px;top:48px")]

    # 06 · Seg 11/01 · Carrossel (4) · A mão na massa
    P["06"] = [
        capa_v2(
            "j06_fio_massa",
            "Bastidores da cozinha",
            'Fornada feita <span class="cursiva" style="font-size:100px;color:#D9825A;transform:translateY(10px)">com calma</span>',
            0, 4, pos="center 35%", h=650, cor="rosa",
        ),
        diario_v2(
            "j06_espatula",
            "na forma",
            "Massa de brownie espalhada à mão na assadeira, bem cremosa, para manter o centro úmido.",
            1, 4, pos="center 40%",
        ),
        diario_v2(
            "j06_gotas",
            "gotas por cima",
            "Mais chocolate nobre salpicado antes de ir ao forno, para derreter na casquinha.",
            2, 4, pos="center 45%",
        ),
        cta_v2("Você raspa a tigela ou espera sair do forno?", 3, 4, sub="Feito à mão, fornada por fornada", nota="Cookies Land Bakery · São Paulo"),
    ]

    # 07 · Qua 13/01 · Estático Anotado · O que vai dentro de cada um
    P["07"] = [
        anotado_v2(
            "j07_kinder_aberto",
            wh_kinder,
            'Kinder Bueno <span class="cursiva" style="font-size:82px;color:#D9825A">90g</span>',
            [
                ("Kinder Bueno<br>por cima", (0.68, 0.24), (0.50, 0.22), (0.31, 0.16)),
                ("recheio cremoso<br>por dentro", (0.24, 0.65), (0.29, 0.56), (0.41, 0.37)),
                ("gotas ao leite<br>e brancas", (0.77, 0.44), (0.77, 0.51), (0.74, 0.58)),
            ],
            tpos=(0.50, 0.85),
            pos="center",
        )
    ]

    # 09 · Sex 15/01 · Estático Isto ou Aquilo · Doce que vira presente
    P["09"] = [
        isto_ou_aquilo_v2(
            "j09_pistache",
            "j09_nutella",
            "Pistache",
            "Nutella",
            'Qual você <span class="cursiva" style="font-size:88px;color:#D9825A;transform:translateY(8px)">presentearia?</span>',
            p1="center 40%",
            p2="center 45%",
        )
    ]

    # 10 · Seg 18/01 · Carrossel (4) · Para o seu negócio
    P["10"] = [
        capa_v2(
            "j10_brownie_embalado",
            "Para o seu negócio",
            'Doce artesanal que<br><span class="cursiva" style="font-size:102px;color:#D9825A;transform:translateY(10px)">gira no balcão</span>',
            0, 4, pos="center 35%", h=670, cor="creme",
        ),
        vidro_card(
            "j10_brownie_forma",
            "Pronto para revenda",
            'Brownies e <span class="cursiva" style="font-size:86px;color:#D9825A">Bolos</span>',
            (
                bullet("Brownie 110g:", "Validade de 20 dias, embalado um a um com etiqueta da marca.")
                + bullet("Bolo de Cenoura 70g:", "Validade de 6 dias, fofinho com brigadeiro ao leite.")
                + bullet("Margem atrativa:", "Qualidade artesanal que fideliza o cliente no primeiro café.")
            ),
            1, 4, pos="center",
        ),
        vidro_card(
            "j_bokeh_ouro",
            "Condições para parceiros",
            'Sem risco para o <span class="cursiva" style="font-size:84px;color:#D9825A">seu ponto</span>',
            (
                bullet("Pedido mínimo:", "A partir de 20 unidades, com expositor em MDF incluso.")
                + bullet("Troca e entrega:", "Troca sem custo e entrega grátis (consulte a sua região).")
                + bullet("Garantia real:", "Se não funcionar no seu ponto, devolvemos o dinheiro da 1ª compra.")
            ),
            2, 4, pos="center", dark_bg=True,
        ),
        cta_v2("Quer levar nossos doces para o seu café ou mercado?", 3, 4, sub="Peça a tabela PJ no WhatsApp", nota="Link direto na bio · Atendimento SP", cls="creme"),
    ]

    # 11 · Qua 20/01 · Foto Pura · A mão na massa
    P["11"] = [foto_pura_v2("j11_massa_forma", pos="center 40%", logo_pos="right:56px;top:48px")]

    # 13 · Sex 22/01 · Estático Vidro · Doce que vira presente
    P["13"] = [
        vidro_card(
            "j13_naked_inteiro",
            "Aniversários e encontros",
            'Naked Cake para <span class="cursiva" style="font-size:84px;color:#D9825A">celebrar</span>',
            (
                bullet("Três tamanhos:", "10 a 15 fatias, 15 a 20 fatias ou 20 a 25 fatias.")
                + bullet("Versões:", "Tradicional ou Premium, com frutas, mais recheio ou brigadeiros.")
                + bullet("Prazo de pedido:", "Encomende com 3 dias de antecedência pelo WhatsApp.")
            ),
            0, 1, pos="center 25%", top_pct="54%",
        )
    ]

    # 14 · Seg 25/01 · Carrossel (3) · Aniversário de São Paulo · A mão na massa
    P["14"] = [
        capa_v2(
            "j14_cookies_sp",
            "473 anos de São Paulo",
            'Da Vila Regente Feijó<br><span class="cursiva" style="font-size:96px;color:#D9825A;transform:translateY(10px)">para a sua mesa</span>',
            0, 3, pos="center 35%", h=670, cor="rosa",
        ),
        diario_v2(
            "j14_samurai",
            "cozinha em SP",
            "Cada fornada é preparada à mão pela Ju — sempre com o Samurai fiscalizando de perto.",
            1, 3, pos="center 20%",
        ),
        cta_v2("Parabéns, São Paulo! Qual bairro recebe nossas caixinhas por aí?", 2, 3, sub="Conta nos comentários", nota="Retiradas na Vila Regente Feijó · Entregas em SP"),
    ]

    # 15 · Qua 27/01 · Foto Pura · O que vai dentro de cada um
    P["15"] = [foto_pura_v2("j15_naked_fatia", pos="center 40%", logo_pos="right:56px;top:48px", halo=True)]

    # 17 · Sex 29/01 · Estático Cardápio Vidro · Como pedir o seu
    P["17"] = [
        cardapio_vidro(
            "j17_cookies_grade",
            "Cardápio e prazos",
            'Valores para <span class="cursiva" style="font-size:78px;color:#D9825A">fevereiro</span>',
            [
                ("Cookies 90g (7 sabores)", "R$ 10 a R$ 16"),
                ("Brownies 110g (8 sabores)", "R$ 10 a R$ 16"),
                ("Bolo de Cenoura 70g", "R$ 6"),
                ("Pão de Mel · Bombom Brownie", "R$ 17 · R$ 18"),
                ("Docinhos (un) · Bombom Morango", "R$ 5,60/6,60 · R$ 14"),
                ("Naked Cake (10 a 25 fatias)", "R$ 100 / 145 / 200"),
                ("Naked Cake Premium", "R$ 145 / 180 / 240"),
            ],
            "Prazos: pronta entrega (cookies/brownies), docinhos 2d, bolos 3d, lembrancinhas 4d (sem tag) ou 10d (com tag).",
            pos="center 35%",
            fh=400,
        )
    ]

    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True, exist_ok=True)

    feitos = {}
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        pg = browser.new_page(viewport={"width": 1080, "height": 1350})
        for post_id, slides in P.items():
            arqs = []
            for idx, html in enumerate(slides, 1):
                tmp = KIT / "_tmp_jan27.html"
                tmp.write_text(html, encoding="utf-8")
                pg.goto(tmp.as_uri())
                pg.wait_for_timeout(350)
                if len(slides) == 1:
                    fname = f"{post_id}.jpg"
                else:
                    fname = f"{post_id}_{idx}.jpg"
                dest = OUT / fname
                pg.screenshot(path=str(dest), type="jpeg", quality=92)
                arqs.append(dest.name)
            feitos[post_id] = arqs
        browser.close()

    tmp = KIT / "_tmp_jan27.html"
    if tmp.exists():
        tmp.unlink()
    print("Renderizados:", feitos)


if __name__ == "__main__":
    main()
