"""
01. pandas
Criar, filtrar e ordenar DataFrames.
groupby, agg, reset_index.
Criar colunas novas com .apply() e .loc[].
Lidar com NaN (fillna, dropna).
Exportar para CSV/Parquet (.to_csv, .to_parquet).
Merge/Join entre DataFrames (merge, concat)

    pd.DataFrame() → criar DataFrames
    .head(), .info(), .describe() → inspecionar
    .loc[], .iloc[] → selecionar/filtrar linhas
    .groupby(...).agg(...) → agrupamento e agregação
    .reset_index(), .set_index() → arrumar índices
    .merge() / .concat() → juntar tabelas
    .apply() → aplicar função linha a linha
    .to_csv(), .to_parquet() → exportar
"""

"""
Objetivo: criar e manipular tabelas.

Ex 1: Criar um DataFrame com contratos de empréstimos (3 colunas: cliente, valor, juros_aa).
Ex 2: Filtrar apenas clientes com valor > 1000.
Ex 3: Criar coluna nova juros_am (converter juros ao ano para ao mês).
Ex 4: Agrupar por cliente e somar os valores.
Ex 5: Salvar em CSV.
"""

import pandas as pd

# Ex 1: Criar DataFrame simples
dados = {
    "cliente": ["Ana", "Bruno", "Carla", "Ana"],
    "valor": [1000, 2000, 1500, 3000],
    "juros_aa": [0.12, 0.15, 0.10, 0.13],
}

df = pd.DataFrame(dados)
# print(df)

# Ex 2: Inspecionar
#print("\n")
#print('Agora vamos ver a df.head: \n',df.head())
#print("\n")
#print('Agora vamos ver a df.info: \n',df.info())
#print("\n")
#print('Agora vamos ver a df.describe: \n',df.describe())

# Ex 3: Seleção de Dados
#print("\n")
#print('Linha por índice: \n', df.loc[1]) # linha pelo índice
#print('Filtrando com condição: \n', df.loc[df["valor"] >= 2000]) # filtrar por condição

# Ex 4: Criar coluna nova -- vamos criar os juros no mes
df["juros_am"] = (1 + df["juros_aa"])** (1/12) - 1
print(df)

# Ex 4: Agrupar por cliente
