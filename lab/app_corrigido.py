"""
app_corrigido.py - Login CORRIGIDO, com consulta parametrizada (código de laboratório).

O que mudou em relação a lab/app.py:
1. Consulta parametrizada: o SQL tem marcadores (?) e os valores digitados
   vão separados. O banco trata o input sempre como DADO, nunca como comando.
   Isso mitiga o SQL Injection (CWE-89).
2. Senha com hash e salt (PBKDF2 da biblioteca padrão), em vez de texto puro.
3. Comparação do hash em tempo constante (hmac.compare_digest).
4. Validação simples de tamanho da entrada.

Como rodar (só usa Python, sem dependências):
    python lab/app_corrigido.py
"""

import hashlib
import hmac
import os
import sqlite3

ITERACOES = 600_000
TAMANHO_MAXIMO = 64


def gerar_hash(senha, salt):
    return hashlib.pbkdf2_hmac("sha256", senha.encode(), salt, ITERACOES)


def criar_banco():
    """Cria um banco SQLite em memória com um usuário de teste."""
    conexao = sqlite3.connect(":memory:")
    conexao.execute(
        "CREATE TABLE usuarios "
        "(id INTEGER PRIMARY KEY, usuario TEXT UNIQUE, salt BLOB, senha_hash BLOB)"
    )
    salt = os.urandom(16)
    conexao.execute(
        "INSERT INTO usuarios (usuario, salt, senha_hash) VALUES (?, ?, ?)",
        ("admin", salt, gerar_hash("S3nh@Forte!", salt)),
    )
    conexao.commit()
    return conexao


def login(conexao, usuario, senha):
    """Retorna True se usuário e senha conferem."""
    if not usuario or not senha:
        return False
    if len(usuario) > TAMANHO_MAXIMO or len(senha) > TAMANHO_MAXIMO:
        return False

    # Consulta parametrizada: o valor de "usuario" nunca vira código SQL.
    linha = conexao.execute(
        "SELECT salt, senha_hash FROM usuarios WHERE usuario = ?",
        (usuario,),
    ).fetchone()
    if linha is None:
        return False

    salt, senha_hash = linha
    return hmac.compare_digest(gerar_hash(senha, salt), senha_hash)


if __name__ == "__main__":
    banco = criar_banco()
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    if login(banco, usuario, senha):
        print("Login autorizado.")
    else:
        print("Usuário ou senha inválidos.")
