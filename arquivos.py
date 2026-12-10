import csv


def salvar(dados):
    with open("movimentacoes.csv", "w", newline="", encoding="utf-8") as arquivo:
        campos = ["descricao", "tipo", "valor", "categoria"]
        escritor = csv.DictWriter(arquivo, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(dados)


def carregar():
    dados = []

    try:
        with open("movimentacoes.csv", "r", encoding="utf-8") as arquivo:
            leitor = csv.DictReader(arquivo)

            for linha in leitor:
                linha["valor"] = float(linha["valor"])
                dados.append(linha)

    except FileNotFoundError:
        pass

    return dados