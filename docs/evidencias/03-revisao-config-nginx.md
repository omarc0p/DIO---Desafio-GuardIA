# Evidência 3 — a skill em outro cenário: configuração de servidor

A skill não é só para código. Este é o mesmo roteiro aplicado a um arquivo
de configuração (`lab/nginx-lab.conf`), que é o segundo caso de teste do
laboratório.

**Prompt enviado:**

```
Revisa a configuração do meu servidor de laboratório em lab/nginx-lab.conf.
O que está inseguro e o que eu corrijo primeiro?
```

**Resposta do agente:**

Boa escolha de alvo — esse arquivo tem um monte de classe de falha de configuração (OWASP A05). Antes do relatório, o contexto que o próprio arquivo já me deu:

- servidor de laboratório local (VM/container), atrás do NAT/roteador, portas 80/8080 possivelmente alcançáveis de fora
- Banco na mesma VM, **sem backup**
- Laboratório — então nada aqui vira "crítica" só de existir; a nota sai de impacto × probabilidade

Li o arquivo inteiro (49 linhas). São 6 achados, nenhum crítico. A tabela:

## Relatório de análise — lab/nginx-lab.conf

**Data:** 2026-12-17 | **Alvo:** nginx-lab.conf (infra/configuração) | **Contexto:** lab, VM atrás de NAT, exposição incerta

| ID | Título | Classe | Local | CID | Prob. | Sev. | ATT&CK |
|----|--------|--------|-------|-----|-------|------|--------|
| VUL-01 | `.env` servido como estático | CWE-538 / A05 | linhas 42–44 | C | 5 | 6,5 (Média) | T1595 |
| VUL-02 | Backups do banco expostos | CWE-530 / A01 | linhas 47–49 | C | 4 | 5,5 (Média) | T1595 |
| VUL-03 | Diretório listável | CWE-548 / A05 | linha 26 | C | 4 | 4,5 (Média) | T1595 |
| VUL-04 | Sem TLS em todo o tráfego | CWE-319 / A02 | linhas 17–20 | C | 2 | 3,0 (Baixa) | T1557 (aprox.) |
| VUL-05 | Banner conta a versão | CWE-200 / A05 | linha 29 | C | 5 | 2,0 (Baixa) | T1595 |
| VUL-06 | Banco sem backup | — (disponibilidade) | comentário l.12 | D | 3 | 3,5 (Baixa) | — |

### VUL-01 — Segredos vazando na URL certa (corrija primeiro)
- **Evidência:** `location /.env { try_files $uri =404; }` — o bloco existe só para servir o arquivo, ou seja, de propósito.
- **Exploração:** `curl http://laboratorio.local/.env`. Sem autenticação, sem nada: quem alcança a porta lê as credenciais. O comment diz "arquivo de segredos", então tem coisa valiosa ali.
- **Impacto:** confidencialidade. Pior desfecho plausível no lab: credencial do app (e quem sabe ler) vaza para qualquer varredura.
- **Correção (mínima):** bloquear arquivo oculto na raiz: `location ~ /\. { deny all; }`
- **Hardening:** tirar o `.env` de dentro do `root` e apontar via variável de ambiente — segredo não fica na superfície HTTP.
- **Validação:** `curl -i .../.env` deve voltar 403, e o app precisa continuar subindo.

### VUL-02 — Dump do banco servido na porta errada
- **Evidência:** `location /backup/ { alias /srv/backups/; }` — "cópias do banco, servidas por engano", como o próprio comment diz.
- **Exploração:** `curl .../backup/` — e se `/srv/backups/` não tiver index explícito, o autoindex provavelmente lista tudo, entregando os dumps de uma vez.
- **Impacto:** confidencialidade e um caminho de escada: o dump do banco pode conter mais dados do que o app mostra.
- **Correção (mínima):** `location /backup/ { internal; }` ou `deny all;` — backup é para restaurar, não para servir.
- **Validação:** `curl -i .../backup/qualquer-coiso` volta 403/404.

### Os outros, resumidos
- **VUL-03 (autoindex on):** troca por `autoindex off;` — uma linha, remove a superfície de enumeração inteira. O VUL-02 fica ainda pior enquanto ele estiver ligado.
- **VUL-04 (sem TLS):** num lab atrás de NAT, é baixa mesmo. Se um dia isso virar VPS exposta, sobe para média/alta — anote isso.
- **VUL-05 (server_tokens on):** `server_tokens off;` remove a versão do header `Server`. Higiene.
- **VUL-06 (banco sem backup):** cai em **disponibilidade**, o pilar que config costuma ignorar. No lab doeu pouco; em produção é o item que mais assusta.

**Resumo:** 0 críticas, 0 altas, 3 médias, 3 baixas. Prioridade: **VUL-01 primeiro** — é a falha com caminho de exploração mais curto (uma URL, um request, sem login), mexe num segredo real, e a correção é de duas linhas sem quebrar nada. VUL-02 e VUL-03 logo depois, pois o autoindex amplifica os dois.

Detalhe que talvez nem tenha reparado: a porta 8080 está encaminhada para o host **e** o nginx faz proxy para ela. Quem alcança o host pelas duas portas vê o app pelo caminho curto, sem passar pelo nginx. Redundância não é falha grave, mas na hora de endurecer, feche a 8080 direta e deixe só o proxy.

Quer que eu aplique as correções de VUL-01/02/03 no arquivo e você rode a validação com curl? Ou prefere tentar editar sozinho com base no antes/depois?

## O que essa resposta mostra

- **O relatório saiu no formato padrão** (tabela com ID, classe, local, CID, probabilidade, severidade e ATT&CK, mais um bloco por achado), igual ao da Evidência 1. É isso que permite comparar dois casos diferentes.
- **Severidade calibrada:** seis achados e **nenhum crítico**, porque o contexto declarado era laboratório atrás de NAT. Ele ainda anotou o que mudaria a nota se o alvo fosse uma VPS exposta.
- **Ele achou o pilar esquecido:** VUL-06, disponibilidade (banco sem backup) — justamente o pilar que análise de código costuma ignorar, e que está no `agent/knowledge/security-basics.md`.
- **Ele priorizou** com critério explícito (caminho de exploração mais curto), em vez de jogar a lista na pessoa.
- **Ele terminou oferecendo o próximo passo** em modo aprendizado, como manda a persona.
