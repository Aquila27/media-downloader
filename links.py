from pathlib import Path


def carregar_links(caminho_arquivo):
    caminho= Path(caminho_arquivo)


    with caminho.open("r", encoding="utf-8") as arquivo:
        linhas = arquivo.readlines()

    links = []

    for linha in linhas:
        link = linha.strip()

        if link:
            links.append(link)

    return links
