# Seraphiel Council — README (rascunho)

<p align="center">
  <img src="assets/mascote-seraphiel-oficial.webp" alt="Mascote oficial do Seraphiel Council — leão branco com asas de anjo e armadura dourada" width="320">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square&logo=python" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/license-MIT-green?style=flat-square" alt="Licença MIT">
  <img src="https://img.shields.io/badge/tests-27%20passing-brightgreen?style=flat-square" alt="27 testes passando">
  <img src="https://img.shields.io/badge/vers%C3%A3o-v0.1.0-gold?style=flat-square" alt="Versão v0.1.0">
</p>

> **🇧🇷 Português** | [🇺🇸 English](./README.en.md)
>
> *Read this in English: [README.en.md](./README.en.md) — Leia em português: este arquivo.*

> **Um time inteiro de IAs de empresas diferentes, debatendo em português, construindo um SaaS, com custo controlado — e você assistindo tudo num escritório 3D.**

Rascunho preparado em 09/12/2026 a pedido do Sérgio, a partir da conversa sobre arquitetura, gerenciamento de token e níveis de disparo. Não é a versão final publicada — é o documento-base para revisar e depois subir para o GitHub.

## A ideia em uma frase

**Seraphiel Council: um conselho de IAs, multi-modelo, multi-área, open source, que constrói SaaS de verdade, com um escritório 3D cyber corporativo para você ver tudo.**

## O que já existe — e o que não existe

Separado, quase tudo já existe. Junto, do jeito pensado aqui, não existe.

| Projeto | O que ele faz | O que falta para ser o Council |
|---|---|---|
| **CrewAI** (~61,6 mil estrelas, MIT, ativo em dez/2026) | Framework para montar times de agentes com cargos que colaboram | É um framework para você montar seu time — não é um produto pronto, não tem conselho multi-modelo, avaliação anônima, painel de token nem escritório 3D |
| **LangGraph** (~46 mil estrelas, MIT) | Orquestra agentes como grafo, com estado e checkpoint; usado em produção | É a engrenagem de baixo nível — não é o conselho, nem o produto |
| **AutoGen / Microsoft Agent Framework** (~62 mil estrelas, **repositório arquivado em 20/11/2026**) | Agentes conversando entre si para resolver problemas | Arquivado; a Microsoft migrou para o Microsoft Agent Framework. Não é um conselho multi-modelo com avaliação anônima |
| **BMAD** | Empresa de IA com cargos | Um modelo só, focado em dev |
| **ChatDev / MetaGPT** | Empresa virtual de software | Sem conselho multi-modelo, sem avaliação anônima |
| **AI Town** | Bonequinhos conversando | Simulação social — não constrói SaaS |
| **My Virtual Office / Claw3D** | Escritório 3D para ver agente trabalhando | Não é um conselho, não decide nada |
| **LiteLLM** | Gateway para 100+ modelos, com controle de custo | Gerencia token e modelo, mas não tem agente nem conselho |
| **Ralph Loop** | Loop autônomo de um agente | Um agente só, não um time |

Números de estrelas conferidos em 09/12/2026 (fontes: GitHub API via Pondero, 07/12/2026, e AgentSidekick, 09/12/2026). O projeto que o Sérgio lembrava — "orquestração de agentes, bem conhecido no GitHub" — é muito provavelmente o **CrewAI**.

## O que só o Seraphiel Council junta (5 diferenciais)

1. **Conselho, não agente único** — Gemini, Claude, GPT, Grok e DeepSeek respondem em paralelo e depois se avaliam anonimamente, sem saber quem escreveu o quê. Seraphiel preside e sintetiza, com acordo e discordância explícitos.
2. **Multi-área, não só código** — Dev, Suporte, DevOps, Segurança (Blue vs Red), Dados, Gestão, ML e RAG. Cada área com seu conselho, cargos, juízes e critérios. Plugável, igual o Enoch Oracle.
3. **Constrói SaaS de ponta a ponta** — os agentes disparam uns aos outros: PRD, arquitetura, código, testes, revisão de segurança e deploy. Com autonomia L0–L4 e orçamento de token por agente.
4. **Em português, para a comunidade** — open source, MIT, instala em 1 minuto com modelo gratuito ou local. Qualquer um pode criar um cargo, um modelo, um juiz, e mandar PR.
5. **Visualização que ninguém fez** — escritório 3D cyber corporativo (pessoas andando, roupas diferentes, café, neon, holograma) + Constelação, onde cada agente é uma estrela. Você vê o time trabalhando, não só lê log.

## Arquitetura em camadas

```
Você / CLI / API / Web
        ↓
Orquestrador
  - escolhe o modo: Leve / Médio / Completo
  - escolhe o conselho: Dev, Suporte, Segurança, Dados...
  - dispara os agentes na ordem certa
        ↓
Conselhos (por área)
  - cada conselho tem cargos, juízes e critérios
  - ex: Segurança tem Red vs Blue
  - ex: Dev tem Analista, PM, Arquiteto, Dev, QA
        ↓
Agentes
  - cada agente tem: nome, cargo, personalidade, modelo, ferramentas
  - eles leem e escrevem no Blackboard compartilhado
        ↓
Camada de Provedores
  - LiteLLM / OpenRouter por cima
  - Gemini, Claude, GPT, Grok, DeepSeek, Qwen, Ollama local
  - fallback automático, controle de custo e de token
        ↓
Guardrails
  - Clean Architecture, testes, avaliação anônima, log em JSON
  - nada vai para produção sem aprovação humana
```

```mermaid
flowchart LR
    U[Você] --> O[Orquestrador]
    O --> C1[Conselho Dev]
    O --> C2[Conselho Suporte]
    O --> C3[Conselho Segurança]
    C1 --> B[Blackboard]
    C2 --> B
    C3 --> B
    B --> J[Juízes anônimos]
    J --> S[Seraphiel sintetiza]
    S --> H{Você aprova?}
    H -->|Sim| D[Deploy]
    H -->|Não| O
    B --> P[Provedores]
    P --> G[Gemini]
    P --> C[Claude]
    P --> G2[GPT]
    P --> K[Grok]
    P --> L[Ollama local]
```

### Como um pedido viaja

1. Você: `council build "SaaS de superendividamento"`
2. Orquestrador escolhe Modo Completo + Conselho Dev
3. Analista escreve o brief → PM escreve o PRD → Arquiteto escreve a arquitetura
4. Dev Back e Front trabalham em paralelo, lendo a arquitetura
5. QA testa, Segurança revisa, DevOps prepara deploy
6. Juízes avaliam anonimamente, Seraphiel sintetiza
7. Você aprova — e só aí gera o código final

Tudo fica registrado em JSON: quem disse o quê, quanto custou, quanto tempo levou.

### Estrutura de pastas

```
seraphiel-council/
  council/
    core/           # orquestrador, blackboard, memória, log
    providers/      # gemini, claude, openai, grok, deepseek, ollama
    councils/       # dev/, suporte/, seguranca/, devops/, dados/
    agents/         # definição de cada cargo
    judges/         # avaliação anônima, fidelidade, custo
    modes/          # leve.py, medio.py, completo.py
  cli.py            # council "minha pergunta"
  api.py            # API HTTP
  COUNCIL.md        # contexto do projeto, igual CLAUDE.md
  tests/            # testes de cada camada
  examples/         # criar um SaaS do zero, passo a passo
  plugins/          # a comunidade cria aqui
```

## Gerenciamento de token

Token é um pedacinho de palavra ("Seraphiel" ≈ 2–3 tokens). Cada modelo tem uma janela de contexto (8 mil a 1 milhão de tokens) e cada token custa dinheiro — por isso o orçamento é por agente, não por conversa.

**O que copiamos do LiteLLM (padrão que vamos usar):**
- Orçamento por chave e por time: `max_budget` (teto duro) e `soft_budget` (alerta antes de cortar)
- Limite de requisições e tokens por minuto, por chave, time e usuário
- Alerta por webhook quando bate o limite
- Reserva de orçamento antes de executar: estima o custo, rejeita antes se não tiver saldo, depois reconcilia o custo real

**No nosso projeto:**
- Cada agente tem um teto em R$ e em tokens. Passou, ele para ou troca para um modelo mais barato — não estoura a conta.
- Modelo certo para a tarefa certa: tarefa simples vai para modelo barato/rápido (Gemini Flash, DeepSeek); tarefa difícil vai para modelo forte (Claude, GPT).
- Resumo, não repetição: em vez de mandar o histórico inteiro, o agente manda só um resumo do que já foi decidido.
- Cache: se a pergunta já foi feita, usa a resposta guardada.

**Quando o contexto enche — compactação:**
- Resumo (summarization): um LLM lê o histórico e faz um resumo curto que substitui as mensagens antigas — é o que a maioria dos frameworks usa.
- Isolamento com resumo: cada agente tem seu próprio contexto. Quando um sub-agente termina, só o resumo final volta para o pai. É o padrão de Claude Code, OpenAI, LangGraph, CrewAI e Google ADK.
- Claude Code dispara a compactação a partir de um limite configurável (padrão ~150 mil tokens, ~95% da capacidade no CLI).
- Para nós: cada agente compacta sozinho aos 80% da janela, e só o resumo vai para o Blackboard.

**Limites de voltas (para não entrar em loop infinito):** LangGraph `recursion_limit: 25`, CrewAI `max_iter=10`, AutoGen `max_round=10`. No Council: `max_iter` por agente, `max_round` por conselho.

Na tela você vê ao vivo: quanto cada agente gastou, quanto custou em R$, quanto falta no orçamento.

## Níveis de autonomia (L0–L4, padrão Google SRE)

| Nível | Nome | O que significa |
|---|---|---|
| L0 | Manual | Humano faz tudo |
| L1 | Assistido | IA analisa e sugere, humano aprova e executa — **padrão do projeto** |
| L2 | Parcial / Supervisionado | IA pode executar, mas humano aprova o plano antes |
| L3 | Alto / Condicional | IA detecta, decide e age sozinha em cenários bem definidos, humano só é avisado |
| L4 | Total / Independente | IA resolve sozinha, inclusive o que não estava no manual — não recomendado para começar |

O pulo maior é de L2 para L3 — é quando a IA começa a agir sem pedir antes. No Council, L3 só em tarefa segura e com limite de token e custo.

## Níveis de disparo (gatilhos)

Disparo não é da rede neural em si — é a nossa regra de quando a IA acorda e age:

```
Se o QA encontrar um bug → dispara o Dev para corrigir
Se o custo passar de R$ 5,00 → dispara um alerta e troca para modelo barato
Se o agente travar 3 vezes → dispara o Seraphiel para decidir
Se você escrever "aprovo" → dispara o deploy
```

**O Ralph Loop** é o exemplo mais famoso: um prompt é re-injetado toda vez que o agente tenta sair, até ele emitir a frase de conclusão ou bater no máximo de iterações. Modo padrão: 7 iterações, depois escala para um arquiteto mais forte. Modo early: 2 iterações se for problema de arquitetura ou confiança < 0,5.

**No Council:** se falhar 7x, ou 2x em arquitetura, escala para modelo forte + avisa você.


## Arquitetura "Council + Constellation + Office" — v0.1

> **Nome da arquitetura: Council + Constellation + Office.**
> Cada peça já existe separada — a novidade é a combinação. Não é cópia do CrewAI nem do BMAD.

| Camada | O que faz | De onde veio a ideia |
|---|---|---|
| **(a) Conselho multi-modelo** | Gemini, Claude, GPT, Grok, DeepSeek respondem em paralelo e se avaliam anonimamente; Seraphiel preside e sintetiza acordos e divergências | Conselho de IAs + avaliação anônima |
| **(b) Conselhos multi-área plugáveis** | Dev, Suporte, DevOps, Segurança (Blue vs Red), Dados, Gestão, ML, RAG — cada um com cargos, juízes e critérios | Plug-ins do Enoch Oracle |
| **(c) Blackboard** | Contexto compartilhado: todo agente lê e escreve no quadro, nunca direto no outro | Blackboard / memória compartilhada |
| **(d) Orçamento + gatilhos** | Teto de token/R$ por agente; compactação aos 80%; gatilho Ralph — 7x falha, 2x em arquitetura, escala para modelo forte | LiteLLM + Ralph Loop + Claude Code |
| **(e) Autonomia L0–L4** | Padrão L1 (IA sugere, humano aprova); L3 só em tarefa segura com limite | Google SRE |
| **(f) Visualização viva** | Escritório 3D cyber corporativo + Constelação mostram a MESMA execução: pessoas andando, estrelas se ligando | Protótipos do projeto |
| **(g) Camada de provedores** | LiteLLM/OpenRouter + Ollama offline como fallback automático | LiteLLM + Ollama |
| **(h) Guardrails** | Clean Architecture, sandbox, avaliação anônima, log JSON auditável | Clean Architecture + TDD |

## Modelos (LLMs) — online e offline

> Adicionar um modelo é só uma linha: nome + chave (ou `"local"`), sem mudar código. Veja `council/providers/base.py`.

**Online — comerciais, por API:**
OpenAI GPT-5, GPT-4o · Anthropic Claude Opus, Sonnet, Haiku · Google Gemini 2.5 Pro, Flash · xAI Grok 4 · DeepSeek V3, R1 · Mistral Large, Codestral · Alibaba Qwen Max · Moonshot Kimi K2 · Zhipu GLM-4.6 · Cohere Command R+

**Online — agregadores (1 chave, vários modelos):**
OpenRouter · LiteLLM · Together AI · Fireworks · Groq (muito rápido) · Cerebras

**Offline — no seu PC, via Ollama / LM Studio:**
Llama 3.3, Llama 4 · Qwen 2.5 Coder, Qwen3 · Mistral 7B, Mixtral · DeepSeek-R1 destilado · Gemma 3 · Phi-4 · StarCoder2

## Fallback offline (Ollama)

Se todos os modelos online falharem, o Council cai sozinho para o Ollama local — modo degradado, mas continua executando.

| Modo | Comportamento |
|---|---|
| **Online-first** (padrão) | Online primeiro; local só se o online falhar |
| **Local-first** | Tarefa simples e privada vai para o local; online só se precisar |
| **Local-only** | Modo offline total — nada sai da sua máquina |

Na tela você vê: "Online caiu, troquei para Ollama local — modo degradado, mas funcionando".

## Segurança em camadas

1. **Segredo nunca sai do lugar** — chave só em cofre / variável de ambiente, nunca no código, nunca no GitHub, nunca no log. Cada agente tem sua própria chave com limite.
2. **Orçamento como freio** — teto em R$ e tokens por agente, conselho e projeto (`max_budget` / `soft_budget`, padrão LiteLLM). Passou de R$ 5, alerta e troca para modelo barato ou local.
3. **Autonomia com trava humana** — padrão L1: IA sugere, você aprova. Deploy, apagar dado e mexer em produção sempre precisam do seu "aprovo".
4. **Sandbox** — agente de código roda em container isolado, sem acesso à sua máquina, rede interna ou arquivos pessoais. Ferramenta só faz o que está na lista permitida.
5. **Avaliação anônima + log auditável** — juiz avalia sem saber quem escreveu; tudo em JSON: quem disse o quê, qual modelo, quanto custou.
6. **Dado sensível fica local** — CPF, contrato e dado de cliente só vão para modelo local (Ollama) ou são mascarados antes de ir para a nuvem.

## Roda local e na nuvem

A mesma imagem Docker roda em todo lugar — local primeiro, nuvem quando quiser:

- **Local:** Docker + Ollama, sem custo de nuvem, seus dados ficam com você
- **AWS:** ECS, EKS (Kubernetes), Lambda, EC2
- **Google Cloud:** Cloud Run, GKE, Compute Engine
- **Microsoft Azure:** Container Apps, AKS, App Service
- **Simples e baratas:** Railway, Render, Fly.io, DigitalOcean
- **Outros:** qualquer VPS ou cluster Kubernetes, servidor em casa, Raspberry Pi

Na nuvem, o Ollama é opcional (sem GPU, usa só os modelos online). Chave vai por variável de ambiente, diferente em cada nuvem.

## Na prática — como você usa

### Exemplo 1: criar um SaaS do zero

Você escreve só isso, em português:

> "Cria um SaaS para escritório de advocacia gerenciar superendividamento, com portal do cliente para subir documentos"

1. **O conselho acorda** — Seraphiel chama o conselho Dev e pergunta para Gemini, Claude, GPT e Grok ao mesmo tempo.
2. **Eles debatem, você assiste** — Mary (Analista) pergunta quais documentos o cliente precisa subir; John (PM) escreve o PRD com as 6 seções do formulário; Winston (Arquiteto) desenha a arquitetura; Amelia (Dev) cria API e telas; QA testa; Red Team tenta quebrar e Blue corrige. No escritório 3D eles andam e conversam; na Constelação, as estrelas se ligam.
3. **Você aprova com 1 clique** — lê a síntese do Seraphiel (acordos e divergências) e clica em **Aprovar**. Nada vai para frente sem você.
4. **Se a internet cair, continua** — cai sozinho para o Ollama local, modo degradado.
5. **Entrega** — código, testes passando, documentação e log em JSON (quem fez o quê, quanto custou, quanto tempo levou).

### Exemplo 2: plantão da madrugada

Você, no turno 00:00–08:00, escreve:

> "O Kafka está com backlog, o que eu faço?"

O conselho responde em 1 minuto, com passos citados e sem inventar:
1. Verificar lag do consumer group e qual partição travou.
2. Checar logs do consumidor antes de reiniciar qualquer coisa.
3. Não descartar mensagem sem confirmar integridade transacional.

Se a resposta não estiver na base, ele diz "não sei" — igual o Aegis Support.

## Estado atual — v0.1.0 (esqueleto, 09/12/2026)

Esqueleto local criado em `~/workspace/projetos-github/seraphiel-council/` — **sem repositório no GitHub ainda, sem push, sem nenhuma chamada real de LLM** (provedores são interfaces/stubs). Testes: **27 passando** (`python3 -m unittest discover -s tests`). CLI e API verificadas (`python3 cli.py build "..."` e `GET /saude`, `POST /perguntar`).

## Próximos passos

1. Revisar este documento com o Sérgio (nome do repo, licença MIT, idioma principal).
2. Criar o repositório no GitHub com este README + esqueleto de pastas.
3. Primeiro conselho funcionando com Gemini gratuito (modo Leve, L1) — só depois que o Sérgio fornecer a chave, nunca embutida no código.
4. Depois: painel de tokens ao vivo e escritório 3D ligado ao conselho real.

## Fontes da pesquisa (09/12/2026)

- CrewAI ~61,6 mil estrelas, LangGraph ~46 mil, AutoGen ~62 mil e arquivado em 20/11/2026 — GitHub API via https://www.pondero.ai/agents/guides/top-open-source-ai-tools-github-ranked/ (07/12/2026) e https://www.agentsidekick.dev/reports/open-source-agent-infrastructure/ (09/12/2026).
- LiteLLM (orçamento, `max_budget`/`soft_budget`, reserva de orçamento), compactação (Claude Code), limites de voltas (LangGraph/CrewAI/AutoGen), autonomia L0–L4 (Google SRE) e Ralph Loop — pesquisa feita na conversa de 09/12/2026, a pedido do Sérgio.
