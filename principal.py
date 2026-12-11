from arquivos import salvar, carregar
from movimentacao import cadastrar, alterar
from historico import listar, pesquisar, excluir
from relatorios import saldo, relatorio_categoria

dados = carregar()

opcao = ""

while opcao != "0":
    print("\n=== FinControl ===")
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

    if opcao == "1":
        cadastrar(dados, "Receita")
        salvar(dados)

    elif opcao == "2":
        cadastrar(dados, "Despesa")
        salvar(dados)

    elif opcao == "3":
        print(f"Saldo: R$ {saldo(dados):.2f}")

    elif opcao == "4":
        listar(dados)

    elif opcao == "5":
        pesquisar(dados)

    elif opcao == "6":
        alterar(dados)
        salvar(dados)

    elif opcao == "7":
        excluir(dados)
        salvar(dados)

    elif opcao == "8":
        relatorio_categoria(dados)

    elif opcao == "0":
        print("Saindo...")

    else:
        print("Opção inválida!")