import requests
from pathlib import Path
from urllib.parse import urlparse, unquote

CHUNK_SIZE = 100 * 1024 * 1024 #1MB

def baixar_arquivo(url, pasta_destino):
    pasta = Path(pasta_destino)

    pasta.mkdir(parents=True, exist_ok=True)

    nome_arquivo = unquote(Path(urlparse(url).path).name)

    if not nome_arquivo:
        nome_arquivo = "download.bin"

    caminho = pasta / nome_arquivo

    resposta = requests.get(
            url,
            stream=True,
            timeout=30
        )

    resposta.raise_for_status()

    with caminho.open("wb") as arquivo:
        for bloco in resposta.iter_content(chunk_size = CHUNK_SIZE):
            if bloco:
                arquivo.write(bloco)

    return caminho

