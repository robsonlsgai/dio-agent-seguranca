# 🧪 Laboratório: login vulnerável a SQL Injection

Código **didático e propositalmente inseguro**, feito para ser analisado pelo DIO Agent com a skill [`vulnerability-analysis`](../skills/vulnerability-analysis/SKILL.md). Tudo roda em memória (SQLite), na sua máquina, sem rede e sem dependências além do Python 3.

| Arquivo | O que é |
|---------|---------|
| [`app.py`](app.py) | **Antes:** login que monta o SQL concatenando o que a pessoa digitou (SQL Injection, CWE-89) e guarda a senha em texto puro |
| [`app_corrigido.py`](app_corrigido.py) | **Depois:** consulta parametrizada, senha com hash e salt (PBKDF2), comparação em tempo constante e validação de tamanho |
| [`teste_login.py`](teste_login.py) | Compara os dois logins com uma senha correta, uma errada e a entrada clássica de estudo `' OR '1'='1` |

## Como rodar

A partir da pasta do projeto:

```bash
python lab/teste_login.py
```

Saída esperada:

```
== app.py (vulnerável) ==
  senha correta             login=True  esperado=True  -> OK
  senha errada              login=False esperado=False -> OK
  SQL Injection na senha    login=True  esperado=False -> FALHA DE SEGURANÇA

== app_corrigido.py ==
  senha correta             login=True  esperado=True  -> OK
  senha errada              login=False esperado=False -> OK
  SQL Injection na senha    login=False esperado=False -> OK
```

## Por que a correção funciona

No `app.py`, o texto digitado é colado dentro do comando SQL. Uma aspa simples na senha "fecha" o texto e o resto vira **código SQL**, que torna a condição sempre verdadeira. O login passa sem a senha.

No `app_corrigido.py`, o comando SQL tem um marcador `?` e o valor vai **separado**. O banco trata o que foi digitado sempre como **dado**, nunca como comando. Não importa quantas aspas a pessoa digite.

> ⚠️ Use estes arquivos apenas no seu laboratório. Testar entradas maliciosas em sistemas de terceiros sem autorização é crime (Lei 12.737/2012).
