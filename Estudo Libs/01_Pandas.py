"""
. pandas

 Mais importante do projeto!
Criar, filtrar e ordenar DataFrames.
groupby, agg, reset_index.
Criar colunas novas com .apply() e .loc[].
Lidar com NaN (fillna, dropna).
Exportar para CSV/Parquet (.to_csv, .to_parquet).
Merge/Join entre DataFrames (merge, concat)
"""

import pandas as pd

data = {
    "Contract id" : [1,2,3]
}

df = pd.DataFrame(data)
print(f'DF INICIAL: \n', df)
oi