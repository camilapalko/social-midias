"""Cookies Land Bakery · Sistema Visual v2 (17 Modelos de Caixa Flutuante + Foto Inteira).

Implementa os 16 modelos oficiais do guia "Novos modelos de post" + Modelo 0 (Foto Pura),
já incorporando as 6 melhorias aprovadas:
  1. Logo adaptativo automático (branco em canto escuro / cacau em canto claro).
  2. Sem logo duplicado no modelo 16 (Fechamento).
  3. Vidro escuro com base quente de cacau translúcido (rgba(58,38,26,0.56) + blur) para contraste 100%.
  4. Pílula com letra + nome curto (ex: "A · Recheado") no modelo 5 (Pergunta A/B/C).
  5. Helper seguro para cursiva Sacramento sem maiúscula acidental no meio da frase.
  6. Posicionamento flexível da caixa (baixo ou topo, respeitando zona segura 1:1 nas capas) + Foto Pura.

Dimensões oficiais: 1080x1350 JPEG. Fotos lidas de _kit/prep/<nome>.jpg.
"""
import pathlib
from PIL import Image

ROOT = pathlib.Path(__file__).parent
PREP = ROOT / "prep"

CSS_V2 = """
@font-face{font-family:Quicksand;font-weight:500;src:url(quicksand-latin-500-normal.woff2)}
@font-face{font-family:Quicksand;font-weight:600;src:url(quicksand-latin-600-normal.woff2)}
@font-face{font-family:Quicksand;font-weight:700;src:url(quicksand-latin-700-normal.woff2)}
@font-face{font-family:Nunito;font-weight:400;src:url(nunito-latin-400-normal.woff2)}
@font-face{font-family:Nunito;font-weight:600;src:url(nunito-latin-600-normal.woff2)}
@font-face{font-family:Nunito;font-weight:700;src:url(nunito-latin-700-normal.woff2)}
@font-face{font-family:Sacramento;font-weight:400;src:url(sacramento-latin-400-normal.woff2)}

*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;overflow:hidden;background:#3A261A}
body{font-family:Nunito,sans-serif;position:relative;-webkit-font-smoothing:antialiased}

.bg{position:absolute;inset:0;background-size:cover;background-position:center;background-repeat:no-repeat}

/* 3 acabamentos oficiais de caixa flutuante */
.box{
  position:absolute;
  border-radius:30px;
  padding:38px 44px;
  z-index:10;
}
.box.vidro{
  background:rgba(58, 38, 26, 0.56);
  backdrop-filter:blur(20px);
  -webkit-backdrop-filter:blur(20px);
  border:1px solid rgba(255, 248, 240, 0.20);
  box-shadow:0 18px 42px rgba(28, 16, 10, 0.26);
  color:#FFF9F4;
}
.box.rosa{
  background:rgba(246, 224, 235, 0.88);
  backdrop-filter:blur(18px);
  -webkit-backdrop-filter:blur(18px);
  border:1px solid rgba(255, 255, 255, 0.55);
  box-shadow:0 16px 38px rgba(48, 30, 20, 0.18);
  color:#4D392C;
}
.box.creme{
  background:rgba(245, 232, 214, 0.90);
  backdrop-filter:blur(18px);
  -webkit-backdrop-filter:blur(18px);
  border:1px solid rgba(255, 255, 255, 0.55);
  box-shadow:0 16px 38px rgba(48, 30, 20, 0.18);
  color:#4D392C;
}

.sobre{
  font-family:Quicksand,sans-serif;
  font-weight:700;
  font-size:23px;
  letter-spacing:0.16em;
  text-transform:uppercase;
  margin-bottom:10px;
}
.box.vidro .sobre{color:rgba(255, 240, 224, 0.86)}
.box.rosa .sobre, .box.creme .sobre{color:#846957}

.tit{
  font-family:Quicksand,sans-serif;
  font-weight:600;
  font-size:56px;
  line-height:1.10;
  letter-spacing:-0.01em;
}
.box.vidro .tit{color:#FFF9F4}
.box.rosa .tit, .box.creme .tit{color:#4D392C}

.sub{
  font-family:Nunito,sans-serif;
  font-weight:400;
  font-size:33px;
  line-height:1.34;
  margin-top:12px;
}
.box.vidro .sub{color:rgba(255, 246, 238, 0.90)}
.box.rosa .sub, .box.creme .sub{color:#654F40}

.cursiva{
  font-family:Sacramento,cursive;
  font-weight:400;
  font-size:1.38em;
  line-height:0.82;
  display:inline-block;
  padding:0 10px 0 2px;
}

.dots{
  position:absolute;
  left:82px;
  bottom:42px;
  display:flex;
  align-items:center;
  gap:10px;
  z-index:20;
}
.dots i{
  display:block;
  width:11px;
  height:11px;
  border-radius:6px;
  background:rgba(255, 248, 242, 0.45);
  box-shadow:0 1px 4px rgba(0,0,0,0.25);
}
.dots i.on{
  width:34px;
  background:#FFF9F4;
}
"""


def _page(body: str) -> str:
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS_V2}</style></head><body>{body}</body></html>'


def cursiva(texto: str) -> str:
    """Envolve uma palavra/trecho curto em Sacramento com proporção equilibrada."""
    return f'<span class="cursiva">{texto}</span>'


def _corner_luminance(foto: str, corner: str = "tr") -> float:
    """Mede a luminosidade média (0..255) do canto onde o logo será aplicado."""
    p = PREP / f"{foto}.jpg"
    if not p.exists():
        return 100.0
    try:
        im = Image.open(p).convert("L")
        w, h = im.size
        if corner == "tr":
            crop = im.crop((int(w * 0.74), int(h * 0.02), int(w * 0.97), int(h * 0.16)))
        elif corner == "tl":
            crop = im.crop((int(w * 0.03), int(h * 0.02), int(w * 0.26), int(h * 0.16)))
        elif corner == "br":
            crop = im.crop((int(w * 0.74), int(h * 0.84), int(w * 0.97), int(h * 0.98)))
        else:
            crop = im.crop((int(w * 0.03), int(h * 0.84), int(w * 0.26), int(h * 0.98)))
        px = list(crop.getdata())
        return sum(px) / max(len(px), 1)
    except Exception:
        return 100.0


def logo_adaptativo(foto: str, corner: str = "tr", modo: str = "auto") -> str:
    """Melhoria #1: escolhe logo branco (fundo escuro) ou logo cacau (fundo claro) automaticamente."""
    lum = _corner_luminance(foto, corner) if modo == "auto" else (210.0 if modo == "escuro" else 80.0)
    pos_map = {
        "tr": "right:48px;top:44px",
        "tl": "left:48px;top:44px",
        "br": "right:48px;bottom:38px",
        "bl": "left:48px;bottom:38px",
    }
    pos_css = pos_map.get(corner, pos_map["tr"])
    if lum > 162:
        # Fundo claro -> logo cacau escuro original com halo suave claro
        flt = "brightness(0.72) contrast(1.15) drop-shadow(0 1px 8px rgba(255,255,255,0.75))"
        op = "0.90"
    else:
        # Fundo médio/escuro -> logo branco nítido
        flt = "brightness(0) invert(1) drop-shadow(0 2px 10px rgba(30,18,10,0.45))"
        op = "0.92"
    return f'<img src="prep/logo-t.png" style="position:absolute;{pos_css};width:132px;opacity:{op};filter:{flt};z-index:20">'


def _dots(i: int, n: int) -> str:
    if n <= 1:
        return ""
    items = "".join(f'<i class="{"on" if k == i else ""}"></i>' for k in range(n))
    return f'<div class="dots">{items}</div>'


def _box_pos(lado: str = "baixo", capa: bool = False, max_w: int = 790) -> str:
    """Melhoria #6: posiciona a caixa embaixo ou no topo respeitando a zona segura 1:1 nas capas."""
    if lado == "topo":
        top_px = 138 if capa else 110
        return f"left:72px;top:{top_px}px;max-width:{max_w}px"
    bot_px = 138 if capa else 104
    return f"left:72px;bottom:{bot_px}px;max-width:{max_w}px"


# ==============================================================================
# OS 17 MODELOS OFICIAIS
# ==============================================================================

def foto_pura(foto: str, pos: str = "center", corner: str = "tr", i: int = 0, n: int = 1) -> str:
    """0 · Foto Pura: 100% fotografia real com logo adaptativo discreto, para respiro orgânico do feed."""
    return _page(f'''
      <div class="bg" style="background-image:url(prep/{foto}.jpg);background-position:{pos}"></div>
      {logo_adaptativo(foto, corner=corner)}
      {_dots(i, n)}
    ''')


def capa_impacto(foto: str, titulo: str, sub: str = "Arrasta para ver", selo_cursivo: str = "",
                 caixa: str = "vidro", lado: str = "baixo", i: int = 0, n: int = 1, pos: str = "center") -> str:
    """1 · Capa de impacto: título curto sobre a foto inteira.
    Melhoria #5: se `selo_cursivo` for passado (ex: 'olha'), garante minúscula suave na palavra seguinte
    ou exibe de forma harmônica sem erro de capitalização no meio da frase.
    """
    tit_final = titulo
    if selo_cursivo:
        # Se a primeira palavra não for nome próprio (ex: 'Por' -> 'por'), ajusta suavemente
        palavras = titulo.split(" ", 1)
        primeira = palavras[0]
        if len(primeira) > 1 and primeira[0].isupper() and primeira[1:].islower() and primeira.lower() in {
            "por", "como", "um", "uma", "o", "a", "os", "as", "de", "do", "da", "nosso", "nossa", "para", "esse", "essa"
        }:
            tit_final = primeira.lower() + (" " + palavras[1] if len(palavras) > 1 else "")
        tit_final = f'{cursiva(selo_cursivo)}{tit_final}'

    sub_html = f'<div class="sub" style="font-size:31px">{sub}</div>' if sub else ""
    return _page(f'''
      <div class="bg" style="background-image:url(prep/{foto}.jpg);background-position:{pos}"></div>
      {logo_adaptativo(foto, "tr")}
      <div class="box {caixa}" style="{_box_pos(lado, capa=True, max_w=810)}">
        <div class="tit" style="font-size:60px">{tit_final}</div>
        {sub_html}
      </div>
      {_dots(i, n)}
    ''')


def etapas(foto: str, passo: int, total_passos: int, titulo: str, texto: str,
           i: int = 0, n: int = 1, caixa: str = "rosa", lado: str = "baixo", pos: str = "center") -> str:
    """2 · Etapas: processo em passos ('1 DE 3', '2 DE 3', '3 DE 3')."""
    return _page(f'''
      <div class="bg" style="background-image:url(prep/{foto}.jpg);background-position:{pos}"></div>
      {logo_adaptativo(foto, "tr")}
      <div class="box {caixa}" style="{_box_pos(lado, max_w=790)};width:780px">
        <div class="sobre">{passo} DE {total_passos}</div>
        <div class="tit" style="font-size:54px">{titulo}</div>
        <div class="sub">{texto}</div>
      </div>
      {_dots(i, n)}
    ''')


def editorial(foto: str, frase_html: str, caixa: str = "creme", lado: str = "topo",
              i: int = 0, n: int = 1, pos: str = "center") -> str:
    """3 · Editorial: frase curta e o doce, para dar respiro ao feed. Aceita `cursiva('só')` na frase."""
    return _page(f'''
      <div class="bg" style="background-image:url(prep/{foto}.jpg);background-position:{pos}"></div>
      {logo_adaptativo(foto, "tr")}
      <div class="box {caixa}" style="{_box_pos(lado, capa=(i == 0), max_w=680)}">
        <div class="tit" style="font-size:56px;font-weight:500;line-height:1.16">{frase_html}</div>
      </div>
      {_dots(i, n)}
    ''')


def colecao(itens: list, i: int = 0, n: int = 1) -> str:
    """4 · Coleção: 4 ou 6 produtos juntos, cada um com o nome.
    itens: [(foto, nome_produto, pos_opcional), ...] (4 ou 6 itens).
    """
    qtd = len(itens)
    rows = 3 if qtd >= 6 else 2
    cells = []
    for idx, item in enumerate(itens[:6]):
        ft = item[0]
        nome = item[1]
        ps = item[2] if len(item) > 2 else "center"
        cells.append(f'''
          <div style="position:relative;overflow:hidden;background:#3A261A">
            <div class="bg" style="background-image:url(prep/{ft}.jpg);background-position:{ps}"></div>
            <div style="position:absolute;left:24px;bottom:24px;padding:10px 26px;border-radius:30px;
                        background:rgba(58,38,26,0.58);backdrop-filter:blur(14px);
                        border:1px solid rgba(255,248,240,0.20);font-family:Quicksand;font-weight:600;
                        font-size:27px;color:#FFF9F4">{nome}</div>
          </div>
        ''')
    foto_top_right = itens[1][0] if len(itens) > 1 else itens[0][0]
    return _page(f'''
      <div style="position:absolute;inset:0;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat({rows},1fr);gap:5px;background:#FFF9F4">
        {"".join(cells)}
      </div>
      {logo_adaptativo(foto_top_right, "tr")}
      {_dots(i, n)}
    ''')


def pergunta_opcoes(opcoes: list, pergunta: str = "Qual destes é a sua cara?",
                    sobre: str = "RESPONDE NOS COMENTÁRIOS", caixa: str = "vidro",
                    i: int = 0, n: int = 1) -> str:
    """5 · Pergunta com opções (A, B ou C).
    Melhoria #4: exibe letra + nome curto opcional na pílula do topo ('A · Recheado') para identificação imediata!
    opcoes: [(foto, rotulo_curto_opcional, pos_opcional), ...] (3 itens).
    """
    letras = ["A", "B", "C"]
    cols_html = []
    for idx, op in enumerate(opcoes[:3]):
        ft = op[0]
        rot = op[1] if len(op) > 1 else ""
        ps = op[2] if len(op) > 2 else "center"
        lt = letras[idx]
        if rot:
            badge = (f'<div style="position:absolute;left:20px;top:38px;display:inline-flex;align-items:center;gap:10px;'
                     f'padding:10px 20px;border-radius:40px;background:rgba(246,224,235,0.92);backdrop-filter:blur(12px);'
                     f'box-shadow:0 6px 18px rgba(35,20,12,0.20)">'
                     f'<span style="font-family:Quicksand;font-weight:700;font-size:28px;color:#4D392C">{lt}</span>'
                     f'<span style="font-size:23px;font-weight:600;color:#6E5544">&middot; {rot}</span></div>')
        else:
            badge = (f'<div style="position:absolute;left:24px;top:38px;width:68px;height:68px;border-radius:50%;'
                     f'background:rgba(246,224,235,0.92);display:flex;align-items:center;justify-content:center;'
                     f'font-family:Quicksand;font-weight:700;font-size:32px;color:#4D392C">{lt}</div>')
        cols_html.append(f'''
          <div style="position:relative;overflow:hidden">
            <div class="bg" style="background-image:url(prep/{ft}.jpg);background-position:{ps}"></div>
            {badge}
          </div>
        ''')
    return _page(f'''
      <div style="position:absolute;inset:0;display:grid;grid-template-columns:1fr 1fr 1fr;gap:5px;background:#FFF9F4">
        {"".join(cols_html)}
      </div>
      <div class="box {caixa}" style="left:72px;bottom:138px;width:780px">
        <div class="sobre">{sobre}</div>
        <div class="tit" style="font-size:58px">{pergunta}</div>
      </div>
      {_dots(i, n)}
    ''')


def recado_ju(foto: str, frase: str, sobre: str = "UM RECADO DA JU", assinatura: str = "Ju",
              caixa: str = "creme", lado: str = "baixo", i: int = 0, n: int = 1, pos: str = "center") -> str:
    """6 · Recado da Ju: frase assinada pela Ju, para datas e agradecimentos."""
    return _page(f'''
      <div class="bg" style="background-image:url(prep/{foto}.jpg);background-position:{pos}"></div>
      {logo_adaptativo(foto, "tr")}
      <div class="box {caixa}" style="{_box_pos(lado, capa=(i == 0), max_w=810)};width:800px">
        <div class="sobre">{sobre}</div>
        <div class="tit" style="font-size:48px;font-weight:500;line-height:1.20">{frase}</div>
        <div style="font-family:Sacramento,cursive;font-size:86px;line-height:0.9;margin-top:14px;opacity:0.92">{assinatura}</div>
      </div>
      {_dots(i, n)}
    ''')


def ficha_empresas(foto: str, produto: str, linha1: str, linha2: str = "",
                   sobre: str = "PARA O SEU NEGÓCIO", caixa: str = "vidro",
                   lado: str = "baixo", i: int = 0, n: int = 1, pos: str = "center") -> str:
    """7 · Ficha para empresas: produto B2B com duas informações principais."""
    l2 = f'<div style="font-family:Quicksand;font-weight:600;font-size:35px;margin-top:4px;opacity:0.92">{linha2}</div>' if linha2 else ""
    return _page(f'''
      <div class="bg" style="background-image:url(prep/{foto}.jpg);background-position:{pos}"></div>
      {logo_adaptativo(foto, "tr")}
      <div class="box {caixa}" style="{_box_pos(lado, capa=(i == 0), max_w=640)};min-width:540px">
        <div class="sobre">{sobre}</div>
        <div class="tit" style="font-size:56px">{produto}</div>
        <div style="font-family:Quicksand;font-weight:600;font-size:35px;margin-top:14px;opacity:0.94">{linha1}</div>
        {l2}
      </div>
      {_dots(i, n)}
    ''')


def aviso(foto: str, titulo: str, linhas: list, sobre: str = "COMO PEDIR",
          caixa: str = "rosa", lado: str = "baixo", i: int = 0, n: int = 1, pos: str = "center") -> str:
    """8 · Aviso: prazos, encomendas abertas e feriados. linhas: [(item, valor), ...]."""
    rows = "".join(
        f'<div style="display:flex;justify-content:space-between;align-items:baseline;gap:36px;padding:7px 0;font-size:33px">'
        f'<span>{a}</span><span style="font-family:Quicksand;font-weight:700;white-space:nowrap">{b}</span></div>'
        for a, b in linhas
    )
    return _page(f'''
      <div class="bg" style="background-image:url(prep/{foto}.jpg);background-position:{pos}"></div>
      {logo_adaptativo(foto, "tr")}
      <div class="box {caixa}" style="{_box_pos(lado, capa=(i == 0), max_w=660)};min-width:590px">
        <div class="sobre">{sobre}</div>
        <div class="tit" style="font-size:54px;margin-bottom:16px">{titulo}</div>
        {rows}
      </div>
      {_dots(i, n)}
    ''')


def depoimento(foto: str, mensagem: str, cliente: str, caixa: str = "vidro",
               lado: str = "baixo", i: int = 0, n: int = 1, pos: str = "center") -> str:
    """9 · Depoimento: mensagem curta e real de cliente."""
    return _page(f'''
      <div class="bg" style="background-image:url(prep/{foto}.jpg);background-position:{pos}"></div>
      {logo_adaptativo(foto, "tr")}
      <div class="box {caixa}" style="{_box_pos(lado, capa=(i == 0), max_w=820)};width:800px">
        <div style="font-size:38px;line-height:1.34;font-weight:400">&ldquo;{mensagem}&rdquo;</div>
        <div style="font-family:Quicksand;font-weight:700;font-size:29px;margin-top:16px">{cliente}</div>
      </div>
      {_dots(i, n)}
    ''')


def de_perto(foto: str, titulo: str, sub: str, foco: tuple = (0.47, 0.28),
             lupa_pos: tuple = (0.73, 0.27), zoom: float = 2.1,
             caixa: str = "creme", i: int = 0, n: int = 1, pos: str = "center") -> str:
    """10 · De perto: círculo lupa que amplia o recheio + ponteiro."""
    fx, fy = int(foco[0] * 1080), int(foco[1] * 1350)
    lx, ly = int(lupa_pos[0] * 1080), int(lupa_pos[1] * 1350)
    R = 185
    bg_x = 50 + (foco[0] - 0.5) * 100
    bg_y = 50 + (foco[1] - 0.5) * 100
    return _page(f'''
      <div class="bg" style="background-image:url(prep/{foto}.jpg);background-position:{pos}"></div>
      {logo_adaptativo(foto, "tr")}
      <svg style="position:absolute;inset:0;z-index:8" width="1080" height="1350">
        <line x1="{fx}" y1="{fy}" x2="{lx}" y2="{ly}" stroke="rgba(255,250,245,0.85)" stroke-width="3"/>
        <circle cx="{fx}" cy="{fy}" r="14" fill="rgba(255,250,245,0.35)" stroke="#FFF9F4" stroke-width="3"/>
        <circle cx="{fx}" cy="{fy}" r="5" fill="#FFF9F4"/>
      </svg>
      <div style="position:absolute;left:{lx - R}px;top:{ly - R}px;width:{R*2}px;height:{R*2}px;border-radius:50%;
                  border:6px solid #FFF9F4;box-shadow:0 18px 40px rgba(30,18,10,0.32);
                  background-image:url(prep/{foto}.jpg);background-size:{int(zoom*100)}%;
                  background-position:{bg_x:.1f}% {bg_y:.1f}%;z-index:9"></div>
      <div class="box {caixa}" style="{_box_pos('baixo', max_w=720)}">
        <div class="tit" style="font-size:50px">{titulo}</div>
        <div class="sub">{sub}</div>
      </div>
      {_dots(i, n)}
    ''')


def dupla(f1: str, f2: str, rot1: str, rot2: str, pergunta: str = "Qual você pede?",
          sub: str = "Responde nos comentários", caixa: str = "vidro",
          p1: str = "center", p2: str = "center", i: int = 0, n: int = 1) -> str:
    """11 · Dupla: duas fotos lado a lado (isto ou aquilo)."""
    pill = lambda t: (f'<div style="position:absolute;left:50%;top:175px;transform:translateX(-50%);'
                      f'padding:10px 32px;border-radius:40px;background:rgba(246,224,235,0.92);'
                      f'backdrop-filter:blur(12px);font-family:Quicksand;font-weight:700;font-size:30px;'
                      f'color:#4D392C;white-space:nowrap;box-shadow:0 8px 20px rgba(35,20,12,0.16)">{t}</div>')
    return _page(f'''
      <div style="position:absolute;inset:0;display:grid;grid-template-columns:1fr 1fr;gap:4px;background:#FFF9F4">
        <div style="position:relative;overflow:hidden">
          <div class="bg" style="background-image:url(prep/{f1}.jpg);background-position:{p1}"></div>
          {pill(rot1)}
        </div>
        <div style="position:relative;overflow:hidden">
          <div class="bg" style="background-image:url(prep/{f2}.jpg);background-position:{p2}"></div>
          {pill(rot2)}
        </div>
      </div>
      {logo_adaptativo(f2, "tr")}
      <div class="box {caixa}" style="left:50%;bottom:138px;transform:translateX(-50%);min-width:520px;text-align:center">
        <div class="tit" style="font-size:56px">{pergunta}</div>
        <div class="sub" style="font-size:31px">{sub}</div>
      </div>
      {_dots(i, n)}
    ''')


def etiquetas(foto: str, titulo: str, tags: list, caixa: str = "vidro",
              i: int = 0, n: int = 1, pos: str = "center") -> str:
    """12 · Etiquetas: mostra onde vai cada coisa (recheio por dentro, gotas por fora).
    tags: [(texto, x_frac, y_frac), ...] onde (x_frac, y_frac) é a posição do ponto luminoso.
    """
    pins = []
    for txt, xf, yf in tags:
        px, py = int(xf * 1080), int(yf * 1350)
        pins.append(f'''
          <div style="position:absolute;left:{px}px;top:{py}px;transform:translateY(-50%);display:flex;align-items:center;gap:14px;z-index:12">
            <span style="width:18px;height:18px;border-radius:50%;background:#FFF9F4;box-shadow:0 0 0 6px rgba(255,249,244,0.32)"></span>
            <span style="padding:10px 26px;border-radius:30px;background:rgba(246,224,235,0.92);backdrop-filter:blur(12px);
                         font-family:Nunito;font-weight:600;font-size:29px;color:#4D392C;box-shadow:0 8px 20px rgba(35,20,12,0.18)">{txt}</span>
          </div>
        ''')
    return _page(f'''
      <div class="bg" style="background-image:url(prep/{foto}.jpg);background-position:{pos}"></div>
      {logo_adaptativo(foto, "tr")}
      {"".join(pins)}
      <div class="box {caixa}" style="{_box_pos('baixo', capa=(i == 0), max_w=740)};padding:28px 40px">
        <div class="tit" style="font-size:50px">{titulo}</div>
      </div>
      {_dots(i, n)}
    ''')


def numero(foto: str, num_grande: str, texto: str, caixa: str = "vidro",
           lado: str = "baixo", i: int = 0, n: int = 1, pos: str = "center") -> str:
    """13 · Número: um número grande (peso, validade ou prazo)."""
    return _page(f'''
      <div class="bg" style="background-image:url(prep/{foto}.jpg);background-position:{pos}"></div>
      {logo_adaptativo(foto, "tr")}
      <div class="box {caixa}" style="{_box_pos(lado, max_w=680)};min-width:560px">
        <div style="font-family:Quicksand;font-weight:700;font-size:108px;line-height:0.95;letter-spacing:-0.02em">{num_grande}</div>
        <div class="sub" style="margin-top:14px;font-size:34px">{texto}</div>
      </div>
      {_dots(i, n)}
    ''')


def lista_curta(foto: str, sobre: str, titulo: str, itens: list,
                caixa: str = "creme", lado: str = "baixo", i: int = 0, n: int = 1, pos: str = "center") -> str:
    """14 · Lista curta: até três itens numerados."""
    num_col = "#F8D080" if caixa == "vidro" else "#9E7E67"
    lis = "".join(
        f'<div style="display:flex;align-items:baseline;gap:18px;margin-top:12px;font-size:34px">'
        f'<span style="font-family:Quicksand;font-weight:700;color:{num_col}">{idx}</span>'
        f'<span>{txt}</span></div>'
        for idx, txt in enumerate(itens[:3], 1)
    )
    return _page(f'''
      <div class="bg" style="background-image:url(prep/{foto}.jpg);background-position:{pos}"></div>
      {logo_adaptativo(foto, "tr")}
      <div class="box {caixa}" style="{_box_pos(lado, max_w=800)};min-width:680px">
        {f'<div class="sobre">{sobre}</div>' if sobre else ''}
        <div class="tit" style="font-size:52px;margin-bottom:8px">{titulo}</div>
        {lis}
      </div>
      {_dots(i, n)}
    ''')


def mosaico(f_grande: str, f_peq1: str, f_peq2: str,
            titulo: str = "Fornada da semana", sub: str = "Encomendas pelo WhatsApp",
            caixa: str = "rosa", i: int = 0, n: int = 1,
            pg: str = "center", p1: str = "center", p2: str = "center") -> str:
    """15 · Mosaico: uma foto grande à esquerda e duas pequenas empilhadas à direita."""
    return _page(f'''
      <div style="position:absolute;inset:0;display:grid;grid-template-columns:1.52fr 1fr;gap:5px;background:#FFF9F4">
        <div style="position:relative;overflow:hidden">
          <div class="bg" style="background-image:url(prep/{f_grande}.jpg);background-position:{pg}"></div>
        </div>
        <div style="display:grid;grid-template-rows:1fr 1fr;gap:5px">
          <div style="position:relative;overflow:hidden">
            <div class="bg" style="background-image:url(prep/{f_peq1}.jpg);background-position:{p1}"></div>
          </div>
          <div style="position:relative;overflow:hidden">
            <div class="bg" style="background-image:url(prep/{f_peq2}.jpg);background-position:{p2}"></div>
          </div>
        </div>
      </div>
      {logo_adaptativo(f_peq1, "tr")}
      <div class="box {caixa}" style="left:60px;bottom:104px;max-width:560px">
        <div class="tit" style="font-size:50px">{titulo}</div>
        <div class="sub" style="font-size:31px">{sub}</div>
      </div>
      {_dots(i, n)}
    ''')


def fechamento(foto: str, frase: str = "Feito à mão, fornada<br>por fornada",
               sub: str = "Salva para pedir depois", caixa: str = "creme",
               i: int = 0, n: int = 1, pos: str = "center") -> str:
    """16 · Fechamento: último slide do carrossel.
    Melhoria #2: SEM logo duplicado no canto superior direito — apenas o logo centralizado dentro da caixa!
    """
    logo_flt = "brightness(0) invert(1)" if caixa == "vidro" else "none"
    return _page(f'''
      <div class="bg" style="background-image:url(prep/{foto}.jpg);background-position:{pos}"></div>
      <div class="box {caixa}" style="left:165px;right:165px;top:50%;transform:translateY(-50%);padding:64px 56px;text-align:center">
        <img src="prep/logo-t.png" style="width:175px;opacity:0.88;filter:{logo_flt};margin:0 auto 28px;display:block">
        <div class="tit" style="font-size:52px;line-height:1.14">{frase}</div>
        <div class="sub" style="margin-top:18px;font-size:32px">{sub}</div>
      </div>
      {_dots(i, n)}
    ''')


def render_v2(posts: dict, saida: str = "out_v2", qualidade: int = 93) -> dict:
    """Renderiza dicionário {'01': [html1, html2, ...], '02': [html1]} em 1080x1350 JPEG via Playwright."""
    from playwright.sync_api import sync_playwright
    out = pathlib.Path(saida)
    out.mkdir(parents=True, exist_ok=True)
    feitos = {}
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350})
        for nome, slides in posts.items():
            arqs = []
            for k, html in enumerate(slides, 1):
                tmp = ROOT / "_tmp_v2.html"
                tmp.write_text(html, encoding="utf-8")
                pg.goto(tmp.as_uri())
                pg.wait_for_timeout(260)
                fname = f"{nome}.jpg" if len(slides) == 1 else f"{nome}_{k}.jpg"
                f = out / fname
                pg.screenshot(path=str(f), type="jpeg", quality=qualidade)
                arqs.append(f)
            feitos[nome] = arqs
        b.close()
    return feitos
