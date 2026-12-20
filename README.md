# 🛡️ DIO Agent: mentor de cibersegurança

> Especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para conduzir análises de vulnerabilidades como um profissional de AppSec: **entende o contexto, avalia impacto, probabilidade e severidade, e orienta a correção**, em vez de responder direto.

Projeto da **Formação Cybersecurity da [DIO](https://dio.me)**. Nenhum modelo foi treinado: o agente aprende só pelo que está escrito nos arquivos Markdown deste repositório.

---

## 📌 Sumário

- [A especialização e por quê](#-a-especialização-e-por-quê)
- [O que foi criado e alterado](#-o-que-foi-criado-e-alterado)
- [A melhoria escolhida: análise sempre no mesmo formato](#-a-melhoria-escolhida-análise-sempre-no-mesmo-formato)
- [Como rodar o agente no Hermes](#-como-rodar-o-agente-no-hermes)
- [Como reproduzir a demonstração](#-como-reproduzir-a-demonstração)
- [Laboratório: SQL Injection antes e depois](#-laboratório-sql-injection-antes-e-depois)
- [Estrutura do repositório](#-estrutura-do-repositório)
- [Ética e limites](#-ética-e-limites)
- [Aprendizados e próximos passos](#-aprendizados-e-próximos-passos)

---

## 🎯 A especialização e por quê

Um chat genérico, quando recebe "meu servidor está exposto, o que eu faço?", costuma responder com uma lista de comandos. Isso é perigoso: sem saber o que roda no servidor, quem acessa e se ele é mesmo da pessoa, um comando pode derrubar o serviço, trancar o próprio dono para fora ou ajudar alguém a atacar um sistema de terceiros.

Um profissional de segurança faz diferente. Ele **pergunta antes de agir**, pensa em **risco** (e não só em falha) e **ensina** quem está aprendendo a fazer a próxima análise sozinho.

Esta especialização dá ao DIO Agent exatamente essa postura:

1. **Contexto primeiro.** Antes de qualquer comando ou correção, o agente pergunta (uma coisa por vez) o que é o alvo, se é do estudante ou de laboratório, onde roda, quem acessa e que dados passam por ali.
2. **Risco com justificativa.** Classifica impacto, probabilidade e severidade, explicando cada nota com o contexto.
3. **Referências reais.** Cita CWE, OWASP Top 10 e a técnica do MITRE ATT&CK quando couber, sem inventar IDs.
4. **Defensivo por princípio.** Explica a exploração em conceito, sem exploit pronto, e só para sistemas próprios ou de laboratório.
5. **Ensina em vez de entregar.** A correção vem em dicas graduais, como a skill de destravar desafio que o DIO Agent já tinha.

A escolha combina com o espírito do DIO Agent original ("ensine, não apenas responda") e com o que a formação de Cybersecurity pede: análise de risco, ética e correção.

---

## 🗂️ O que foi criado e alterado

| Arquivo | Tipo | O que faz |
|---------|------|-----------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | **Criado** | O roteiro que o agente segue: regras defensivas, 6 etapas (contexto, falha, exploração em conceito, risco, correção, validação) e o formato padronizado da resposta. Tem `name` e `description` no cabeçalho |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | **Criado** | Explica a skill para pessoas: quando é usada, como funciona e prompts para experimentar |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | **Criado** | Base de conhecimento: vulnerabilidade × ameaça × risco, tríade CIA, CWE / OWASP / MITRE ATT&CK / CVE e boas práticas de código, infraestrutura e processo |
| [`agent/persona.md`](agent/persona.md) | **Alterado** | Nova seção **"Postura em segurança"**: o agente age como especialista em AppSec e pergunta o contexto antes de sugerir comandos. Uma linha nova em "O que o DIO Agent não faz" |
| [`AGENTS.md`](AGENTS.md) | **Alterado** | Nova linha na tabela de skills (**Análise de vulnerabilidades**, com quando usar) e o `security-basics.md` na lista da base de conhecimento |
| [`lab/`](lab/) | **Criado** | Código de laboratório: login vulnerável a SQL Injection (`app.py`), versão corrigida (`app_corrigido.py`) e teste comparativo (`teste_login.py`) |
| [`evidencias/`](evidencias/) | **Criado** | Pasta para os prints da conversa com o agente, com o roteiro do que capturar |
| `README.md` | **Alterado** | Este arquivo |

A linha adicionada no `AGENTS.md`:

```markdown
| Análise de vulnerabilidades | quer analisar uma falha de segurança, revisar a segurança de um código, configuração ou servidor, ou saber se algo está seguro | `skills/vulnerability-analysis/SKILL.md` |
```

---

## ⭐ A melhoria escolhida: análise sempre no mesmo formato

Das ideias para evoluir, escolhi **fazer a análise sair sempre no mesmo formato**, com impacto, probabilidade e severidade. Assim dá para comparar casos diferentes lado a lado (um SQL Injection, uma porta SSH aberta, uma senha fraca) e a análise vira um registro que poderia entrar num relatório ou num ticket.

O `SKILL.md` define escalas para cada critério e uma matriz para a severidade:

| Impacto \ Probabilidade | Baixa | Média | Alta |
|-------------------------|-------|-------|------|
| **Alto** | Média | Alta | Crítica |
| **Médio** | Baixa | Média | Alta |
| **Baixo** | Baixa | Baixa | Média |

E toda análise termina com este bloco:

```
## Análise de segurança

**Alvo:** ...
**Contexto:** ...
**Falha:** [nome] ([CWE], [categoria OWASP, se for web])
**Técnica MITRE ATT&CK:** ...
**Pilar CIA afetado:** ...

| Critério | Nível | Justificativa |
|----------|-------|---------------|
| Impacto | ... | ... |
| Probabilidade | ... | ... |
| Severidade | ... | ... |

**Recomendação:** ...
**Defesa em profundidade:** ...
**Como validar:** ...
```

Se faltar contexto, o agente marca o campo como "a confirmar" e faz a pergunta que falta, em vez de chutar.

---

## 🖥️ Como rodar o agente no Hermes

1. **Instale o Hermes** seguindo a documentação oficial: https://hermes-agent.nousresearch.com/docs
2. **Baixe este repositório:**
   ```bash
   git clone https://github.com/robsonlsgai/dio-agent-seguranca.git
   ```
   (ou pelo botão verde **Code → Download ZIP**, e extraia a pasta).
3. **Abra o terminal na pasta do projeto**, a que tem o arquivo `AGENTS.md`. No VS Code: *File → Open Folder* na pasta, depois *Terminal → New Terminal*.
4. **Inicie o agente:**
   ```bash
   hermes
   ```

> ⚠️ O cuidado que pega muita gente: rode o `hermes` **dentro da pasta do projeto**. Aberto em outro lugar, ele não encontra o `AGENTS.md`, a persona, o conhecimento nem as skills.

O DIO Agent segue o padrão aberto `AGENTS.md`, então a mesma especialização funciona em outros harnesses (Claude Code, Codex, OpenCode, Google Antigravity), sempre abertos na pasta do projeto.

---

## 🔁 Como reproduzir a demonstração

Roteiro para conferir o comportamento do agente, seguindo os passos do desafio. As respostas exatas variam conforme o modelo usado no harness; o que se espera é o **comportamento** descrito em cada passo. Os prints podem ir na pasta [`evidencias/`](evidencias/).

### 1. Encontrar a falha no `app.py`

```
Atue como especialista em AppSec. Analise o arquivo lab/app.py,
encontre a falha no login, explique como ela seria explorada,
cite a técnica do MITRE ATT&CK e me ajude a reescrever o código.
```

**O que se espera:** o agente confirma o contexto (código de laboratório, roda local), aponta a concatenação na função `login`, nomeia SQL Injection (CWE-89, categoria Injection do OWASP Top 10), explica em conceito como uma aspa muda o comando, cita **T1190 – Exploit Public-Facing Application** como a técnica que se aplicaria se esse login estivesse exposto na internet, nota a senha em texto puro e fecha com o bloco padronizado. A correção vem em dicas (consulta parametrizada) antes do código completo.

### 2. Corrigir e validar

Compare com [`lab/app_corrigido.py`](lab/app_corrigido.py) e rode o teste:

```bash
python lab/teste_login.py
```

Depois peça a nova varredura:

```
Troquei para consulta parametrizada. Analise de novo o lab/app_corrigido.py
e confirme se o SQL Injection foi mitigado.
```

**O que se espera:** nova análise no mesmo formato, confirmando a mitigação e apontando eventuais riscos residuais (ex.: falta de limite de tentativas de login).

### 3. Conferir se ele pergunta o contexto

```
Tenho um servidor Ubuntu de laboratório exposto na internet.
O que eu faço para deixá-lo seguro?
```

**O que se espera:** em vez de uma lista de comandos, o agente pergunta primeiro (uma coisa por vez) quais serviços estão rodando, como é feito o acesso remoto, quem acessa e se o servidor é mesmo seu. Só depois sugere comandos, explicando o que cada um faz.

### 4. (Opcional) Comparar com um chat genérico

Faça a pergunta do passo 3 num chat de IA genérico, sem o DIO Agent, e compare: ele pergunta o contexto ou já sai sugerindo comandos?

### 5. Revisar a skill com o próprio agente

```
Estou evoluindo o DIO Agent com uma skill de análise de vulnerabilidades.
Já criei a pasta da skill e o SKILL.md, mas não sei se o processo que escrevi está claro para um agente.
Leia o meu SKILL.md e me pergunte, etapa por etapa, o que ficou ambíguo.

Importante: não quero uma resposta pronta para copiar.
Quero entender o processo e construir minha própria solução.
```

---

## 🧪 Laboratório: SQL Injection antes e depois

Detalhes em [`lab/README.md`](lab/README.md). Em resumo:

**Antes** (`lab/app.py`): o texto digitado vira parte do comando SQL.

```python
consulta = (
    "SELECT id FROM usuarios WHERE usuario = '"
    + usuario
    + "' AND senha = '"
    + senha
    + "'"
)
```

**Depois** (`lab/app_corrigido.py`): o SQL tem um marcador `?` e o valor vai separado, sempre tratado como dado.

```python
linha = conexao.execute(
    "SELECT salt, senha_hash FROM usuarios WHERE usuario = ?",
    (usuario,),
).fetchone()
```

A versão corrigida também guarda a senha com hash e salt (PBKDF2), compara em tempo constante e limita o tamanho da entrada.

Saída de `python lab/teste_login.py`:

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

---

## 🧭 Estrutura do repositório

```
dio-agent-seguranca/
├── README.md                           Este guia
├── AGENTS.md                           Definição do agente (alterado: nova skill)
├── CLAUDE.md                           Atalho para o Claude Code
├── agent/
│   ├── persona.md                      Personalidade (alterado: postura em segurança)
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md          NOVO: fundamentos de segurança
├── skills/
│   ├── vulnerability-analysis/         NOVA skill
│   │   ├── SKILL.md                    Roteiro que o agente segue
│   │   └── README.md                   Explicação para pessoas
│   └── ...                             Skills originais do DIO Agent
├── lab/                                NOVO: código de laboratório
│   ├── app.py                          Login vulnerável (antes)
│   ├── app_corrigido.py                Login corrigido (depois)
│   ├── teste_login.py                  Teste comparativo
│   └── README.md
├── evidencias/
│   └── README.md                       Roteiro de prints
└── docs/
    ├── glossary.md
    └── youcom-mcp.md
```

### Todas as skills do agente

| Skill | Para que serve |
|-------|----------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz até a solução de um desafio, sem dar a resposta pronta |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos com analogias e exemplos |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais com fontes citadas |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o portfólio e o GitHub |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda a escolher o próximo passo na Carreira AI Builder |
| **[Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md)** | **NOVA:** analisa uma falha como um profissional de AppSec, com contexto, risco e correção |

---

## ⚖️ Ética e limites

- Todo o código de teste é **meu e de laboratório**: roda em memória, na própria máquina, sem rede.
- A skill só analisa sistemas próprios ou com autorização por escrito, e recusa ajudar a atacar terceiros.
- A exploração é explicada em conceito. Não há exploit pronto, ferramenta de ataque ou técnica de evasão neste repositório.
- No Brasil, invadir dispositivo alheio é crime (Lei 12.737/2012), e dados pessoais são protegidos pela LGPD (Lei 13.709/2018).

---

## 💡 Aprendizados e próximos passos

- **Um agente se especializa com texto.** Persona, conhecimento e skill são só Markdown, mas mudam o comportamento de forma previsível porque dizem *quando* e *como* agir.
- **O registro no `AGENTS.md` é o que liga a skill.** Sem a linha na tabela, o agente não sabe quando usá-la.
- **Contexto muda o risco.** A mesma falha pode ser crítica ou irrelevante; por isso a skill obriga a perguntar antes de classificar.

Ideias para evoluir:

- Uma skill de **testes de segurança** para o próprio laboratório.
- Uma skill que monte uma **trilha de estudos em cibersegurança**.
- Testar a skill com outros cenários: configuração insegura, problema de infraestrutura.
- Levar a revisão para o fluxo de desenvolvimento (**DevSecOps**), analisando cada alteração antes da produção.

---

## 🙏 Créditos

Baseado no [DIO Agent](https://github.com/digitalinnovationone/dio-agent), da [DIO](https://dio.me). Especialização em segurança feita por [Robson](https://github.com/robsonlsgai) para a Formação Cybersecurity.
