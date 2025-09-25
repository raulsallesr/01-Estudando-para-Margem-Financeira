"""05. slack_sdk

Criar um cliente (WebClient(token=...)).
Enviar mensagens (chat_postMessage).
Tratar erros (SlackApiError).
Montar mensagens de texto simples e formatadas.

    WebClient(token=...) → criar cliente
    .chat_postMessage(channel="#canal", text="msg") → mandar mensagem
    SlackApiError → capturar erro
"""


"""
Objetivo: mandar mensagens (precisa de token de teste).
Ex 1: Criar cliente do Slack (WebClient).
Ex 2: Enviar "Hello, World!" para um canal.
Ex 3: Tentar enviar sem token e capturar o erro (SlackApiError).
(Se não tiver Slack ainda, pode pular e só ler a doc oficial até ter acesso).
"""