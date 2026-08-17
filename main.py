from links import carregar_links
from download_queue import criar_fila, pegar_proximo, quantidade_restante
from downloader import baixar_arquivo
from timer import esperar

def main():
    caminho_lista = input("Arquivo com os links: ").strip()
    destino = input("Pasta de destino: ").strip()
    intervalo = int(input("Intervalo entre downloads em segundos: ")).strip()

    links = carregar_links(caminho_lista)
    fila= criar_fila(links)

    while fila:
        proximo_link = pegar_proximo(fila)

        print(f"\nIniciando download:")
        print(proximo_link)

        baixar_arquivo(proximo_link, destino)

        restantes = quantidade_restante(fila)
        
        print(f"Downloads restantes: {restantes}")

        if restantes > 0:
            esperar(intervalo)

    print("\nTodos os downloads foram concluidos.")

main()
