"""
03. datetime / dateutil.relativedelta
Criar e manipular datas (datetime.now, timedelta(days=…)).
Calcular diferença entre datas ((date2 - date1).days).
Formatar datas (strftime, strptime).
relativedelta (ex: adicionar meses/anos corretamente, sem quebrar em fevereiro).

    datetime.now() → data/hora atual
    timedelta(days=…) → somar/subtrair dias
    (d2 - d1).days → diferença em dias
    strftime('%Y-%m-%d') → formatar
    strptime() → transformar string em data
    relativedelta(months=…, years=…) → somar meses/anos corretamente

03.01. workalendar (Brazil)
Criar calendário do Brasil (Brazil()).
Verificar se uma data é dia útil (is_working_day).
Calcular diferença em dias úteis (get_working_days_delta).
Encontrar último dia útil antes de uma data (igual à função find_last_business_day).

    Brazil() → calendário do Brasil
    .is_working_day(date) → verifica se é dia útil
    .get_working_days_delta(data1, data2) → diferença em dias úteis
"""

"""
03. datetime / dateutil.relativedelta
Objetivo: aprender a manipular datas.

Ex 1: Criar uma variável com a data de hoje.
Ex 2: Somar 10 dias (com timedelta).
Ex 3: Subtrair 3 meses (com relativedelta).
Ex 4: Calcular quantos dias faltam até o fim do ano.
Ex 5: Formatar a data em DD/MM/YYYY.

03.01. workalendar (Brazil)
Objetivo: trabalhar com dias úteis.

Ex 1: Criar calendário do Brasil.
Ex 2: Checar se 25/12/2025 é dia útil.
Ex 3: Calcular quantos dias úteis tem entre hoje e o último dia do mês.
Ex 4: Criar uma função que retorna o último dia útil antes de uma data.
"""