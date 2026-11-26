"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Regras: nome/logo grande e legível, frase que diz o que é, uma foto real ou o logo grande,
1 ou 2 selos verdadeiros (nota do Google, bairro). JPEG abaixo de 300 KB."""
import pathlib
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
LOGO = (HERE.parent / "logo.svg").as_uri()
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,500..900&family=Bitter:wght@400;600&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1200px;height:630px;overflow:hidden;background:#15173a;font-family:Bitter,serif;color:#fff;position:relative}}
.esq{{position:absolute;left:60px;top:48px;width:650px}}
.cab{{display:flex;align-items:center;gap:26px}}
.cab img{{width:170px;height:170px;flex:none;filter:drop-shadow(0 10px 22px rgba(0,0,0,.35))}}
.cab b{{display:block;white-space:nowrap;font:900 40px/1.04 Archivo;font-stretch:112%;letter-spacing:.02em;text-transform:uppercase}}
.cab small{{display:block;white-space:nowrap;margin-top:12px;font:600 20px/1.2 Bitter;color:#c9cce0}}
h1{{margin-top:34px;font:900 58px/1.02 Archivo;font-stretch:112%;letter-spacing:-.01em}}
h1 em{{font-style:normal;white-space:nowrap;color:#ff4a53}}
p{{margin-top:16px;font:400 23px/1.35 Bitter;color:#d6d8e8}}
.selos{{position:absolute;left:60px;bottom:56px;display:flex;gap:14px}}
.selo{{background:#fff;color:#15173a;border-radius:999px;padding:12px 22px;font:800 22px/1 Archivo;font-stretch:110%}}
.selo .st{{color:#e0a100;letter-spacing:2px;margin-right:6px}}
.foto{{position:absolute;right:-40px;top:40px;width:500px;height:520px;padding:16px;background:linear-gradient(135deg,#8c5a33,#5d3a20);transform:rotate(2deg);box-shadow:0 30px 60px -20px rgba(0,0,0,.6)}}
.foto img{{width:100%;height:100%;object-fit:cover;border:8px solid #fff}}
.poste{{position:absolute;left:0;right:0;bottom:0;height:22px;background:repeating-linear-gradient(-45deg,#ca1f29 0 22px,#fff 22px 36px,#15173a 36px 58px,#fff 58px 72px)}}
</style></head><body>
<div class="foto"><img src="{IMG}/salao.jpg"></div>
<div class="esq">
  <div class="cab"><img src="{LOGO}"><div><b>Barbearia<br>Marcelo Dias</b><small>Jardim Copacabana · São Bernardo</small></div></div>
  <h1>Aqui é barbearia <em>de verdade.</em></h1>
  <p>Corte e barba, adulto e infantil, na máquina e na tesoura.</p>
</div>
<div class="selos"><span class="selo"><span class="st">★★★★★</span>5,0 no Google</span><span class="selo">Rua do Túnel, 175</span></div>
<div class="poste"></div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=86); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
