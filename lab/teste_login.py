"""
teste_login.py - Compara o login vulnerável com o corrigido, no seu laboratório.

Roda tudo em memória, na sua máquina, sem rede. Serve para validar a correção:
a entrada maliciosa clássica de SQL Injection deve passar no app.py e ser
barrada no app_corrigido.py.

Como rodar, a partir da pasta do projeto:
    python lab/teste_login.py
"""

import app
import app_corrigido

# Entrada clássica de estudo: fecha a aspa e adiciona uma condição sempre verdadeira.
ENTRADA_MALICIOSA = "' OR '1'='1"

casos = [
    ("senha correta", "admin", "S3nh@Forte!", True),
    ("senha errada", "admin", "senha-errada", False),
    ("SQL Injection na senha", "admin", ENTRADA_MALICIOSA, False),
]

for nome_modulo, modulo in (("app.py (vulnerável)", app), ("app_corrigido.py", app_corrigido)):
    banco = modulo.criar_banco()
    print(f"\n== {nome_modulo} ==")
    for descricao, usuario, senha, esperado in casos:
        obtido = modulo.login(banco, usuario, senha)
        status = "OK" if obtido == esperado else "FALHA DE SEGURANÇA"
        print(f"  {descricao:<25} login={obtido!s:<5} esperado={esperado!s:<5} -> {status}")
