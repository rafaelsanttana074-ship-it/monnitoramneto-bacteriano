
import csv
import os

ARQUIVO = "bacterias.csv"

CAMPOS = [
    "codigo",
    "bacteria",
    "data",
    "setor"
]


def carregar_registros():
    if not os.path.exists(ARQUIVO):
        return []

    with open(ARQUIVO, "r", newline="", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)

        registros = []

        for linha in leitor:
            registro = {
                campo: linha.get(campo, "")
                for campo in CAMPOS
            }

            registros.append(registro)

        return registros


def salvar_registros(registros):
    with open(ARQUIVO, "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=CAMPOS)
        escritor.writeheader()
        escritor.writerows(registros)
