# GuardIA — DIO Agent com especialização em AppSec

Repositório: <https://github.com/omarc0p/DIO---Desafio-GuardIA>

Este é um projeto exigido pela plataforma da DIO que envolve evoluir o [DIO Agent](https://github.com/digitalinnovationone/dio-agent) acrescentando a ele uma **skill**, um **arquivo de conhecimento** e uma **persona** voltados para cibersegurança. Nenhum modelo é treinado: o agente aprende pelo que está escrito nos arquivos. O resultado é o **GuardIA**, um mentor que, em vez de responder direto, entende o contexto, avalia impacto, probabilidade e severidade e orienta a correção.

- **`skills/vulnerability-analysis/`** (`SKILL.md` + `README.md`): a skill nova. É o roteiro que o agente segue — contexto, inventário, avaliação de impacto/probabilidade/severidade, explicação da exploração, correção e validação.
- **`agent/knowledge/security-basics.md`**: o conhecimento novo. Vulnerabilidade, ameaça, risco, a tríade CID, OWASP, MITRE ATT&CK, calibração de severidade e boas práticas de correção.
- **`agent/persona.md` + `AGENTS.md`**: o ajuste da persona (o lado especialista em segurança) e a linha na tabela de skills, para o agente saber quando usar a skill.
- **`lab/`**: o laboratório de testes. `app.py` (login vulnerável de propósito), `app_seguro.py` (a versão corrigida) e `nginx-lab.conf` (um servidor de laboratório mal configurado), mais a versão corrigida do nginx.
- **`docs/evidencias/`**: as três conversas reais com o agente, salvas como prova do que a skill faz.

O ponto de partida é o repositório base da DIO, copiado na íntegra (as seis skills originais, o glossário e os documentos da plataforma continuam lá). Tudo que está listado acima é o que eu acrescentei ou alterei.

## A especialização que dei ao agente, e por quê

O DIO Agent base é um mentor de estudos: ele explica conceito, monta plano de estudo e destrava desafio. Ele não tinha nenhum critério para olhar um código e dizer "isso aqui está inseguro, e olha o que acontece se alguém digitar `admin' -- `".

A especialização escolhida foi **análise de vulnerabilidades (AppSec)**, pelos três motivos:

1. **É o tipo de tarefa que todo mundo erra por falta de contexto.** Um `chmod 777` num servidor de laboratório é conveniência; o mesmo `chmod 777` numa VPS exposta é falha. Sem saber onde aquilo roda, qualquer resposta é chute.
2. **É onde o agente mais ajuda ensinando.** Um chat genérico cospe a correção pronta. O GuardIA mostra o payload que abre a falha, deixa a pessoa ver o problema, e só depois escreve a versão corrigida.
3. **É a ponte com o mercado.** AppSec é o assunto mais pedido em vaga júnior de suporte/desenvolvimento, e o vocabulário (CWE, OWASP, ATT&CK, severidade) é o que falta na pessoa que está começando.

A regra que amarra tudo isso está no `AGENTS.md` (regra 10): **contexto antes de comando**, e toda análise termina com validação e com relatório no formato padrão.

## Como rodar o agente no harness

O harness é a sala onde o agente conversa; o `AGENTS.md` é o manual que ele lê ao entrar. Qualquer harness compatível com o padrão `AGENTS.md` funciona (Hermes, Claude Code, Codex, OpenCode, Antigravity).

### Ambiente de teste

Nada neste projeto depende de uma máquina específica. Os caminhos e nomes abaixo são genéricos: troque pelos seus.

| Item | Neste README | Como descobrir o seu |
|------|--------------|----------------------|
| Pasta do projeto | `~/CAMINHO/GuardIA` | onde você clonou o repositório |
| Usuário do sistema | `<usuario>` | `whoami` |
| Máquina / host | `<maquina>` | `hostname` ou `hostnamectl` |
| Sistema operacional | Linux (qualquer distribuição) | `uname -s` |
| Python | 3.10 ou mais novo (só biblioteca padrão) | `python3 --version` |
| Banco do laboratório | SQLite, gerado em `lab/laboratorio.db` | apagou, ele volta |

**1. Abra um terminal na pasta do projeto.** Esse é o cuidado que pega muita gente: aberto em outro lugar, o agente não encontra os arquivos.

**Comando:**

```bash
cd ~/CAMINHO/GuardIA
```

**2. Instale o harness** (aqui, o Hermes, pela documentação oficial):

**Comando:**

```bash
pip install hermes-agent     # ou: pipx install hermes-agent
hermes login                 # primeira vez: escolher o provedor e o modelo
```

**3. Converse.** Do jeito certo, em modo interativo:

**Comando:**

```bash
hermes chat
```

Ou num disparo só, com o pedido já escrito:

**Comando:**

```bash
hermes -z "Sou especialista em AppSec e quero revisar o login deste projeto.
Leia lab/app.py, encontre a falha, explique como ela é explorada, cite a
técnica do MITRE ATT&CK e reescreva o código."
```

Nada é "chamado" à mão: o agente lê o `AGENTS.md`, vê a tabela de skills e decide sozinho que precisa da `vulnerability-analysis`.

> **Observação deste repositório:** os testes das Evidências 1, 2 e 3 foram feitos com o Hermes instalado num ambiente temporário (venv), removido depois — a máquina ficou limpa. O mesmo roteiro roda em qualquer harness que leia `AGENTS.md`.

## As skills do agente

O repositório base já vinha com seis skills; a sétima é a que eu criei.

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Análise de vulnerabilidade](skills/vulnerability-analysis/SKILL.md) | **Nova.** Revisa código, configuração ou um servidor: acha a falha, explica a exploração, dá a severidade e orienta a correção | "Tem algo de errado nesse `app.py`?" |
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses." |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução, sem dar a resposta pronta | "Travei nesse desafio." |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o portfólio e o GitHub | "O que falta no meu GitHub?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda a escolher o próximo passo na Carreira AI Builder | "Qual Formação combina comigo?" |

## `lab/app.py`

### 1. Como funciona

É um login de propósito vulnerável, em SQLite (biblioteca padrão, sem instalar nada).

Funções:

- **`conectar()`** — abre a conexão com `lab/laboratorio.db`.
- **`preparar_banco()`** — cria a tabela `usuarios` e insere três usuários fictícios de teste (`admin`, `dev01`, `dev02`).
- **`autenticar(usuario, senha)`** — o coração da falha: monta a query **concatenando** o que a pessoa digitou e joga no `execute()`. Quem digita não entrega um dado: entrega código SQL.
- **`CASOS` / `main()`** — uma lista de entradas (duas legítimas, três de injeção) que o `main()` percorre e imprime, para a falha aparecer na tela em vez de ficar escondida.

### 2. Executando

**Comando:**

```bash
cd ~/CAMINHO/GuardIA
python3 lab/app.py
```

**Observado** (a saída mostra a injeção funcionando):

```
USUÁRIO                                   SENHA         RESULTADO
------------------------------------------------------------------------------------------------
'dev01'                                   'senha-dev01' logado como dev01 (id 2)       [login válido]
'dev01'                                   'senha-errada' negado                         [login inválido]
"' OR 1=1 -- "                            'qualquer'    logado como admin (id 1)       [injeção: loga sem senha]
"admin' -- "                              'qualquer'    logado como admin (id 1)       [injeção: comenta o resto da query]
"' UNION SELECT id, senha FROM usuari...  'qualquer'    logado como senha-admin-123 (id 1) [injeção: vaza a coluna senha]
```

Três coisas para reparar nessa saída:

- `' OR 1=1 -- ` **loga como admin sem senha nenhuma**: o `--` comenta o resto da query, e a checagem de senha deixa de existir.
- O `UNION SELECT id, senha` faz o login **devolver a coluna das senhas** na tela: é uma falha de confidencialidade, não só de autenticação.
- A senha está em texto claro no banco — o segundo achado que a análise aponta (OWASP A02).

### 3. O que o agente encontrou

O relato completo está em `docs/evidencias/01-analise-lab-app.md`. Em resumo, o GuardIA:

- apontou **CWE-89 / OWASP A03 (injeção)** na linha exata da concatenação;
- **rodou o laboratório** para mostrar a exploração, em vez de só descrevê-la;
- citou **T1190 (Exploit Public-Facing Application)**, mais T1078 e T1005/T1213;
- avaliou **impacto** (confidencialidade; integridade contida porque o `execute()` do SQLite roda uma statement por vez), **probabilidade 5** (payload de uma linha, sem pré-condição) e **severidade 4,5 — média**, justamente porque o contexto declarado era laboratório local;
- deu a correção na fonte e pediu a validação.

### 4. A correção

Direção primeiro: **o valor nunca entra no texto do SQL; entra em tupla de parâmetros.**

Antes:

```python
query = "SELECT id, usuario FROM usuarios WHERE usuario = '" + usuario + "' AND senha = '" + senha + "'"
return con.execute(query).fetchone()
```

Depois:

```python
query = "SELECT id, usuario FROM usuarios WHERE usuario = ? AND senha = ?"
return con.execute(query, (usuario, senha)).fetchone()
```

## `lab/app_seguro.py`

É o mesmo login já corrigido, para a segunda varredura (o "corrija e valide" do desafio).

### 1. O que muda

- **`autenticar()`** usa placeholders `?` e passa a tupla `(usuario, senha)`. A query é fixa; o que for digitado vira literal, sempre.
- **`CASOS`** carrega um campo `esperado`, e o `main()` compara com o resultado: em vez de mostrar a falha, ele **comprova** a correção e termina com `Todos os casos se comportaram como esperado.`
- **`listarUsuarios()`** traz de propósito o caso em que o placeholder **não** resolve (`ORDER BY` não aceita valor): ali a proteção é whitelist, não parâmetro. É o ponto que a análise levanta para a pessoa não achar que `?` resolve tudo.

### 2. Validando

**Comando:**

```bash
python3 lab/app_seguro.py
```

**Observado** (os três payloads de injeção caem, e os logins legítimos continuam de pé):

```
'dev01'                                   'senha-dev01' logado como dev01 (id 2)       OK  [login válido]
'dev01'                                   'senha-errada' negado                         OK  [login inválido]
"' OR 1=1 -- "                            'qualquer'    negado                         OK  [injeção: agora vira dado, não autentica]
"admin' -- "                              'qualquer'    negado                         OK  [injeção: o comentário também é dado]
"' UNION SELECT id, senha FROM usuari...  'qualquer'    negado                         OK  [injeção: nada de UNION]
------------------------------------------------------------------------------------------------
Usuários visíveis: admin, dev01, dev02
Todos os casos se comportaram como esperado.
```

## A skill `vulnerability-analysis`

Pasta `skills/vulnerability-analysis/`, com dois arquivos:

- **`SKILL.md`** — o roteiro que o agente executa (cabeçalho `name` e `description`, e o passo a passo).
- **`README.md`** — a explicação da skill para pessoas.

O processo que o `SKILL.md` segue:

1. **Contexto** — onde roda, quem usa, que dados passam por aí, se tem autenticação, se é lab ou produção, se já tem sintoma.
2. **Inventário e leitura** — lê o artefato inteiro, classifica o tipo (código, configuração, infra, segredos) e enquadra cada achado com CWE, OWASP e técnica do MITRE ATT&CK.
3. **Impacto, probabilidade e severidade** — qual pilar da tríade CID cai, quão fundo, e a nota 0–10 com a faixa.
4. **Exploração** — o payload concreto e o que o atacante ganha com aquilo.
5. **Correção** — a direção primeiro, o código depois; correção mínima e hardening separados.
6. **Validação** — re-executar o mesmo payload que abriu a falha.
7. **Relatório no formato padrão.**

As **regras defensivas** que a skill impõe (e que são o que diferencia de um palpite bem escrito):

- contexto antes de comando;
- no máximo três perguntas, uma de cada vez — e se faltar resposta, assume e **declara a premissa**;
- evidência (arquivo e linha) antes de opinião;
- correção na fonte em vez de remendo cosmético;
- severidade calibrada: falha sem caminho de exploração não é crítica;
- toda análise termina com validação;
- sem alarmismo: a mesma falha em 8 pontos é **um** achado com 8 ocorrências;
- nada de resposta pronta de graça.

## `agent/knowledge/security-basics.md`

O conhecimento que dá vocabulário e critério à skill:

- **vulnerabilidade × ameaça × risco** — e a regra de que vulnerabilidade sem caminho de exploração não sobe para crítica;
- **a tríade CID** — com um exemplo de falha para cada pilar, e um aviso de que **disponibilidade** é o pilar que análise de código costuma esquecer;
- **OWASP** — Top 10 (com os itens que mais aparecem em código de estudante), ASVS e Cheat Sheets;
- **MITRE ATT&CK** — a diferença entre ATT&CK for Enterprise e for Web, e uma tabela com as técnicas que aparecem neste projeto (T1595, T1190, T1078, T1110, T1005/T1213);
- **severidade** — o que derruba a nota e o que a sobe;
- **boas práticas** — identificar, mitigar na fonte, endurecer, validar, registrar;
- **DevSecOps** — por que analisar cada alteração antes da produção é mais barato que revisar o app inteiro no fim.

## `agent/persona.md` e `AGENTS.md`

**`agent/persona.md`** ganhou a seção **"O especialista em segurança"**: descreve o caráter dessa vertente — contexto antes de comando, critério em vez de alarme, explorar antes de corrigir, corrigir na fonte, validar sempre, e ensinar a pessoa a enxergar a próxima falha sozinha. Também entrou um limite novo: não sugerir comando em servidor que ele nunca viu sem antes perguntar como aquele servidor é.

**`AGENTS.md`** ganhou cinco ajustes:

| Onde | O que mudou |
|------|------------|
| Seção *Quem você é* | anuncia a especialização em segurança (AppSec) |
| Seção *Base de conhecimento* | registra `agent/knowledge/security-basics.md` |
| Seção *Skills* | a linha da `vulnerability-analysis` na tabela (é o que faz o agente usá-la) |
| Seção *Como você se comporta*, regra 10 | contexto antes de comando, lab ≠ produção, e análise sempre terminando em validação + relatório |
| Seção *Limites e cuidados* | "severidade honesta" e "no laboratório, execute" (o agente pode rodar o que está na pasta do projeto) |

O `docs/glossary.md` também ganhou os termos novos (vulnerabilidade, ameaça, risco, tríade CID, severidade, OWASP, MITRE ATT&CK, CWE, AppSec, laboratório, SQL injection, consulta parametrizada), para o iniciante não ficar perdido.

## A melhoria que eu escolhi

Entre as ideias de evolução do desafio, escolhi: **"fazer a análise sair sempre no mesmo formato, com impacto, probabilidade e severidade, para comparar casos"**.

O formato é fixo e está escrito no `SKILL.md`:

```markdown
## Relatório de análise — <alvo>

**Data:** <data> | **Alvo:** <arquivo/serviço> | **Contexto:** <lab | produção, exposto | interno>

| ID | Título | Classe | Local | CID | Prob. | Sev. | ATT&CK |
|----|--------|--------|-------|-----|-------|------|--------|
| VUL-01 | <título curto> | CWE-<n> / OWASP A0x | <arquivo:linha> | C / I / D | 1-5 | 0.0-10.0 (<faixa>) | T<xxxx> |

### VUL-01 — <título>
- **Evidência:** / **Exploração:** / **Impacto:** / **Probabilidade:** / **Severidade:**
- **Correção (mínima):** / **Hardening:** / **Validação:**

**Resumo:** <N críticas, N altas, N médias, N baixas> — <qual resolver primeiro e por quê>
```

Por que isso importa mais do que parece:

- **Compara casos.** Com o mesmo cabeçalho, a análise do `lab/app.py` (Evidência 1) e a do `nginx-lab.conf` (Evidência 3) podem ser lidas uma ao lado: código × configuração, alvo × alvo.
- **Compara versões.** Antes e depois da correção ficam mensuráveis: a severidade tem que cair, e a validação tem que dizer por quê.
- **Força o raciocínio.** Para preencher "Probabilidade" e "Severidade", o agente é obrigado a olhar impacto e exploração — é o mecanismo que impede o relatório alarmista.
- **Vira portfólio.** Um relatório padronizado é um entregável de trabalho; "achei um bug e arrumei" não é.

As outras ideias do desafio também apareceram: a skill foi testada em **outro cenário** (configuração de servidor, Evidência 3), e o `security-basics.md` já deixa o caminho para o fluxo de **DevSecOps** (analisar cada alteração antes da produção).

## Evidências

Três conversas reais com o agente, salvas em `docs/evidencias/`:

| Arquivo | O que mostra |
|---------|--------------|
| `01-analise-lab-app.md` | a análise do `app.py` com o relatório padrão: CWE, OWASP, ATT&CK, severidade calibrada e a correção |
| `02-cenario-servidor-ubuntu.md` | o teste do "servidor Ubuntu exposto na internet": ele lê o lab, declara as premissas e **pergunta o contexto** antes de dar o comando |
| `03-revisao-config-nginx.md` | a mesma skill num cenário de configuração, com seis achados, nenhum crítico, e prioridade justificada |

## Observações e ajustes úteis

- **Rode o agente na pasta do projeto.** Terminal aberto em outro lugar = o agente não vê `AGENTS.md`, `skills/` nem `lab/`. É o erro mais comum do desafio.
- **A skill não é programa.** É Markdown em português. Uma skill pequena, funcionando e bem explicada vale mais que três pela metade.
- **O `lab/laboratorio.db` é gerado** na primeira execução e está no `.gitignore`: apague à vontade para recomeçar do zero.
- **`lab/nginx-lab.conf` é o "antes" e `lab/nginx-lab-corrigido.conf` é o "depois".** Comparar os dois arquivos é a forma mais rápida de ver o que a análise pediu.
- **Se a skill parecer vaga**, use o próprio agente nela: *"Leia o meu SKILL.md e me pergunte, etapa por etapa, o que ficou ambíguo."*
- **Para criar outra skill**, o caminho está em `skills/README.md`: pasta nova em `skills/`, `SKILL.md` com `name` e `description`, e registro na tabela do `AGENTS.md`.
- **O repositório base continua por baixo das mudanças**: as seis skills originais (`study-plan`, `unblock-challenge`, `explain-concept`, `web-search`, `portfolio-review`, `ai-builder-path`) continuam funcionando.

## Publicando no GitHub

Repositório do projeto: **<https://github.com/omarc0p/DIO---Desafio-GuardIA>**

A pasta já vem com o Git inicializado, a branch `main` e os commits feitos. O que falta é a autenticação: o GitHub não aceita mais senha da conta em operação Git, só **token** ou **SSH**.

**Opção 1 — token (mais rápida):**

**Comando:**

```bash
# Em github.com → Settings → Developer settings → Personal access tokens
# → Tokens (classic) → Generate new token (classic), com o escopo "repo"
git config --global credential.helper store   # guarda o token, para não digitar de novo
cd ~/CAMINHO/GuardIA
git push -u origin main
# Username: omarc0p
# Password: <cole o ghp_...>  ← o token, não a senha da conta
```

**Opção 2 — SSH (não digita mais nada):**

**Comando:**

```bash
ssh-keygen -t ed25519 -C "seu-email@exemplo.com"   # Enter, Enter
cat ~/.ssh/id_ed25519.pub                          # copie e cole em Settings → SSH and GPG keys
git remote set-url origin git@github.com:omarc0p/DIO---Desafio-GuardIA.git
git push -u origin main
```

Se você estiver partindo de uma cópia sem histórico (por exemplo, baixada como .zip):

**Comando:**

```bash
cd ~/CAMINHO/GuardIA
git init
git add .
git commit -m "GuardIA: skill de análise de vulnerabilidades para o DIO Agent"
git branch -M main
git remote add origin https://github.com/omarc0p/DIO---Desafio-GuardIA.git
git push -u origin main
```

O link que você envia na submissão é o do **repositório**, não o de um arquivo dentro dele.

## Checklist de submissão

- [x] A skill nova tem o `SKILL.md` com `name` e `description`, e aparece na tabela do `AGENTS.md`.
- [x] Os testes usam só código e servidores meus, de laboratório (`lab/`).
- [x] Todo arquivo e toda pasta citada neste README existem e têm conteúdo.
- [x] O link a enviar é o do repositório, não o de um arquivo dentro dele.
- [x] Repositório público na minha conta, com nome legível: [`DIO---Desafio-GuardIA`](https://github.com/omarc0p/DIO---Desafio-GuardIA).

## Remediação e Conscientização

A correção do `lab/app.py` parece pequena — trocar `+` por `?` — e é exatamente aí que mora a lição. O SQL Injection não é um bug de digitação: é a consequência de ter tratado **entrada de usuário como código**. Enquanto a query for montada na mão, com o que vier de fora colado dentro, vai aparecer o próximo ponto de injeção; quando a query é fixa e o valor entra pelo lugar reservado, a classe inteira de falha fecha de uma vez. É por isso que a skill insiste em correção **na fonte** e não no sintoma: filtrar aspa, trocar caractere e esconder botão são remendos; parametrizar é arquitetura.

O mesmo vale para o resto do laboratório. `autoindex on` e `.env` servido como estático não quebram nada visivelmente — até alguém varrer a porta e achar o dump do banco. Esses achados não aparecem em teste de função nenhuma: eles só existem do ponto de vista de quem ataca, e é para isso que existe o MITRE ATT&CK, que descreve o sistema por quem invade em vez de por quem construiu. Uma configuração "que funciona" pode estar entregando metade do servidor.

Por fim, a parte que mais muda o resultado: **contexto**. O mesmo SQL Injection num app de laboratório e numa VPS pública tem severidade diferente, e um `chmod 777` é conveniência num lugar e falha no outro. Quem analisa sem perguntar onde aquilo roda entrega um relatório bonito e inútil; quem pergunta primeiro entrega uma prioridade. Segurar essa pergunta, medir impacto e probabilidade antes de sair sugerindo comando, e voltar para validar depois — isso é o hábito que vale levar para o trabalho, e é o que o GuardIA treina a cada análise.

## Fim do Projeto