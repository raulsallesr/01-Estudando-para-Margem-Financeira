"""
02. numpy

Criar arrays e operar com eles.
Funções úteis: np.nan, np.isnan, np.where, np.mean, np.sum.
Diferença entre array e Series/DataFrame.

    np.nan → valores nulos
    np.isnan() → verificar se é NaN
    np.where(condição, x, y) → condicional
    np.mean(), np.sum(), np.std() → estatísticas básicas
"""

"""
Objetivo: brincar com arrays e cálculos numéricos.

Ex 1: Criar um array de 10 valores aleatórios.
Ex 2: Calcular média, soma e desvio padrão.
Ex 3: Substituir todos os valores menores que 0.5 por np.nan.
Ex 4: Contar quantos nan existem.
"""

import numpy as np

# Criar array de valores
arr = np.array([1000, 1500, 2000, 2500, 3000])
print("Array:", arr)

# Operações básicas
print("Soma:", np.sum(arr))
print("Média:", np.mean(arr))

# Condicional com np.where
high_values = np.where(arr > 2000, "High", "Low")
print("Valores altos/baixos:", high_values)

# Trabalhando com NaN
arr_with_nan = np.array([1000, np.nan, 2000, np.nan, 3000])
print("Média ignorando NaN:", np.nanmean(arr_with_nan))
