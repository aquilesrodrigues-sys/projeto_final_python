def saldo(dados):
    receitas = 0
    despesas = 0

    for item in dados:
        if item["tipo"] == "Receita":
            receitas += float(item["valor"])

        elif item["tipo"] == "Despesa":
            despesas += float(item["valor"])

    return receitas - despesas


def relatorio(dados):
    receitas = 0
    despesas = 0

    for item in dados:
        if item["tipo"] == "Receita":
            receitas += float(item["valor"])

        elif item["tipo"] == "Despesa":
            despesas += float(item["valor"])

    print("\n===== RELATÓRIO FINANCEIRO =====")
    print(f"Total de receitas: R$ {receitas:.2f}")
    print(f"Total de despesas: R$ {despesas:.2f}")
    print(f"Saldo atual: R$ {saldo(dados):.2f}")
    print("================================")


def relatorio_categoria(dados):
    categoria = input("Digite a categoria: ").strip().lower()

    receitas = 0
    despesas = 0
    encontrado = False

    for item in dados:
        if item["categoria"].lower() == categoria:
            encontrado = True

            if item["tipo"] == "Receita":
                receitas += item["valor"]

            elif item["tipo"] == "Despesa":
                despesas += item["valor"]

    if not encontrado:
        print("Nenhuma movimentação nessa categoria.")
        return

    total = receitas - despesas

    print("\n===== RELATÓRIO POR CATEGORIA =====")
    print(f"Categoria: {categoria}")
    print(f"Receitas: R$ {receitas:.2f}")
    print(f"Despesas: R$ {despesas:.2f}")
    print(f"Saldo da categoria: R$ {total:.2f}")