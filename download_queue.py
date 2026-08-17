def criar_fila(links):
    fila = []

    for link in links:
        link = link.strip()

        if link:
            fila.append(link)

    return fila

def pegar_proximo(fila):
    if not fila:
        return None

    return fila.pop(0)


def quantidade_restante(fila):
    return len(fila)


