def exibir_menu():
    print("================================")
    print(" Sistema de Controle Financeiro")
    print("================================")
    print("[1] Cadastrar receita")
    print("[2] Cadastrar despesa")
    print("[3] Consultar saldo")
    print("[4] Listar movimentações")
    print("[5] Pesquisar movimentação")
    print("[6] Alterar movimentação")
    print("[7] Excluir movimentação")
    print("[8] Relatório por categoria")
    print("[0] Sair")
    print("================================")


def principal():
    movimentacoes = carregar_dados()

    while True:

        exibir_menu()

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_movimentacao(movimentacoes, "Receita")
            salvar_dados(movimentacoes)

        elif opcao == "2":
            cadastrar_movimentacao(movimentacoes, "Despesa")
            salvar_dados(movimentacoes)

        elif opcao == "3":
            mostrar_saldo(movimentacoes)

        elif opcao == "4":
            listar_movimentacoes(movimentacoes)

        elif opcao == "5":
            pesquisar_movimentacao(movimentacoes)

        elif opcao == "6":
            alterar_movimentacao(movimentacoes)
            salvar_dados(movimentacoes)

        elif opcao == "7":
            excluir_movimentacao(movimentacoes)
            salvar_dados(movimentacoes)

        elif opcao == "8":
            relatorio_categoria(movimentacoes)

        elif opcao == "0":
            salvar_dados(movimentacoes)
            print("")
            break

        else:
            print("Opção inválida!")
