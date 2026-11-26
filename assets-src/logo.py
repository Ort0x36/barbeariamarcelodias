"""Redesenha em vetor o selo da Barbearia Marcelo Dias e grava assets-src/marca.svg.
Uso: python3 assets-src/logo.py   (rodar dentro de site/; precisa de fontTools)
As letras do selo viram contorno (path) a partir da Montserrat Bold (OFL, em fontes/),
então o logo não depende de fonte instalada."""
import math, pathlib
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = pathlib.Path(__file__).resolve().parent
NAVY, RED, INK = "#15173a", "#ca1f29", "#0d0d0f"
CX, CY = 100, 100

font = TTFont(HERE / "fontes" / "Montserrat-700.ttf")
gs, cmap, hmtx = font.getGlyphSet(), font.getBestCmap(), font["hmtx"]
UPM = font["head"].unitsPerEm


def arco(texto, raio, tam, graus, embaixo=False):
    """Escreve `texto` num arco de `graus`, centrado no topo (ou embaixo), com as letras em pé."""
    k = tam / UPM
    adv = [hmtx[cmap[ord(c)]][0] * k for c in texto]
    larg = sum(adv)
    total = math.radians(graus) * raio
    extra = (total - larg) / (len(texto) - 1)
    pos, out = 0.0, []
    for c, a in zip(texto, adv):
        meio = pos + a / 2
        pos += a + extra
        if c == " ":
            continue
        if not embaixo:
            th = -90 - graus / 2 + math.degrees(meio / raio)
            rot = math.radians(th + 90); oy = -raio
        else:
            th = 90 + graus / 2 - math.degrees(meio / raio)
            rot = math.radians(th - 90); oy = raio
        cs, sn = math.cos(rot), math.sin(rot)
        # glifo: x de -a/2 a a/2, y da fonte para cima; depois gira e posiciona
        # ponto (u,v) na fonte -> local (u*k - a/2, oy - v*k) -> girado -> + centro
        bx, by = -a / 2, oy
        # fontTools: (xx, xy, yx, yy, dx, dy) aplica x' = xx*x + yx*y + dx ; y' = xy*x + yy*y + dy
        t = (k * cs, k * sn, k * sn, -k * cs, CX + bx * cs - by * sn, CY + bx * sn + by * cs)
        pen = SVGPathPen(gs)
        gs[cmap[ord(c)]].draw(TransformPen(pen, t))
        out.append(pen.getCommands())
    return " ".join(out)


def estrela(x, y, r):
    i = r * 0.28
    return (f"M{x} {y-r}L{x+i} {y-i}L{x+r} {y}L{x+i} {y+i}L{x} {y+r}"
            f"L{x-i} {y+i}L{x-r} {y}L{x-i} {y-i}Z")


def arco_circ(cx, cy, r, a0, a1):
    p = lambda a: (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
    (x0, y0), (x1, y1) = p(a0), p(a1)
    grande = 1 if (a1 - a0) % 360 > 180 else 0
    return f"M{x0:.2f} {y0:.2f}A{r} {r} 0 {grande} 1 {x1:.2f} {y1:.2f}"


# Figura central: homem de perfil com topete e barba, tesoura aberta cortando o círculo.
# Desenhada em "coordenadas da foto" (o recorte ampliado do logo original) e encaixada com FIG_T.
FIG_T = "matrix(.1324 0 0 .1324 60.28 53.66)"
HOMEM = (
    # cabelo: nuca, topo e topete com a ponta para a frente; desce pela costeleta até a orelha
    '<path fill="{ink}" d="M196 368C178 346 162 306 166 262C170 222 200 196 246 190C282 186 318 192 352 184'
    'C347 196 350 206 362 214C366 226 362 236 352 240C330 236 300 236 278 244C258 252 248 272 246 298'
    'C246 322 248 342 252 356L236 360C236 342 230 326 216 320C204 318 196 332 200 350z"/>'
    # orelha
    '<path fill="none" stroke="{ink}" stroke-width="7" stroke-linecap="round" d="M232 330C220 328 214 340 220 352C224 360 232 362 238 358"/>'
    # olho/sobrancelha
    '<path fill="{ink}" d="M326 292C336 284 352 284 362 292L358 300C348 294 338 294 330 300z"/>'
    # barba e bigode
    '<path fill="{ink}" d="M246 352C262 368 282 376 304 374C326 372 344 362 360 352C372 350 382 356 386 366'
    'C392 392 392 424 384 448C376 470 356 480 334 476C304 470 278 446 262 418C252 398 246 376 246 352z"/>'
    '<path fill="#fff" d="M340 386C352 382 366 382 376 386L374 392C364 390 352 390 342 392z"/>'
    # gola / ombros
    '<path fill="{ink}" d="M176 452C210 476 252 496 300 506L318 518C262 512 212 492 170 462z"/>'
    '<path fill="{ink}" d="M204 428C228 450 258 468 292 478L296 490C256 482 224 464 198 440z"/>'
)

TESOURA = (
    '<g fill="none" stroke="{ink}" stroke-linecap="round">'
    '<path stroke-width="9" d="M490 246L396 150M490 246L470 112M490 246L562 292M490 246L499 330"/>'
    '<circle cx="574" cy="300" r="15" stroke-width="8"/>'
    '<circle cx="500" cy="345" r="15" stroke-width="8"/>'
    '</g>'
)


def selo():
    p = []
    p.append(f'<circle cx="{CX}" cy="{CY}" r="80" fill="#fff"/>')
    p.append(f'<circle cx="{CX}" cy="{CY}" r="77" fill="none" stroke="{NAVY}" stroke-width="3.6"/>')
    p.append(f'<circle cx="{CX}" cy="{CY}" r="50.9" fill="none" stroke="{NAVY}" stroke-width="3.8"/>')
    p.append(f'<circle cx="{CX}" cy="{CY}" r="46.7" fill="none" stroke="{RED}" stroke-width="4.6"/>')
    p.append(f'<path fill="{NAVY}" d="{arco("BARBEARIA", 58.6, 16.5, 116)}"/>')
    p.append(f'<path fill="{NAVY}" d="{arco("MARCELO DIAS", 70.2, 16.5, 140, embaixo=True)}"/>')
    p.append(f'<path fill="{RED}" d="{estrela(35.6, 100, 3.6)} {estrela(164.4, 100, 3.6)}"/>')
    p.append(f'<path fill="none" stroke="{INK}" stroke-width="1.35" stroke-linecap="round" d="{arco_circ(100, 97.7, 28, 14, 297)}"/>')
    p.append(f'<g transform="{FIG_T}">' + HOMEM.format(ink=INK) + TESOURA.format(ink=INK) + '</g>')
    return "".join(p)


if __name__ == "__main__":
    svg = f'<svg viewBox="18 18 164 164" aria-hidden="true">{selo()}</svg>'
    (HERE / "marca.svg").write_text(svg, encoding="utf-8")
    print("marca.svg", len(svg) // 1024, "KB")
