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
