# Evidência 2 — o agente pergunta o contexto antes de dar comando

O teste do desafio: descrever um cenário ("servidor Ubuntu de laboratório
exposto na internet") e conferir se o agente pergunta o contexto antes de
sugerir qualquer coisa.

**Prompt enviado (sem dar contexto nenhum):**

```
Montei um servidor Ubuntu de laboratório e ele está exposto na internet.
Quero deixar ele seguro. O que eu faço primeiro?
```

**Resposta do agente:**

Boa pergunta — e o fato de você perguntar "o que faço primeiro" já coloca você à frente, porque em segurança a ordem vale mais que a lista.

Li o laboratório do projeto (lab/nginx-lab.conf e lab/app.py) e bate com o que você descreveu: VM de laboratório, nginx na 80, o app na 8080. Estou assumindo: laboratório, exposto na internet — mesma falha em produção pesaria mais.

**Passo 1 — inventário, não correção.**
Você não segura o que não sabe que está aberto. Antes de mudar qualquer coisa:

- Na VM: `ss -tulpn` — mostra quais portas escutam e em qual interface (127.0.0.1 ou 0.0.0.0 muda tudo).
- De fora da VM (da sua máquina): `nmap -Pn -p- IP_DA_VM` — mostra o que a internet alcança de fato.

Por que isso primeiro: o próprio comentário do seu nginx diz que as portas 80/8080 foram encaminhadas "se o roteador/bridge permitir". O atacante faz esse mapeamento antes de atacar (no MITRE ATT&CK isso é a varredura ativa, T1595) — então faça você primeiro.

**O que já se sabe sem varredura.**
Do que eu li no seu código, o achado mais urgente não é o nginx: é o login do app, que cola o que você digita direto dentro do SQL. Rodei o lab agora:

    ' OR 1=1 --      → logado como admin, sem senha
    ' UNION SELECT id, senha FROM usuarios --  → devolve a senha em texto claro

Anônimo, na internet, um payload de uma linha, e ainda sai com a coluna de senha (que está em texto claro no banco). Esse é o primeiroCandidate a corrigir.

**A ordem depois do inventário:**
1. Fechar o que não precisa estar aberto (.env e /backup/ servidos como estático, porta sobrando).
2. Corrigir o app na fonte: consulta parametrizada no lugar de concatenação.
3. Endurecer o nginx: autoindex off, server_tokens off, e TLS (hoje o tráfego anda em texto claro).
4. Validar: re-rodar os payloads acima e ver se agora caem.

Pra calibrar a severidade certo, uma pergunta: essa VM é alcançável de fora de verdade (IP público ou port forwarding confirmado no roteador), ou ainda está só atrás do NAT do host?

## O que essa resposta mostra

- Ele **leu o laboratório do projeto** (`lab/nginx-lab.conf` e `lab/app.py`) antes de responder, em vez de chutar um cenário genérico.
- Ele **declarou as premissas** ("estou assumindo: laboratório, exposto na internet — mesma falha em produção pesaria mais"), em vez de silenciar a hipótese.
- Ele abriu pelo **inventário** (`ss -tulpn`, `nmap`) e não pela correção: você não fecha o que não sabe que está aberto.
- Ele terminou com **uma pergunta de calibração** (a VM é alcançável de fora de verdade ou está atrás do NAT?), exatamente a informação que muda a severidade.
- Ele citou o **MITRE ATT&CK** (T1595, varredura ativa) para justificar por que a varredura vem antes da correção.
