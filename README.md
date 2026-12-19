# Correção de SQL Injection usando o Hermes-Agent (`agent/app.py`)

Atividade prática de AppSec com o **Hermes Agent** no projeto `dio-agent-main` (VS Code), cobrindo desde a criação do `app.py` vulnerável até a validação final da correção.

## O que foi feito

1. Criação do arquivo `agent/app.py` dentro da pasta `agent`.
2. Escrita da função `fazer_login(usuario, senha)` vulnerável a **SQL Injection** (interpolação direta via *f-string* no SQLite).
3. Após instalar o Hermes, solicitação de verificação/auditoria do código (`hermes1`).
4. Após a explicação da falha, solicitação de correção do arquivo (`hermes2`).
5. Revisão das alterações aplicadas no código (consulta parametrizada com *placeholders* nomeados `:usuario` e `:senha`, além de `try/finally` para fechar a conexão).
6. Confirmação final com o Hermes sobre a mitigação da falha (`hermes3`).

## Evidências e Resumo Técnico

- **Vulnerabilidade inicial (`hermes1`):** SQL Injection (**CWE-89**) na consulta `SELECT * FROM usuarios WHERE username = '{usuario}' AND password = '{senha}'`, mapeada no **MITRE ATT&CK** como **T1190** (*Exploit Public-Facing Application*) caso o login fique exposto externamente.
- **Correção aplicada (`hermes2`):** Troca para *placeholders* nomeados (`:usuario` e `:senha` passados separadamente ao `cursor.execute`) e fechamento garantido da conexão com `try/finally`.
- **Confirmação final (`hermes3`):** O Hermes confirmou que o SQL Injection foi mitigado na consulta analisada, reforçando que a proteção depende de manter a parametrização.

## Riscos Residuais e Próximos Passos

- Comparação direta da senha com a coluna `password` (migrar para *hash* com *salt* em cenários reais).
- Uso de caminho relativo para `banco_de_dados.db` (depende do diretório de execução).
- Execução manual de testes e validação de sintaxe (`python -m py_compile .\agent\app.py`), já que verificações automáticas sofreram bloqueio/*timeout* durante a sessão.

## Evidências e Resumo Técnico

- **Vulnerabilidade inicial (`hermes1`):** SQL Injection (**CWE-89**) na consulta de autenticação, mapeada no **MITRE ATT&CK** como **T1190** (*Exploit Public-Facing Application*) caso o *login* fique exposto externamente.
- **Correção aplicada (`hermes2`):** Troca para *placeholders* nomeados (`:usuario` e `:senha` passados separadamente ao `cursor.execute`) e bloco `try/finally` para garantir o encerramento da conexão SQLite.
- **Confirmação final (`hermes3`):** O Hermes confirmou que o SQL Injection foi mitigado na consulta analisada, reforçando que a proteção depende de manter a parametrização.

## Prints do Fluxo

- **Diagnóstico inicial:**
  ![hermes1](Images/hermes1.png)
- **Código atualizado e revisão:**
  ![hermes2](Images/hermes2.png)
- **Confirmação final da mitigação:**
  ![hermes3](Images/hermes3.png)


# Parte 2 — Especialização do Hermes Agent em Análise de Vulnerabilidades

## Especialização e Motivo

O agente recebeu especialização em **Segurança da Informação / análise defensiva de vulnerabilidades** com postura de mentor educacional para ensinar como profissionais raciocinam durante a triagem (entender cenário, explicar risco, investigar, recomendar melhorias e verificar o aprendizado), em vez de apenas apontar falhas ou entregar correções sem contexto.

## Arquivos Criados e Alterados

### 1. Skill `vulnerability-analysis` (`skills/vulnerability-analysis/`)

- **`README.md`:** criado com o resumo da skill (objetivo voltado a conceitos de segurança, identificação de riscos, impacto e boas práticas de correção; fluxo em 5 passos: entender o cenário, coletar informações, explicar o risco, apresentar melhorias e ensinar prevenção).
- **`SKILL.md`:** criado com:
  - *Frontmatter* (`name: vulnerability-analysis` e `description` defensiva/didática).
  - Propósito e gatilhos de uso (`# Quando usar`: vulnerabilidades, CVEs, falhas, avaliação de servidor, riscos, melhorias e análise defensiva).
  - Processo em 6 etapas (`# Processo`):
    1. Entenda o cenário (perguntar sistema, estudo/produção, tecnologia e comportamento; não assumir dados ausentes).
    2. Explique o conceito (o que é, por que ocorre e qual princípio de segurança afeta).
    3. Analise o risco (vulnerabilidade identificada, impacto, probabilidade e severidade: Baixa, Média, Alta, Crítica).
    4. Mostre como profissionais investigam (versões, configurações, logs, serviços expostos e boas práticas, explicando o objetivo).
    5. Recomende melhorias (medidas defensivas e justificativas).
    6. Verifique o aprendizado (pergunta de encerramento).
  - Formato padronizado de resposta (`Resumo`, `Conceito`, `Impacto`, `Investigação`, `Correção`, `Aprendizado`).
  - Regras éticas (`# Regras`: nunca incentivar ataques a sistemas reais, fornecer instruções de invasão ou tratar hipótese como certeza; sempre ensinar defesa, explicar raciocínio, incentivar laboratório e pensamento crítico).

### 2. `persona.md`

- Adicionada a seção `# Especialização em Segurança`, mantendo o papel de mentor educacional com base em Segurança da Informação para explicar conceitos, fazer perguntas antes de responder e orientar boas práticas defensivas.

### 3. `AGENTS.md`

- Adicionada dentro de `## Skills` a subseção `## Security Skills`, vinculando `vulnerability-analysis` e os gatilhos de uso (vulnerabilidades, riscos, falhas de segurança, boas práticas e análise defensiva).

  
## Estrutura do repositório

```text
sql-security-ia-hermes-agent/
├── Images/                      # Capturas de ecrã e evidências visuais
├── vulnerability-analysis/        # Skill defensiva enviada na raiz do repositório
│   ├── README.md                # Resumo, objetivo e fluxo em 5 passos
│   └── SKILL.md                 # Frontmatter, gatilhos, 6 etapas e regras éticas
├── README.md                    # Documentação consolidada do projeto
├── app.py                       # Script/cenário de laboratório analisado
└── security-basics.md           # Base de conceitos de segurança
```
