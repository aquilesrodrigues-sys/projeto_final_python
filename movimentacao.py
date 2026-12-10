from historico import listar


def cadastrar(dados, tipo):
    if tipo == "Receita":
        print("\n=== REGISTRAR DINHEIRO RECEBIDO ===")
    else:
        print("\n=== REGISTRAR GASTO ===")

    descricao = input("Descrição: ").strip()

    try:
        valor = float(input("Valor em R$: ").replace(",", "."))
    except ValueError:
        print("Valor inválido!")
        return

    if not 0 < valor < float("inf"):
        print("Valor inválido!")
        return

    categoria = input("Categoria: ").strip()

    if descricao == "" or categoria == "":
        print("Preencha todos os campos!")
        return

    registro = {
        "descricao": descricao,
        "tipo": tipo,
        "valor": valor,
        "categoria": categoria
    }

    dados.append(registro)
    print("Registro adicionado!")


def alterar(dados):
    if len(dados) == 0:
        print("Não existem registros.")
        return

    listar(dados)

    try:
        numero = int(input("Qual registro deseja editar? "))

        if numero < 1 or numero > len(dados):
            print("Registro inválido!")
            return

        descricao = input("Nova descrição: ").strip()
        valor = float(input("Novo valor: ").replace(",", "."))
        categoria = input("Nova categoria: ").strip()

        if not 0 < valor < float("inf"):
            print("Valor inválido!")
            return

        if descricao == "" or categoria == "":
            print("Preencha todos os campos!")
            return

        dados[numero - 1]["descricao"] = descricao
        dados[numero - 1]["valor"] = valor
        dados[numero - 1]["categoria"] = categoria

        print("Registro editado!")

    except ValueError:
        print("Valor inválido!")
