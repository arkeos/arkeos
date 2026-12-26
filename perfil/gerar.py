"""Desenha perfil/terminal.svg e perfil/terminal-mobile.svg.

Textos: perfil/config.json. Desenho: perfil/arte.txt.
Com uma fotografia em perfil/retrato.jpg (ou .png), o mapa dá lugar ao retrato.
Os números vêm da API do GitHub; sem GITHUB_TOKEN ficam os de perfil/dados.json.
"""
import base64
import json
import os
import re
import textwrap
import urllib.request
from html import escape
from pathlib import Path

AQUI = Path(__file__).parent
FONTE = "ui-monospace,SFMono-Regular,Menlo,Consolas,'DejaVu Sans Mono','Liberation Mono',monospace"
TINTA, CLARO, SUAVE = "#0b1622", "#e8eef2", "#8fa3b3"
VERDE, AMBAR, AZUL = "#3fd0a4", "#f2b134", "#5aaef0"
# Posição das cidades no mapa (fração da largura e da altura) e ligações entre elas
CIDADES = {"lis": (.080, .868, AMBAR), "lon": (.292, .408, AZUL), "par": (.349, .512, VERDE),
           "ber": (.609, .367, AZUL), "rom": (.588, .762, AMBAR), "ath": (.852, .891, VERDE)}
LIGACOES = [("lis", "lon", 0), ("lis", "par", 1), ("lon", "ber", 1), ("par", "rom", 0),
            ("rom", "ath", 1), ("ber", "ath", 0), ("lis", "rom", 1)]


def pedir(url, token, corpo=None):
    pedido = urllib.request.Request(url, data=corpo and json.dumps(corpo).encode(), headers={
        "Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(pedido, timeout=30) as resposta:
        return json.load(resposta)


def obter_dados(config):
    ficheiro, token = AQUI / "dados.json", os.environ.get("GITHUB_TOKEN")
    if not token:
        return json.loads(ficheiro.read_text("utf-8"))
    consulta = """query($u:String!){user(login:$u){createdAt followers{totalCount}
      contributionsCollection{contributionCalendar{totalContributions}}
      repositories(first:100,ownerAffiliations:OWNER,privacy:PUBLIC,isFork:false){
        totalCount nodes{stargazerCount}}}}"""
    resposta = pedir("https://api.github.com/graphql", token,
                     {"query": consulta, "variables": {"u": config["utilizador"]}})
    if resposta.get("errors"):
        raise SystemExit(f"A API do GitHub devolveu um erro: {resposta['errors']}")
    u = resposta["data"]["user"]
    versoes = {}
    for nome, repo, *metadados in config["projetos"]:
        lancamentos = pedir(f"https://api.github.com/repos/{repo}/releases?per_page=1", token)
        if lancamentos:
            versoes[nome] = lancamentos[0]["tag_name"]
        elif metadados:  # sem lançamentos: versão escrita no metadata.txt do plugin
            conteudo = pedir(f"https://api.github.com/repos/{repo}/contents/{metadados[0]}", token)
            texto_md = base64.b64decode(conteudo["content"]).decode("utf-8")
            versao = re.search(r"^version=(\S+)", texto_md, re.M)
            if versao:
                versoes[nome] = f"proto-{versao[1]}"
    dados = {
        "Repos": u["repositories"]["totalCount"],
        "Stars": sum(n["stargazerCount"] for n in u["repositories"]["nodes"]),
        "Followers": u["followers"]["totalCount"],
        "Contributions (1 year)": u["contributionsCollection"]["contributionCalendar"]["totalContributions"],
        "On GitHub since": int(u["createdAt"][:4]),
        "versoes": versoes,
    }
    ficheiro.write_text(json.dumps(dados, ensure_ascii=False, indent=2) + "\n", "utf-8")
    return dados


def obter_arte():
    """Devolve (linhas, é_mapa)."""
    for nome in ("retrato.jpg", "retrato.jpeg", "retrato.png"):
        if (AQUI / nome).exists():
            from PIL import Image, ImageOps
            foto = ImageOps.exif_transpose(Image.open(AQUI / nome)).convert("L")
            foto = ImageOps.autocontrast(ImageOps.fit(foto, (64, 40), Image.LANCZOS), cutoff=2)
            escala = " .:-=+*#%@"
            pontos = foto.tobytes()
            return ["".join(escala[p * 9 // 255] for p in pontos[i * 64:(i + 1) * 64])
                    for i in range(40)], False
    return (AQUI / "arte.txt").read_text("utf-8").splitlines(), True


def texto(x, y, t, cor, tam=13, extra=""):
    return f'<text x="{x}" y="{y}" fill="{cor}" font-size="{tam}" {extra}>{escape(str(t))}</text>'


def desenhar_arte(x, y, larg, alt):
    linhas, mapa = obter_arte()
    passo, col = alt / len(linhas), 64
    s = []
    def camada(filtro, cor):
        for i, linha in enumerate(linhas):
            t = "".join(c if filtro(c) else "\u00a0" for c in linha.ljust(col))
            if t.strip("\u00a0"):
                s.append(f'<text x="{x}" y="{y + (i + .8) * passo:.1f}" fill="{cor}" font-size="{passo * .98:.1f}" '
                         f'textLength="{larg}" lengthAdjust="spacingAndGlyphs">{escape(t)}</text>')
    if not mapa:
        camada(lambda c: c != " ", "#a9d9ea")
        return s
    camada(lambda c: c == ".", "#36566b")
    camada(lambda c: c in ":+", "#5c8fa3")
    camada(lambda c: c in "=#", "#a9d9ea")
    p = {k: (x + a * larg, y + b * alt, c) for k, (a, b, c) in CIDADES.items()}
    for a, b, tracejada in LIGACOES:
        (x1, y1, _), (x2, y2, _) = p[a], p[b]
        arco = abs(x2 - x1) * .28 + 8
        s.append(f'<path d="M{x1:.1f} {y1:.1f}Q{(x1 + x2) / 2:.1f} {(y1 + y2) / 2 - arco:.1f} {x2:.1f} {y2:.1f}" '
                 f'fill="none" stroke="#fff" stroke-opacity=".85" stroke-width="1.5"'
                 f'{" stroke-dasharray=\"4 4\"" if tracejada else ""}/>')
    s += [f'<circle cx="{a:.1f}" cy="{b:.1f}" r="5" fill="{c}" stroke="#fff" stroke-width="1.5"/>'
          for a, b, c in p.values()]
    return s


def desenhar(config, dados, movel):
    larg = 440 if movel else 900
    tam, lin = (14, 23) if movel else (13, 21)
    letra = tam * .61
    x0, x1 = (24, larg - 24) if movel else (412, larg - 28)
    y = 480 if movel else 78
    s = []

    def par(rotulo, valor, y, a, b):
        s.append(texto(a, y, rotulo, VERDE, tam))
        s.append(texto(b, y, valor, CLARO, tam, 'text-anchor="end"'))
        ini, fim = a + (len(rotulo) + 1) * letra, b - (len(str(valor)) + 1) * letra
        if fim - ini > 8:
            s.append(f'<path d="M{ini:.0f} {y - 3}H{fim:.0f}" stroke="#46606f" stroke-width="1.5" '
                     f'stroke-dasharray="0 6" stroke-linecap="round"/>')

    def titulo(t, y):
        s.append(texto(x0, y, t, AMBAR, tam, 'font-weight="700"'))
        s.append(f'<path d="M{x0 + (len(t) + 1) * letra:.0f} {y - 4}H{x1}" stroke="{AMBAR}" stroke-opacity=".35"/>')

    titulo(f"{config['utilizador']}@github", y)
    for rotulo, valor in config["campos"]:
        y += lin
        par(rotulo, valor, y, x0, x1)
    y += lin * 1.6
    titulo("about", y)
    for linha in textwrap.wrap(config["sobre"], int((x1 - x0) / letra)):
        y += lin
        s.append(texto(x0, y, linha, CLARO, tam))
    if dados.get("versoes"):
        y += lin * 1.6
        titulo("latest versions", y)
        for nome, versao in dados["versoes"].items():
            y += lin
            estado = " (test)" if versao.startswith("teste-") else " (prototype)" if versao.startswith("proto-") else ""
            limpa = versao.removeprefix("teste-").removeprefix("proto-").removeprefix("v")
            par(nome, limpa + estado, y, x0, x1)
    y += lin * 1.6
    titulo("github", y)
    numeros = [(k, f"{v:,}" if "since" not in k else v) for k, v in dados.items() if k != "versoes" and v]
    for rotulo, valor in numeros:
        y += lin
        par(rotulo, valor, y, x0, x1)
    y += lin * 1.6
    s.append(texto(x0, y, "$", VERDE, tam, 'font-weight="700"'))
    s.append(f'<rect class="cursor" x="{x0 + 2 * letra:.0f}" y="{y - tam + 2:.0f}" width="8" height="{tam + 1}" fill="{CLARO}"/>')
    alt = round(y + 28)

    if movel:
        ax, ay, al, aa = 24, 64, larg - 48, 368
    else:
        al, aa = 356, 332
        ax, ay = 28, round(46 + (alt - 46 - aa) / 2)
    arte = desenhar_arte(ax, ay, al, aa)
    resumo = "; ".join(f"{a}: {b}" for a, b in config["campos"])
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {larg} {alt}" width="{larg}" height="{alt}" role="img" font-family="{FONTE}">
<title>{escape(config["utilizador"])}@github</title><desc>{escape(resumo)}</desc>
<defs><radialGradient id="a" cx=".95" cy="1" r=".9"><stop stop-color="#0f6b6b" stop-opacity=".75"/><stop offset="1" stop-color="#0f6b6b" stop-opacity="0"/></radialGradient>
<radialGradient id="b" cx=".1" cy="0" r=".8"><stop stop-color="#274b8f" stop-opacity=".7"/><stop offset="1" stop-color="#274b8f" stop-opacity="0"/></radialGradient></defs>
<style>.cursor{{animation:p 1.2s steps(1) infinite}}@keyframes p{{50%{{opacity:0}}}}@media(prefers-reduced-motion:reduce){{.cursor{{animation:none}}}}</style>
<rect x=".5" y=".5" width="{larg - 1}" height="{alt - 1}" rx="12" fill="{TINTA}"/>
<rect x=".5" y=".5" width="{larg - 1}" height="{alt - 1}" rx="12" fill="url(#a)"/>
<rect x=".5" y=".5" width="{larg - 1}" height="{alt - 1}" rx="12" fill="url(#b)" stroke="#3b5566"/>
<path d="M1 42H{larg - 1}" stroke="#fff" stroke-opacity=".14"/>
<circle cx="24" cy="22" r="5.5" fill="{AZUL}"/><circle cx="42" cy="22" r="5.5" fill="{AMBAR}"/><circle cx="60" cy="22" r="5.5" fill="{VERDE}"/>
{texto(82, 26.5, "README.md", CLARO)}
{texto(larg - 24, 26.5, "~/" + config["utilizador"], SUAVE, 13, 'text-anchor="end"')}
{chr(10).join(arte)}
{chr(10).join(s)}
</svg>
'''


if __name__ == "__main__":
    config = json.loads((AQUI / "config.json").read_text("utf-8"))
    dados = obter_dados(config)
    for nome, movel in (("terminal.svg", False), ("terminal-mobile.svg", True)):
        (AQUI / nome).write_text(desenhar(config, dados, movel), "utf-8")
