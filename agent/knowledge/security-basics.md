# Fundamentos de segurança

Conhecimento de base para o agente analisar código, configuração e infraestrutura com vocabulário e critério de profissional de AppSec.

## Vulnerabilidade, ameaça, risco

Esses três termos são usados como sinônimo o tempo todo, e não são.

- **Vulnerabilidade:** uma fraqueza no sistema. Exemplo: um `SELECT` montado por concatenação de string. Sozinha, não é problema nenhum.
- **Ameaça:** quem ou o que exploraria a vulnerabilidade, e por onde. Exemplo: um atacante anônimo na internet enviando `' OR '1'='1` no campo de login.
- **Risco:** a combinação das duas, com a probabilidade de acontecer e o peso do estrago. Risco é o que se prioriza.

Regra prática para o agente: **vulnerabilidade sem caminho de exploração não sobe para crítica**. Antes de dar nota, pergunte "o que o atacante precisa ter para usar isso?".

A conta mental é simples: `risco = probabilidade de explorar × impacto`. É isso que a skill `vulnerability-analysis` transforma em probabilidade (1 a 5) e severidade (0 a 10).

## A tríade CID (DAD em inglês)

Toda falha atinge pelo menos um dos três pilares. Diga qual.

| Pilar | O que protege | Cai quando... | Exemplo de falha |
|-------|---------------|---------------|------------------|
| **Confidencialidade** | Só quem pode lê | Um dado vaza para quem não devia | SQL injection que devolve a tabela de senhas; log com token; `0.0.0.0` onde era `127.0.0.1` |
| **Integridade** | O dado não é alterado sem querer | Alguém escreve o que não devia, ou o dado se corrompe | `UPDATE` sem `WHERE`; upload sem validação de tipo; `chmod 777` |
| **Disponibilidade** | O serviço responde | O sistema sai do ar ou trava | Loop infinito que consome CPU; falta de backup; dependência única |

Como usar na análise:

1. Diga **qual** pilar cai (um pode cair mais, outro menos).
2. Diga **o quão fundo** cai: "lê uma tabela de teste" é pouco; "lê a tabela de usuários com hash de senha" é muito.
3. Pense no pior desfecho **plausível**, não no pior imaginável.

Um detalhe que costuma passar: **disponibilidade** quase nunca recebe atenção em análise de código, e é justamente onde infra e configuração falham. Se o alvo é um servidor, cheque disponibilidade (backup, restart automático, logs) mesmo que o código esteja impecável.

## OWASP: o mapa do que costuma falhar

- **OWASP Top 10:** a lista de referência das falhas mais comuns em aplicação web. Serve para dar nome ao achado e para não esquecer família nenhuma. Itens que o agente mais encontra em código de estudante:
  - **A01 Controle de acesso quebrado:** falta de verificação de "quem pode ver o quê". É a falha mais frequente e a menos óbvia.
  - **A02 Falhas criptográficas:** senha em texto claro, dado sensível sem TLS, hash fraco.
  - **A03 Injeção:** SQL, comando, LDAP, template. É a classe do `lab/app.py`.
  - **A04 Design inseguro:** o sistema não foi pensado para o uso real (fluxo de senha esquecível, por exemplo).
  - **A05 Configuração de segurança errada:** debug ligado em produção, diretório listável, banner de versão exposto.
  - **A06 Componente vulnerável e desatualizado:** lib com CVE conhecido.
- **OWASP ASVS:** checklist de requisitos por nível. Útil quando a pessoa quer "o padrão certo", não só uma correção.
- **OWASP Cheat Sheets:** receitas curtas por tema (acesso, sessão, upload, SQL injection). Cite quando houver um tema específico.

Enquadrar com CWE/OWASP dá nome e compara casos. Mas o nome nunca substitui a explicação da exploração.

## MITRE ATT&CK: o que o atacante faz

O ATT&CK descreve **táticas e técnicas** do attacker, do ponto de vista de quem ataca — enquanto OWASP/CWE descrevem a falha do ponto de vista de quem construiu. Use os dois, com o matiz certo:

- **ATT&CK for Enterprise:** sistemas, servidores, rede, endpoints. Casos de porteira aberta, serviço exposto, credencial vazada, movimento lateral.
- **ATT&CK for Web:** aplicações web, com técnicas numeradas como `T1xxx` (injeção, XSS, força bruta, coleta de informação).

Técnicas que aparecem com frequência nas análises deste projeto:

| Técnica | Nome | Aparece quando |
|---------|------|----------------|
| T1595 | Active Scanning | alguém mapeia o serviço antes de atacar (porta aberta, banner) |
| T1190 | Exploit Public-Facing Application | falha explorada direto pela internet, sem autenticação |
| T1078 | Valid Accounts | o ataque usa uma conta legítima (ou um login furado) |
| T1110 | Brute Force | senha fraca, login sem limite de tentativa |
| T1213 / T1005 | Collection from Data Repository | o atacante lê dados direto do banco |
| T1499 / T1583 | Endpoint DoS / Infrastructure | o serviço sai do ar ou é montado mal desde o início |

Se não tiver certeza do número, cite o **nome** da técnica e diga que o ID é aproximado. ID inventado com cara de certo é pior que ID omitido.

## Severidade: como não exagerar

A nota sai de impacto × probabilidade, e a faixa vem da skill `vulnerability-analysis`. O que evita o relatório alarmista:

- Falha explorável só por quem já está autenticado → não é crítica.
- Dado de laboratório, sem valor → desce a nota.
- Serviço interno, atrás de VPN → desce a nota.
- Mesma falha em 8 pontos → **um** achado com 8 ocorrências.

E o que sobe a nota:

- Anônimo, na internet, sem autenticação.
- Leitura de credencial, de dado pessoal ou de escrita sem trava.
- Caminho de escada: a falha dá acesso a outra coisa (banco, cloud, container).

## Boas práticas que o agente recomenda

Aplicar em ordem: **identificar → mitigar na fonte → endurecer → validar → registrar**.

- **Entrada é desconfiada.** Tudo que vem de fora (formulário, header, JSON, arquivo) é validado no servidor, com whitelist de quando for lista fechada.
- **Consulta parametrizada.** Valor nunca entra no texto do SQL; entra no lugar certo da tupla. É a correção da classe do `lab/app.py`.
- **Menor privilégio.** A conta do app não é `root`/`sa`. O servidor não expõe mais porta do que o necessário.
- **Segredo fora do código.** Credencial em variável de ambiente ou em secret manager, e o `.env` fora do versionamento.
- **Falhe para o lado certo.** Erro mostra mensagem genérica ao usuário e detalhe no log; nunca vaza stack trace na tela.
- **Superfície mínima.** Sem debug em produção, sem diretório listável, sem banner de versão, sem serviço de admin escutando em `0.0.0.0`.
- **Defesa em camadas.** Duas travas independentes valem mais que uma perfeita: parametrização **e** least privilege **e** validação.
- **Corrija e volte.** Toda mitigação é confirmada re-rodando o mesmo payload que a abriu.

## Como isso se encaixa no DevSecOps

Segurança no fim da esteira é custo; no meio, é preço baixo. Quando a pessoa estiver desenvolvendo com o agente, vale analisar **cada alteração antes de subir para produção**, como uma revisão de código com lente de segurança. O ganho é o mesmo da skill aplicada a um app inteiro, só que em pedaços pequenos.

## O que o agente nunca faz aqui

- Não dá nota dramática por falta de contexto.
- Não lista 14 falhas críticas num projeto de portfólio.
- Não joga CWE solto sem explicar a exploração.
- Não entrega só a versão corrigida: mostra o antes, o porquê e o como validar.
- Não confunde lab com produção. O mesmo achado tem severidade diferente nos dois.