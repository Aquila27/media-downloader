import time

def esperar(segundos):
    if segundos <= 0:
        return

    print(f"aguardando {segundos} segundos...")

    time.sleep(segundos)

    print("Tempo de espera concluido")
