# Evidência 1 — análise do `lab/app.py` (SQL Injection)

Rodei o agente no Hermes, dentro da pasta do projeto, com a skill
`vulnerability-analysis` registrada no `AGENTS.md`.

**Prompt enviado (com o contexto que o desafio pede):**

```
Sou especialista em AppSec e quero revisar o login deste projeto.
Leia lab/app.py, encontre a falha, explique como ela é explorada, cite a
técnica do MITRE ATT&CK e reescreva o código. Contexto: é um app de
laboratório, em SQLite, rodando na minha máquina — nada exposto na internet.
```

**Comando:**

```bash
cd ~/Curso\ DIO/GuardIA
hermes -z "<prompt acima>" --yolo
```

**Resposta do agente:**

# Análise de segurança — login do GuardIA

## A falha

**SQL Injection no login** — `lab/app.py`, linha 50, função `autenticar()`:

```python
query = "SELECT id, usuario FROM usuarios WHERE usuario = '" + usuario + "' AND senha = '" + senha + "'"
```

O que a pessoa digita é colado dentro do texto do SQL antes do execute. Ou seja: entrada não volta como **dado**, volta como **código SQL**. Classe: CWE-89 (SQL Injection) / OWASP A03 (Injection).

## Como ela é explorada

Rodei o laboratório pra você ver. Os três payloads do arquivo `CASOS` funcionam assim:

| Payload digitado | O que acontece no SQL | Resultado real |
|---|---|---|
| `' OR 1=1 -- ` | Fecha a aspa, cria tautologia, `--` comenta a checagem de senha | Logado como **admin sem senha nenhuma** |
| `admin' -- ` | Commenta o resto da query | Logado como admin |
| `' UNION SELECT id, senha FROM usuarios-- ` | Segunda query que devolve a coluna senha | Login que **vaza o hash/texto das senhas** |

Saída que eu obtive rodando `python3 lab/app.py`:

```
"' OR 1=1 -- "        'qualquer'    logado como admin (id 1)
"admin' -- "          'qualquer'    logado como admin (id 1)
"' UNION SELECT ..."  'qualquer'    logado como senha-forte-123 (id 1)
```

Pré-condição: nenhuma. Qualquer pessoa que digite no campo de login explora. O pior desfecho plausível: ler todas as linhas da tabela, inclusive a coluna de credencial. A integridade fica contida porque `sqlite3.execute()` roda uma statement por vez — não dá pra empilhar `UPDATE`/`DELETE` por essa porta.

## MITRE ATT&CK

- **T1190 — Exploit Public-Facing Application**: é a técnica canônica do SQLi num login (tática Initial Access). Aqui o "público" é o seu próprio terminal; se esse app um dia for exposto, T1190 passa a valer direto.
- Os payloads acima exercitam ainda **T1078 — Valid Accounts** (o login furado age como conta legítima) e **T1005/T1213 — Collection from Data Repository** (o UNION lê o banco direto).

## A correção

Direção primeiro: **valor nunca entra no texto do SQL; entra em tupla de parâmetros.** O SQLite faz o bind e o que você digita vira literal, sempre.

Antes (linha 50):
```python
query = "SELECT id, usuario FROM usuarios WHERE usuario = '" + usuario + "' AND senha = '" + senha + "'"
return con.execute(query).fetchone()
```

Depois:
```python
query = "SELECT id, usuario FROM usuarios WHERE usuario = ? AND senha = ?"
return con.execute(query, (usuario, senha)).fetchone()
```

Isso é exatamente o que `lab/app_seguro.py` já implementa — e ele traz um detalhe que vale enxergar: em `listarUsuarios()` o `ORDER BY` **não** aceita placeholder (tabela não é valor), então a proteção lá é whitelist, não parâmetro. Correção na fonte (parametrizar) > escapatória; e onde o parâmetro não alcança, whitelist.

## Validação

Rodei `python3 lab/app_seguro.py`: os três payloads de injeção agora retornam **negado** (viraram dado literal), os dois logins legítimos continuam OK — "Todos os casos se comportaram como esperado." Achado mitigado. O que continua de pé: senha em texto claro no seed (aceitável em lab; em produção, hash — OWASP A02) e a query sem limite de tentativas (T1110/Brute Force, só teórico num app local).

---

## Relatório de análise — lab/app.py

**Data:** 2026-12-17 | **Alvo:** `lab/app.py` (função `autenticar`) | **Contexto:** laboratório, SQLite local, sem exposição à internet

| ID | Título | Classe | Local | CID | Prob. | Sev. | ATT&CK |
|----|--------|--------|-------|-----|-------|------|--------|
| VUL-01 | SQL Injection no login | CWE-89 / OWASP A03 | lab/app.py:50 | C | 5 | 4.5 (Média) | T1190, T1078, T1005 |

### VUL-01 — SQL Injection no login
- **Evidência:** `lab/app.py:50` — concatenação de `usuario` e `senha` dentro do texto do SELECT.
- **Exploração:** `' OR 1=1 -- ` loga como admin sem senha; `UNION SELECT id, senha` vaza a coluna de credenciais. Confirmado rodando os dois arquivos do lab.
- **Impacto:** Confidencialidade — leitura de toda a tabela via UNION. Integridade contida (single-statement). Disponibilidade intocada.
- **Probabilidade:** 5 — payload de uma linha, qualquer entrada no formulário explora, sem pré-condição.
- **Severidade:** 4.5 (Média) — exploração trivial, mas dado de teste, uso local e leitura: o contexto de lab derruba a nota do 7+ que elateria num app exposto.
- **Correção (mínima):** query parametrizada com `?` + tupla de valores (aplicada e validada em `lab/app_seguro.py`).
- **Hardening:** senha com hash em produção (A02); whitelist quando o placeholder não alcança (identificador/ORDER BY); limite de tentativas de login.
- **Validação:** re-executado — `' OR 1=1 --` agora negado, logins legítimos intactos.

**Resumo:** 0 crítica, 0 alta, 1 média, 0 baixa — resolver primeiro VUL-01 (única falha explorável), e ela já está mitigada no arquivo de validação.

Se quiser, o próximo passo natural é eu transformar isso num exercício: você corrige uma query nova (por exemplo, uma busca com `LIKE`) aplicando a mesma regra, e eu reviso.
