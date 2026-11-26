# Barbearia Marcelo Dias · landing (prévia)

Não edite `index.html` direto: ele é gerado.

- `python3 assets-src/logo.py`: redesenha o selo em vetor e grava `assets-src/marca.svg`. As letras do selo viram contorno a partir da Montserrat Bold (OFL, em `assets-src/fontes/`). Precisa de `fontTools`.
- `python3 assets-src/build.py`: gera `index.html`, `logo.svg`, `favicon.svg` (só o miolo do selo), `robots.txt` e `sitemap.xml`.
  - Em `build.py`: `SITE` (domínio real da Vercel), `OG_VER`, `PREVIEW`.
- `python3 assets-src/make_og.py`: gera `og-image.jpg`.
- `WHATSAPP_NUMBER` fica no fim de `assets-src/index.src.html`. Vazio na prévia. A bio do Instagram e o Google mostram (11) 99180-0466; confirmar com a barbearia antes de ligar.
- O horário (tabela `HORA` no script e a tabela "Horário") veio da ficha do Google. Confirmar.
- Fotos em `img/`: todas do Instagram @barbeariamarcelodias, usadas só na prévia. Nenhuma foto com criança (o post de corte infantil ficou de fora).
  - `salao.jpg`, `corte-degrade.jpg`, `bancada.jpg`, `corte-tesoura.jpg`: posts de foto (1440 px, reduzidos).
  - `barba.jpg`, `espera.jpg`, `pomadas.jpg`: capas de reels, usadas pequenas.
