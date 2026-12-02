# -*- coding: utf-8 -*-
"""
Gera versoes autónomas (um só ficheiro .html) de cada demo.

Porquê: um ficheiro unico abre em qualquer navegador sem depender de pastas,
pode ser enviado por email ou WhatsApp, e funciona mesmo em ambientes que
bloqueiam o carregamento de CSS/JS a partir de file://.

Executar:  python build_standalone.py
Saída:     dist/*.html
"""
import os
import re

BASE = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(BASE, "dist")

PRODUTOS = [
    ("01-conformidade", "conformidade-2027"),
    ("02-yobatrace", "yobatrace"),
    ("03-vasilhame", "vasilhame-rotas"),
    ("04-hotel", "pms-hotel"),
    ("05-pos", "pos-retalho"),
]


def ler(caminho):
    with open(caminho, encoding="utf-8") as f:
        return f.read()


def embutir(html, css, js):
    html = html.replace(
        '<link rel="stylesheet" href="../assets/app.css">',
        "<style>\n" + css + "\n</style>",
    )
    html = html.replace(
        '<script src="../assets/app.js"></script>',
        "<script>\n" + js + "\n</script>",
    )
    # o link de regresso tem de apontar para o hub autónomo, não para o de trabalho
    html = html.replace('href="../index.html"', 'href="index.html"')
    return html


def embutir_hub(html, css):
    html = html.replace(
        '<link rel="stylesheet" href="assets/app.css">',
        "<style>\n" + css + "\n</style>",
    )
    # os links do hub passam a apontar para as versoes autonomas
    for pasta, nome in PRODUTOS:
        html = html.replace('href="%s/index.html"' % pasta, 'href="%s.html"' % nome)
    return html


def main():
    os.makedirs(DIST, exist_ok=True)
    css = ler(os.path.join(BASE, "assets", "app.css"))
    js = ler(os.path.join(BASE, "assets", "app.js"))

    for pasta, nome in PRODUTOS:
        origem = os.path.join(BASE, pasta, "index.html")
        html = embutir(ler(origem), css, js)
        destino = os.path.join(DIST, nome + ".html")

        # aviso visivel se algo ficou por embutir
        if "../assets/" in html:
            print("AVISO: %s ainda referencia assets externos" % origem)

        with open(destino, "w", encoding="utf-8") as f:
            f.write(html)
        print("%-28s %6.1f KB" % (os.path.basename(destino), os.path.getsize(destino) / 1024))

    # hub autonómo
    hub = embutir_hub(ler(os.path.join(BASE, "index.html")), css)
    destino = os.path.join(DIST, "index.html")
    with open(destino, "w", encoding="utf-8") as f:
        f.write(hub)
    print("%-28s %6.1f KB" % ("index.html", os.path.getsize(destino) / 1024))


if __name__ == "__main__":
    main()
