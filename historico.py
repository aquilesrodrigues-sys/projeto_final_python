def listar(dados):
    if not dados:
        print("Nenhuma movimentação cadastrada.")
        return

    print("\n===== HISTÓRICO =====")

    for i, item in enumerate(dados, 1):
        print(
            f"{i} - {item['tipo']} | "
            f"{item['descricao']} | "
            f"R$ {item['valor']:.2f} | "
            f"{item['categoria']}"
        )


def pesquisar(dados):
    termo = input("Digite o termo da pesquisa: ").strip().lower()

    if termo == "":
        print("Digite um termo válido.")
        return

    encontrado = False

    for i, item in enumerate(dados, 1):
        if termo in str(item).lower():
            print(
                f"{i} - {item['tipo']} | "
                f"{item['descricao']} | "
                f"R$ {item['valor']:.2f} | "
                f"{item['categoria']}"
            )

            encontrado = True

    if not encontrado:
        print("Nenhuma movimentação encontrada.")


def excluir(dados):
    if not dados:
        print("Nenhuma movimentação cadastrada.")
        return

    listar(dados)

    try:
        numero = int(input("Número da movimentação para excluir: "))

        if 1 <= numero <= len(dados):
            confirmar = input("Confirma a exclusão? (s/n): ").lower()

            if confirmar == "s":
                dados.pop(numero - 1)
                print("Movimentação excluída com sucesso!")
            else:
                print("Exclusão cancelada.")

        else:
            print("Número inválido.")

    except ValueError:
        print("Digite um número válido.")