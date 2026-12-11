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