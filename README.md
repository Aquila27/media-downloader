# Series Downloader

Projeto em desenvolvimento para criar um downloader sequencial de séries utilizando Python e Docker.

A ideia principal é receber uma lista de links diretos, organizar esses links em uma fila e baixar os arquivos um por vez, com um intervalo configurável entre cada download.

## Status

Em desenvolvimento.

Atualmente o projeto já possui:

* Leitura de links a partir de um arquivo `.txt`
* Criação de uma fila de downloads
* Download de arquivos via HTTP
* Download em blocos para evitar carregar arquivos inteiros na memória
* Blocos configurados em aproximadamente 100 MB
* Verificação básica de erros HTTP
* Timer entre downloads
* Criação automática da pasta de destino
* Extração automática do nome do arquivo a partir da URL
* Estrutura modular em Python

## Estrutura atual

```text
series-downloader/
├── downloader.py
├── download_queue.py
├── links.py
├── timer.py
├── main.py
├── requirements.txt
└── README.md
```

## Arquivos

### `downloader.py`

Responsável por realizar o download dos arquivos.

Atualmente:

* Faz requisições HTTP usando `requests`
* Utiliza streaming
* Baixa o arquivo em blocos
* Salva diretamente no disco
* Cria a pasta de destino caso ela não exista
* Obtém automaticamente o nome do arquivo através da URL

### `download_queue.py`

Responsável por controlar a fila.

Possui funções para:

* Criar a fila
* Retornar o próximo link
* Remover o item processado
* Verificar quantos downloads ainda restam

### `links.py`

Responsável por ler um arquivo de texto contendo os links.

Exemplo:

```text
https://example.com/episode01.mkv
https://example.com/episode02.mkv
https://example.com/episode03.mkv
```

Linhas vazias são ignoradas.

### `timer.py`

Responsável por criar um intervalo entre os downloads.

O intervalo atualmente é informado em segundos.

### `main.py`

Responsável por integrar os outros módulos.

Fluxo atual:

```text
arquivo de links
        ↓
     links.py
        ↓
download_queue.py
        ↓
   downloader.py
        ↓
     timer.py
        ↓
 próximo download
```

## Dependências

Atualmente o projeto utiliza:

```text
requests
```

As dependências estão listadas em:

```text
requirements.txt
```

Para instalar em um ambiente virtual:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Objetivos futuros

Ainda serão implementados:

* Persistência da fila
* Retomar downloads após reinicialização
* Retry automático em caso de falha
* Histórico de downloads
* Melhor tratamento de erros
* Barra de progresso
* Dockerfile
* Docker Compose
* Volumes para salvar arquivos diretamente no servidor
* Configuração através de variáveis de ambiente
* Interface web
* Integração facilitada com bibliotecas de mídia como Jellyfin

## Objetivo do projeto

Além de criar uma ferramenta funcional, este projeto está sendo desenvolvido com foco em aprendizado de:

* Python
* Programação modular
* HTTP
* Manipulação de arquivos
* Filas
* Tratamento de erros
* Docker
* Docker Compose
* Desenvolvimento de software

## Aviso

Use o programa apenas para baixar arquivos e conteúdos que você tenha autorização para acessar e armazenar.
