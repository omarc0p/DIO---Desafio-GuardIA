# Glossário

Termos que aparecem neste projeto, explicados de forma simples. Se você é novo nesse mundo, comece por aqui.

## Agente de IA

Um agente de IA é um programa baseado em inteligência artificial que não apenas responde perguntas, mas também executa tarefas para alcançar um objetivo. Ele entende um pedido, decide os passos e age.

*Analogia:* um assistente que, em vez de só dizer "a receita do bolo é essa", consegue separar os ingredientes e ajudar a preparar o bolo com você.

O DIO Agent é um agente de IA voltado para ajudar você a aprender.

## Harness

Um harness é o programa que dá "vida" a um agente. Ele é o ambiente onde o agente roda, conversa com você e consegue ler os arquivos do projeto. Exemplos: Google Antigravity, Claude Code e Hermes.

*Analogia:* o agente é o mentor e o harness é a sala onde vocês se encontram. O mesmo mentor pode atender em salas diferentes, e é por isso que o DIO Agent funciona em vários harnesses.

Você escolhe um harness no Passo 1 do README.

## Skill

Uma skill é uma habilidade específica do agente, descrita em um guia passo a passo. Cada skill ensina o agente a fazer uma tarefa bem feita.

*Analogia:* são as receitas de um cozinheiro. Cada receita é uma skill para preparar um prato específico.

As skills do DIO Agent estão listadas no README, na seção "As skills do agente". Neste projeto, cada skill pode ter também um `README.md` na própria pasta, explicando a skill para pessoas; o `SKILL.md` é sempre a versão para o agente.

## Vulnerabilidade

Uma fraqueza no sistema: um código, uma configuração ou uma porta aberta que permite algo que não deveria ser permitido. Sozinha ela não é um problema — vira problema quando alguém consegue explorá-la.

*Analogia:* um trilho sem guarda-corpo. Só preocupa quando alguém passa por ali às escuras.

## Ameaça

Quem (ou o que) poderia explorar a vulnerabilidade, e por onde: um atacante anônimo na internet, um script de varredura, um erro de digitação de quem opera. Ameaça é a intenção ou o vetor; vulnerabilidade é a fraqueza.

## Risco

A conta entre a probabilidade de a vulnerabilidade ser explorada e o tamanho do estrago. É o risco que define a ordem de correção, não o número de falhas encontradas.

*Fórmula mental:* risco = probabilidade de explorar x impacto. A skill `vulnerability-analysis` transforma isso em probabilidade (1 a 5) e severidade (0 a 10).

## Tríade CID (DAD em inglês)

Os três pilares que toda informação precisa proteger: **C**onfidencialidade (só lê quem pode), **I**ntegridade (não é alterado sem querer) e **D**isponibilidade (o serviço responde). Toda falha encontrada numa análise derruba pelo menos um deles — e é isso que o agente diz no relatório.

*Analogia:* a fechadura da porta (confidencialidade), o alarme que avisa se mexeram no quarto (integridade) e a luz que nunca falta (disponibilidade).

## Severidade

A nota (0 a 10) que diz quão urgente é corrigir uma falha, derivada de impacto x probabilidade. Faixas: baixa (0,0-3,9), média (4,0-6,9), alta (7,0-8,9) e crítica (9,0-10,0).

## OWASP

Organização que publica listas e receitas de segurança web. As duas referências mais usadas: o **OWASP Top 10** (as falhas mais comuns em aplicação) e os **OWASP Cheat Sheets** (receitas curtas por tema). Servem para dar nome ao achado e não esquecer nenhuma família de falha.

## MITRE ATT&CK

Uma base de conhecimento que descreve o que o atacante **faz**: táticas (o objetivo dele) e técnicas (o jeito de executar). O ATT&CK for Enterprise cobre sistemas e rede; o ATT&CK for Web cobre aplicação web. Enquanto OWASP e CWE descrevem a falha por quem construiu, o ATT&CK descreve a falha por quem ataca.

## CWE

"Common Weakness Enumeration": um catálogo numerado de tipos de fraqueza. Dá um nome padrão ao achado (SQL injection é CWE-89), o que permite comparar projetos.

## AppSec

"Application Security": a prática de considerar segurança durante o desenvolvimento, e não só no fim. Quando a análise acontece a cada alteração, antes de ir para produção, isso se chama **DevSecOps**.

## Laboratório (lab)

Ambiente seu, de testes: um app ou um servidor que só serve para experimentar, quebrar e refazer. Nada de lab entra em produção, e a mesma falha tem severidade menor num lab do que num servidor exposto na internet.

## SQL Injection

Falha em que o que a pessoa digita entra dentro do texto do SQL e muda o significado da consulta. É o achado central do laboratório deste projeto (`lab/app.py`), e a correção é a consulta parametrizada.

## Consulta parametrizada

Forma de escrever SQL em que a query fica fixa e os valores entram em lugares reservados (os `?` do SQLite). O que a pessoa digite vira sempre dado, nunca código — é o que fecha o SQL Injection na fonte.

## Repositório

Um repositório (ou "repo") é uma pasta de projeto organizada e versionada, normalmente hospedada no GitHub. Ele guarda todos os arquivos de um projeto e o histórico de mudanças.

*Analogia:* uma pasta de trabalho compartilhada, com registro de tudo que mudou.

Este projeto, o DIO Agent, é um repositório.

## Prompt

Um prompt é a mensagem que você escreve para o agente. É o pedido ou a pergunta que você faz.

*Analogia:* é a sua fala em uma conversa. Quanto mais claro o pedido, melhor a resposta.

## Contexto

Contexto é tudo o que o agente "sabe" durante a conversa: as instruções dele, os arquivos do projeto e o que você já disse. Quando o agente lê os arquivos deste repositório, ele está carregando contexto.

*Analogia:* é a memória de curto prazo da conversa. Quanto melhor o contexto, mais útil o agente.

## AGENTS.md

É o arquivo que define o agente. Ele segue um padrão aberto: vários harnesses sabem ler um arquivo `AGENTS.md` e seguir as instruções dele. Por isso o DIO Agent funciona em harnesses diferentes.

*Analogia:* é a "identidade e o manual de conduta" do agente, em um formato que todo harness entende.

## MCP

MCP vem de "Model Context Protocol". É um padrão aberto para conectar o agente a ferramentas e fontes de dados externas, como uma busca na web, sem que ele precise escrever código para isso.

*Analogia:* é como uma tomada padrão. Qualquer aparelho com o plugue certo funciona em qualquer tomada, e qualquer ferramenta com MCP funciona em qualquer harness compatível.

## LLM (Modelo de Linguagem)

LLM vem de "Large Language Model", ou Modelo de Linguagem de Grande Escala. É a tecnologia de IA que entende e gera texto, e que está por trás do agente.

*Analogia:* é o "cérebro" do mentor, que entende e gera linguagem. O harness é a sala onde vocês se encontram, e o AGENTS.md diz a esse cérebro qual papel exercer.
