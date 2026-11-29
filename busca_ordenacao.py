
def busca_sequencial(registros, bacteria):
    comparacoes = 0

    for i in range(len(registros)):
        comparacoes += 1

        if registros[i]["bacteria"].lower() == bacteria.lower():
            return i, comparacoes

    return -1, comparacoes


def busca_binaria(registros, codigo):
    inicio = 0
    fim = len(registros) - 1
    comparacoes = 0

    while inicio <= fim:
        meio = (inicio + fim) // 2
        comparacoes += 1

        if registros[meio]["codigo"] == codigo:
            return meio, comparacoes

        elif registros[meio]["codigo"] < codigo:
            inicio = meio + 1

        else:
            fim = meio - 1

    return -1, comparacoes


def ordenar_insercao(registros):
    for i in range(1, len(registros)):
        atual = registros[i]
        j = i - 1

        while j >= 0 and registros[j]["codigo"] > atual["codigo"]:
            registros[j + 1] = registros[j]
            j -= 1

        registros[j + 1] = atual

    return registros

