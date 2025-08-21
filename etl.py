import csv

path_arquivo = 'vendas.csv'

def ler_csv(nome_arquivo:str) -> list[dict]:

    # lista = []

    with open(nome_arquivo, mode='r', encoding='utf-8') as arquivo:
        lista = []
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            lista.append(linha)
    return lista

# vendas_intes: list[dict]

# vendas_intes = ler_csv('vendas.csv')

# print(vendas_intes)

def filtrar_produtos_nao_entregues(lista: list[dict]) -> list[dict]:

    lista_com_produtos_filtrados = []

    for produto in lista:
        if produto.get('entregue'):
            lista_com_produtos_filtrados.append(produto)

    return lista_com_produtos_filtrados