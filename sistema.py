
from port_csv import carregar_registros, salvar_registros
from busca_ordenacao import (
    busca_sequencial,
    busca_binaria,
    ordenar_insercao
)


def menu():
    print("\n===== MONITORAMENTO BACTERIANO =====")
    print("1 - Cadastrar bactéria")
    print("2 - Consultar registros")
    print("3 - Buscar bactéria")
    print("4 - Ordenar registros")
    print("5 - Sair")
    print("6 - Buscar por código (busca binária)")


def iniciar_sistema():

    while True:
        menu()

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":

            registros = carregar_registros()

            codigo = input("Código do registro: ")
            bacteria = input("Nome da bactéria: ")
            data = input("Data do registro: ")
            setor = input("Setor hospitalar: ")

            registro = {
                "codigo": codigo,
                "bacteria": bacteria,
                "data": data,
                "setor": setor
            }

            registros.append(registro)
            salvar_registros(registros)

            print("Registro cadastrado com sucesso!")

        elif opcao == "2":

            registros = carregar_registros()

            if registros:
                print("\n===== REGISTROS CADASTRADOS =====")

                for registro in registros:
                    print("-------------------------")
                    print("Código:", registro["codigo"])
                    print("Bactéria:", registro["bacteria"])
                    print("Data:", registro["data"])
                    print("Setor:", registro["setor"])

            else:
                print("Nenhum registro encontrado.")

        elif opcao == "3":

            registros = carregar_registros()

            bacteria = input("Digite o nome da bactéria: ")

            posicao, comparacoes = busca_sequencial(
                registros, bacteria
            )

            if posicao != -1:
                print("\nBactéria encontrada!")
                print("Código:", registros[posicao]["codigo"])
                print("Bactéria:", registros[posicao]["bacteria"])
                print("Data:", registros[posicao]["data"])
                print("Setor:", registros[posicao]["setor"])
                print("Comparações realizadas:", comparacoes)

            else:
                print("Bactéria não encontrada.")
                print("Comparações realizadas:", comparacoes)

        elif opcao == "4":

            registros = carregar_registros()

            registros = ordenar_insercao(registros)

            salvar_registros(registros)

            print("\nRegistros ordenados por código!")

            for registro in registros:
                print("-------------------------")
                print(registro)

        elif opcao == "5":

            print("Encerrando o sistema...")
            break

        elif opcao == "6":

            registros = carregar_registros()

            registros = ordenar_insercao(registros)

            codigo = input("Digite o código do registro: ")

            posicao, comparacoes = busca_binaria(
                registros, codigo
            )

            if posicao != -1:
                print("\nRegistro encontrado!")
                print("Código:", registros[posicao]["codigo"])
                print("Bactéria:", registros[posicao]["bacteria"])
                print("Data:", registros[posicao]["data"])
                print("Setor:", registros[posicao]["setor"])
                print("Comparações realizadas:", comparacoes)

            else:
                print("Registro não encontrado.")
                print("Comparações realizadas:", comparacoes)

        else:
            print("Opção inválida!")


iniciar_sistema()
