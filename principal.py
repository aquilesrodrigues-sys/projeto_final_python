from arquivos import salvar, carregar

tipos = []
descricoes = []
valores = []
categorias = []

dados = carregar()

for item in dados:
    tipos.append(item["tipo"])
    descricoes.append(item["descricao"])
    valores.append(item["valor"])
    categorias.append(item["categoria"])


def salvar_movimentacoes():
    dados = []

    for i in range(len(valores)):
        dados.append({
            "tipo": tipos[i],
            "descricao": descricoes[i],
            "valor": valores[i],
            "categoria": categorias[i]
        })

    salvar(dados)


opcao = ""

while opcao != "0":
    print("=== Controle Financeiro ===")
    print("1 - Cadastrar receita")
    print("2 - Cadastrar despesa")
    print("3 - Consultar saldo")
    print("4 - Listar movimentações")
    print("5 - Pesquisar movimentação")
    print("6 - Alterar movimentação")
    print("7 - Excluir movimentação")
    print("8 - Relatório por categoria")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1" or opcao == "2":
        if opcao == "1":
            tipos.append("Receita")
        else:
            tipos.append("Despesa")

        descricoes.append(input("Descrição: "))
        valores.append(float(input("Valor: ")))
        categorias.append(input("Categoria: "))

        salvar_movimentacoes()

        print("Cadastrado com sucesso!")

    elif opcao == "3":
        saldo = 0

        for i in range(len(valores)):
            if tipos[i] == "Receita":
                saldo = saldo + valores[i]
            else:
                saldo = saldo - valores[i]

        print("Saldo:", saldo)

    elif opcao == "4":
        for i in range(len(valores)):
            print(i, "-", tipos[i], "|", descricoes[i],
                  "|", valores[i], "|", categorias[i])

    elif opcao == "5":
        busca = input("Digite a descrição: ")

        for i in range(len(valores)):
            if busca == descricoes[i]:
                print(i, "-", tipos[i], "|", descricoes[i],
                      "|", valores[i], "|", categorias[i])

    elif opcao == "6":
        n = int(input("Número da movimentação: "))

        descricoes[n] = input("Nova descrição: ")
        valores[n] = float(input("Novo valor: "))
        categorias[n] = input("Nova categoria: ")

        salvar_movimentacoes()

        print("Alterado!")

    elif opcao == "7":
        n = int(input("Número da movimentação: "))

        tipos.pop(n)
        descricoes.pop(n)
        valores.pop(n)
        categorias.pop(n)

        salvar_movimentacoes()

        print("Excluído!")

    elif opcao == "8":
        cat = input("Categoria: ")
        total = 0

        for i in range(len(categorias)):
            if categorias[i] == cat:
                if tipos[i] == "Receita":
                    total = total + valores[i]
                else:
                    total = total - valores[i]

        print("Total da categoria", cat, ":", total)

    elif opcao == "0":
        print("Saindo...")

    else:
        print("Opção inválida!")