"""
app.py - Login VULNERÁVEL a SQL Injection (código de laboratório).

ATENÇÃO: este arquivo é propositalmente inseguro. Ele existe só para ser
analisado pelo DIO Agent (skill vulnerability-analysis) e corrigido.
Não use este código em nenhum sistema real.

A versão corrigida está em lab/app_corrigido.py.

Como rodar (só usa Python, sem dependências):
    python lab/app.py
"""

import sqlite3


def criar_banco():
    """Cria um banco SQLite em memória com um usuário de teste."""
    conexao = sqlite3.connect(":memory:")
    conexao.execute(
        "CREATE TABLE usuarios (id INTEGER PRIMARY KEY, usuario TEXT, senha TEXT)"
    )
    # Problema extra para o agente encontrar: senha guardada em texto puro.
    conexao.execute(
        "INSERT INTO usuarios (usuario, senha) VALUES ('admin', 'S3nh@Forte!')"
    )
    conexao.commit()
    return conexao


def login(conexao, usuario, senha):
    """Retorna True se usuário e senha conferem.

    FALHA: o SQL é montado juntando (concatenando) o texto que a pessoa
    digitou. Assim, o que deveria ser só um DADO pode virar parte do
    COMANDO SQL.
    """
    consulta = (
        "SELECT id FROM usuarios WHERE usuario = '"
        + usuario
        + "' AND senha = '"
        + senha
        + "'"
    )
    resultado = conexao.execute(consulta).fetchone()
    return resultado is not None


if __name__ == "__main__":
    banco = criar_banco()
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    if login(banco, usuario, senha):
        print("Login autorizado.")
    else:
        print("Usuário ou senha inválidos.")
