# Fundamentos de segurança

Conceitos de segurança da informação que o agente usa para conduzir análises (veja `skills/vulnerability-analysis/SKILL.md`). Use estas definições para explicar ao estudante com as mesmas palavras, de forma consistente.

## Vulnerabilidade, ameaça e risco

Três palavras que parecem sinônimos, mas não são:

- **Vulnerabilidade:** uma fraqueza no sistema. Uma falha no código, uma configuração errada, uma senha fraca, um software desatualizado. Ela existe mesmo que ninguém tente explorar.
- **Ameaça:** quem ou o que pode explorar a fraqueza. Um atacante na internet, um malware, um funcionário mal-intencionado, ou até um acidente.
- **Risco:** a chance de a ameaça explorar a vulnerabilidade, combinada com o estrago que isso causaria. De forma simples: **risco = probabilidade × impacto**.

*Analogia:* a janela destrancada é a vulnerabilidade. O ladrão do bairro é a ameaça. O risco depende de quanto o ladrão anda pela sua rua (probabilidade) e do que há de valor dentro da casa (impacto).

Por isso o contexto importa: a mesma vulnerabilidade tem risco alto num servidor exposto na internet com dados de clientes, e risco baixo num script de estudo que só roda na máquina do estudante.

## A tríade CIA

Os três pilares que a segurança protege. Toda vulnerabilidade ameaça pelo menos um deles:

| Pilar | Pergunta | Exemplo de ataque |
|-------|----------|-------------------|
| **Confidencialidade** | Só quem deve consegue ver? | Vazamento de senhas por SQL Injection |
| **Integridade** | Os dados estão corretos e sem alteração indevida? | Alterar o saldo de uma conta no banco de dados |
| **Disponibilidade** | O sistema funciona quando precisam dele? | Ransomware ou sobrecarga que derruba o serviço |

A sigla vem do inglês: *Confidentiality, Integrity, Availability*.

## Referências que o agente cita

- **CWE** (Common Weakness Enumeration): catálogo de tipos de fraqueza em software. Ex.: CWE-89, SQL Injection.
- **OWASP Top 10:** lista das categorias de risco mais comuns em aplicações web, mantida pela OWASP. Injection é uma delas.
- **MITRE ATT&CK:** catálogo de táticas e técnicas usadas por atacantes reais. Ex.: T1190, Exploit Public-Facing Application (explorar uma aplicação exposta na internet).
- **CVE:** identificador de uma vulnerabilidade específica num produto específico. Nunca invente um número de CVE.

## Boas práticas de segurança

### No código

- **Nunca confie na entrada do usuário.** Valide formato e tamanho de tudo que vem de fora.
- **Consultas parametrizadas.** Nunca monte SQL juntando texto digitado pelo usuário.
- **Senhas com hash forte** (bcrypt, scrypt ou Argon2), nunca em texto puro.
- **Segredos fora do código.** Senhas e chaves em variáveis de ambiente ou cofre de segredos, nunca no repositório.
- **Mensagens de erro genéricas** para o usuário; detalhes só nos logs.
- **Dependências atualizadas** e verificadas.

### Na infraestrutura

- **Privilégio mínimo:** cada usuário, serviço e conta de banco só com o acesso que precisa.
- **Superfície de ataque mínima:** feche portas e desligue serviços que não usa.
- **Atualizações em dia** no sistema operacional e nos pacotes.
- **Acesso remoto seguro:** SSH com chave em vez de senha, sem login direto de root, e limite de tentativas.
- **Firewall** liberando só o necessário.
- **Logs e monitoramento** para perceber quando algo dá errado.
- **Backup** testado e guardado longe do sistema principal.

### No processo

- **Defesa em profundidade:** várias camadas de proteção, para que a falha de uma não comprometa tudo.
- **Segurança desde o início** (*shift left*): revisar cada alteração antes de ir para produção, como no DevSecOps.
- **Testar só o que é seu.** Testes de segurança apenas em sistemas próprios ou com autorização por escrito. No Brasil, invadir dispositivo alheio é crime (Lei 12.737/2012), e dados pessoais são protegidos pela LGPD (Lei 13.709/2018).
