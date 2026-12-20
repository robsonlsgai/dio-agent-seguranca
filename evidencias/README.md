# 📸 Evidências (opcional)

Esta pasta é para os **prints da conversa com o DIO Agent no Hermes**. Ela começa sem imagens: os prints só devem entrar aqui se forem de execuções reais.

## Roteiro de prints sugerido

| # | Nome sugerido do arquivo | O que capturar |
|---|--------------------------|----------------|
| 1 | `01-hermes-na-pasta.png` | O terminal do VS Code aberto na pasta do projeto, com o `hermes` iniciado |
| 2 | `02-analise-app-vulneravel.png` | O agente analisando o `lab/app.py`, com o bloco padronizado (impacto, probabilidade, severidade) |
| 3 | `03-mitre-e-correcao.png` | A técnica do MITRE ATT&CK citada e a orientação de correção |
| 4 | `04-nova-varredura.png` | A nova análise do `lab/app_corrigido.py`, confirmando a mitigação |
| 5 | `05-teste-login.png` | A saída de `python lab/teste_login.py` |
| 6 | `06-perguntas-de-contexto.png` | O cenário do servidor Ubuntu de laboratório, com o agente perguntando o contexto antes de sugerir comandos |
| 7 | `07-chat-generico.png` | (Opcional) A mesma pergunta num chat genérico, para comparar |

Os prompts para cada print estão no [README principal](../README.md#-como-reproduzir-a-demonstração).

Depois de adicionar as imagens, você pode referenciá-las no README principal com:

```markdown
![Análise do app.py](evidencias/02-analise-app-vulneravel.png)
```
