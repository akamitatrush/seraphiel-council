# Seraphiel Council — README (draft)

<p align="center">
  <img src="assets/mascote-seraphiel-oficial.webp" alt="Official Seraphiel Council mascot — white lion with angel wings and golden armor" width="320">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square&logo=python" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/license-MIT-green?style=flat-square" alt="MIT licence">
  <img src="https://img.shields.io/badge/tests-27%20passing-brightgreen?style=flat-square" alt="27 tests passing">
  <img src="https://img.shields.io/badge/version-v0.1.0-gold?style=flat-square" alt="Version v0.1.0">
</p>

> **🇺🇸 English** | [🇧🇷 Português](./README-seraphiel-council.md)
>
> *Leia em português: [README-seraphiel-council.md](./README-seraphiel-council.md)*

> **A whole team of AIs from different companies, debating in Portuguese, building a real SaaS, with controlled cost — and you watching it all in a 3D office.**

Draft prepared on 09/12/2026 at Sérgio's request, from the conversation about architecture, token management and trigger levels. This is not the final published version — it is the base document to review and then publish on GitHub.

## The idea in one sentence

**Seraphiel Council: a multi-model, multi-area, open-source AI council that builds real SaaS, with a cyber-corporate 3D office so you can watch it all.**

## What already exists — and what does not

Separately, almost everything already exists. Together, the way we designed it here, it does not.

| Project | What it does | What it lacks to be the Council |
|---|---|---|
| **CrewAI** (~61.6k stars, MIT, active Dec 2026) | Framework to build teams of collaborating agents | A framework to build your team — not a ready product, no multi-model council, anonymous evaluation, token panel or 3D office |
| **LangGraph** (~46k stars, MIT) | Orchestrates agents as a graph, with state and checkpoints; used in production | Low-level engine — not the council, nor the product |
| **AutoGen / Microsoft Agent Framework** (~62k stars, **repo archived 20/11/2026**) | Agents talking to each other to solve problems | Archived; Microsoft moved to Microsoft Agent Framework. Not a multi-model council with anonymous evaluation |
| **BMAD** | AI company with roles | One model only, dev-focused |
| **ChatDev / MetaGPT** | Virtual software company | No multi-model council, no anonymous evaluation |
| **AI Town** | Little characters talking | Social simulation — does not build SaaS |
| **My Virtual Office / Claw3D** | 3D office to watch an agent work | Not a council, it decides nothing |
| **LiteLLM** | Gateway for 100+ models, with cost control | Manages tokens and models, but has no agents or council |
| **Ralph Loop** | Autonomous loop for one agent | One agent only, not a team |

Star counts checked 09/12/2026 (sources: GitHub API via Pondero, 07/12/2026, and AgentSidekick, 09/12/2026). The project Sérgio remembered — "agent orchestration, well known on GitHub" — is very likely **CrewAI**.

## What only Seraphiel Council combines (5 differentiators)

1. **A council, not a single agent** — Gemini, Claude, GPT, Grok and DeepSeek answer in parallel, then evaluate each other anonymously, without knowing who wrote what. Seraphiel chairs and synthesizes, with explicit agreements and disagreements.
2. **Multi-area, not just code** — Dev, Support, DevOps, Security (Blue vs Red), Data, Management, ML and RAG. Each area with its own council, roles, judges and criteria. Pluggable, like Enoch Oracle.
3. **Builds SaaS end to end** — agents trigger each other: PRD, architecture, code, tests, security review and deploy. With L0–L4 autonomy and a token budget per agent.
4. **In Portuguese, for the community** — open source, MIT, installs in 1 minute with a free or local model. Anyone can create a role, a model, a judge, and send a PR.
5. **A visualisation nobody did** — cyber-corporate 3D office (people walking, different clothes, coffee, neon, hologram) + Constellation, where each agent is a star. You watch the team work, not just read logs.

## Layered architecture

```
You / CLI / API / Web
        ↓
Orchestrator
  - chooses the mode: Light / Medium / Complete
  - chooses the council: Dev, Support, Security, Data...
  - dispatches agents in the right order
        ↓
Councils (by area)
  - each council has roles, judges and criteria
  - e.g. Security has Red vs Blue
  - e.g. Dev has Analyst, PM, Architect, Dev, QA
        ↓
Agents
  - each agent has: name, role, personality, model, tools
  - they read and write on the shared Blackboard
        ↓
Provider layer
  - LiteLLM / OpenRouter on top
  - Gemini, Claude, GPT, Grok, DeepSeek, Qwen, local Ollama
  - automatic fallback, cost and token control
        ↓
Guardrails
  - Clean Architecture, tests, anonymous evaluation, JSON log
  - nothing goes to production without human approval
```

```mermaid
flowchart LR
    U[You] --> O[Orchestrator]
    O --> C1[Dev Council]
    O --> C2[Support Council]
    O --> C3[Security Council]
    C1 --> B[Blackboard]
    C2 --> B
    C3 --> B
    B --> J[Anonymous judges]
    J --> S[Seraphiel synthesizes]
    S --> H{Do you approve?}
    H -->|Yes| D[Deploy]
    H -->|No| O
    B --> P[Providers]
    P --> G[Gemini]
    P --> C[Claude]
    P --> G2[GPT]
    P --> K[Grok]
    P --> L[Local Ollama]
```

### How a request travels

1. You: `council build "superendividamento SaaS"`
2. Orchestrator chooses Complete Mode + Dev Council
3. Analyst writes the brief → PM writes the PRD → Architect writes the architecture
4. Back and Front Devs work in parallel, reading the architecture
5. QA tests, Security reviews, DevOps prepares deploy
6. Judges evaluate anonymously, Seraphiel synthesizes
7. You approve — and only then the final code is generated

Everything is recorded in JSON: who said what, how much it cost, how long it took.

### Folder structure

```
seraphiel-council/
  council/
    core/           # orchestrator, blackboard, memory, log
    providers/      # gemini, claude, openai, grok, deepseek, ollama
    councils/       # dev/, suporte/, seguranca/, devops/, dados/
    agents/         # definition of each role
    judges/         # anonymous evaluation, faithfulness, cost
    modes/          # leve.py, medio.py, completo.py
  cli.py            # council "my question"
  api.py            # HTTP API
  COUNCIL.md        # project context, like CLAUDE.md
  tests/            # tests for each layer
  examples/         # build a SaaS from zero, step by step
  plugins/          # the community builds here
```

## Token management

A token is a piece of a word ("Seraphiel" ≈ 2–3 tokens). Each model has a context window (8k to 1M tokens) and each token costs money — that is why the budget is per agent, not per conversation.

**What we copy from LiteLLM (the standard we will use):**
- Budget per key and per team: `max_budget` (hard cap) and `soft_budget` (alert before cutting)
- Request and token limits per minute, per key, team and user
- Webhook alert when the limit is hit
- Budget reservation before execution: estimate the cost, reject before if there is no balance, then reconcile the real cost

**In our project:**
- Each agent has a cap in R$ and in tokens. Past it, it stops or switches to a cheaper model — it never blows the bill.
- Right model for the right task: simple tasks go to a cheap/fast model (Gemini Flash, DeepSeek); hard tasks go to a strong model (Claude, GPT).
- Summary, not repetition: instead of sending the whole history, the agent sends only a summary of what was already decided.
- Cache: if the question was already asked, use the saved answer.

**When context fills up — compaction:**
- Summarization: an LLM reads the history and makes a short summary that replaces the old messages — what most frameworks use.
- Isolation with summary: each agent has its own context. When a sub-agent finishes, only the final summary returns to the parent. This is the pattern of Claude Code, OpenAI, LangGraph, CrewAI and Google ADK.
- Claude Code triggers compaction from a configurable limit (default ~150k tokens, ~95% of capacity in the CLI).
- For us: each agent compacts alone at 80% of the window, and only the summary goes to the Blackboard.

**Loop limits (so it never loops forever):** LangGraph `recursion_limit: 25`, CrewAI `max_iter=10`, AutoGen `max_round=10`. In the Council: `max_iter` per agent, `max_round` per council.

On screen you see live: how much each agent spent, how much it cost in R$, how much budget is left.

## Autonomy levels (L0–L4, Google SRE standard)

| Level | Name | What it means |
|---|---|---|
| L0 | Manual | Human does everything |
| L1 | Assisted | AI analyses and suggests, human approves and executes — **project default** |
| L2 | Partial / Supervised | AI can execute, but human approves the plan first |
| L3 | High / Conditional | AI detects, decides and acts alone in well-defined scenarios, human is only notified |
| L4 | Full / Independent | AI solves alone, including what was not in the manual — not recommended to start |

The biggest jump is from L2 to L3 — when AI starts acting without asking first. In the Council, L3 only for safe tasks and with token and cost limits.

## Trigger levels

A trigger is not from the neural network itself — it is our rule for when AI wakes up and acts:

```
If QA finds a bug → trigger Dev to fix it
If cost passes R$ 5.00 → trigger an alert and switch to a cheap model
If the agent gets stuck 3 times → trigger Seraphiel to decide
If you write "aprovo" → trigger deploy
```

**The Ralph Loop** is the most famous example: a prompt is re-injected every time the agent tries to exit, until it emits the completion sentence or hits the max iterations. Standard mode: 7 iterations, then escalate to a stronger architect. Early mode: 2 iterations if it is an architecture problem or confidence < 0.5.

**In the Council:** if it fails 7x, or 2x on architecture, escalate to a strong model + notify you.

## Offline LLM fallback

If all online models fail, the Council automatically falls back to a local model on your PC (Ollama: Llama, Qwen, Mistral, DeepSeek distilled). Slower and simpler, but it keeps working — degraded mode, no stop.

## Security

- API keys only in a vault / environment variables, never in code, never on GitHub, never in logs
- Per-agent key with its own limit, no master key for everything
- Budget cap in R$ and tokens per agent, council and project
- Human approval (L1 default) for deploy, deleting data and production changes
- Code agents run in an isolated sandbox container, with an allow-list of tools only
- Sensitive data stays local (Ollama) or is masked before going to the cloud
- Anonymous evaluation + full JSON audit log

## Runs locally and in the cloud

Local first (Docker + Ollama, no cloud cost), and the same Docker image runs on AWS (ECS/EKS/Lambda), Google Cloud (Cloud Run/GKE), Azure (Container Apps/AKS), Railway, Render, Fly.io, DigitalOcean, or any VPS / Kubernetes cluster.


## "Council + Constellation + Office" architecture — v0.1

> **Architecture name: Council + Constellation + Office.**
> Each piece already exists separately — the novelty is the combination. It is not a copy of CrewAI or BMAD.

| Layer | What it does | Where the idea came from |
|---|---|---|
| **(a) Multi-model council** | Gemini, Claude, GPT, Grok, DeepSeek answer in parallel and evaluate each other anonymously; Seraphiel chairs and synthesizes agreements and disagreements | AI council + anonymous evaluation |
| **(b) Pluggable multi-area councils** | Dev, Support, DevOps, Security (Blue vs Red), Data, Management, ML, RAG — each with roles, judges and criteria | Enoch Oracle plug-ins |
| **(c) Blackboard** | Shared context: every agent reads and writes on the board, never directly to another agent | Blackboard / shared memory |
| **(d) Budget + triggers** | Token/R$ cap per agent; compaction at 80%; Ralph trigger — 7x failure, 2x on architecture, escalate to a stronger model | LiteLLM + Ralph Loop + Claude Code |
| **(e) Autonomy L0–L4** | Default L1 (AI suggests, human approves); L3 only for safe tasks with a limit | Google SRE |
| **(f) Live visualisation** | Cyber-corporate 3D office + Constellation show the SAME run: people walking, stars lighting up | This project's prototypes |
| **(g) Provider layer** | LiteLLM/OpenRouter + Ollama offline as automatic fallback | LiteLLM + Ollama |
| **(h) Guardrails** | Clean Architecture, sandbox, anonymous evaluation, auditable JSON log | Clean Architecture + TDD |

## Models (LLMs) — online and offline

> Adding a model is one line: name + key (or `"local"`), no code change. See `council/providers/base.py`.

**Online — commercial, via API:**
OpenAI GPT-5, GPT-4o · Anthropic Claude Opus, Sonnet, Haiku · Google Gemini 2.5 Pro, Flash · xAI Grok 4 · DeepSeek V3, R1 · Mistral Large, Codestral · Alibaba Qwen Max · Moonshot Kimi K2 · Zhipu GLM-4.6 · Cohere Command R+

**Online — aggregators (1 key, many models):**
OpenRouter · LiteLLM · Together AI · Fireworks · Groq (very fast) · Cerebras

**Offline — on your PC, via Ollama / LM Studio:**
Llama 3.3, Llama 4 · Qwen 2.5 Coder, Qwen3 · Mistral 7B, Mixtral · DeepSeek-R1 distilled · Gemma 3 · Phi-4 · StarCoder2

## Offline fallback (Ollama)

If every online model fails, the Council automatically falls back to local Ollama — degraded mode, but it keeps running.

| Mode | Behaviour |
|---|---|
| **Online-first** (default) | Online first; local only if online fails |
| **Local-first** | Simple and private tasks go local; online only when needed |
| **Local-only** | Fully offline mode — nothing leaves your machine |

On screen you see: "Online failed, switched to local Ollama — degraded mode, but working".

## Layered security

1. **Secrets never leave their place** — keys only in a vault / environment variable, never in code, never on GitHub, never in logs. Each agent has its own key with a limit.
2. **Budget as a brake** — cap in R$ and tokens per agent, council and project (`max_budget` / `soft_budget`, LiteLLM standard). Past R$ 5, alert and switch to a cheap or local model.
3. **Autonomy with a human lock** — default L1: AI suggests, you approve. Deploy, deleting data and touching production always need your "aprovo".
4. **Sandbox** — code agents run in an isolated container, with no access to your machine, internal network or personal files. A tool only does what is on the allow-list.
5. **Anonymous evaluation + audit log** — judges evaluate without knowing who wrote it; everything in JSON: who said what, which model, how much it cost.
6. **Sensitive data stays local** — CPF, contracts and client data only go to a local model (Ollama) or are masked before going to the cloud.

## Runs locally and in the cloud

The same Docker image runs everywhere — local first, cloud when you want:

- **Local:** Docker + Ollama, no cloud cost, your data stays with you
- **AWS:** ECS, EKS (Kubernetes), Lambda, EC2
- **Google Cloud:** Cloud Run, GKE, Compute Engine
- **Microsoft Azure:** Container Apps, AKS, App Service
- **Simple and cheap:** Railway, Render, Fly.io, DigitalOcean
- **Others:** any VPS or Kubernetes cluster, home server, Raspberry Pi

In the cloud, Ollama is optional (without GPU, use only online models). Keys go via environment variables, different per cloud.

## In practice — how you use it

### Example 1: build a SaaS from zero

You write only this, in Portuguese:

> "Cria um SaaS para escritório de advocacia gerenciar superendividamento, com portal do cliente para subir documentos"

1. **The council wakes up** — Seraphiel calls the Dev council and asks Gemini, Claude, GPT and Grok at the same time.
2. **They debate, you watch** — Mary (Analyst) asks which documents the client must upload; John (PM) writes the PRD with the 6 form sections; Winston (Architect) draws the architecture; Amelia (Dev) builds the API and screens; QA tests; Red Team tries to break it and Blue fixes it. In the 3D office they walk and talk; in the Constellation, the stars light up.
3. **You approve with 1 click** — read Seraphiel's synthesis (agreements and disagreements) and click **Approve**. Nothing moves forward without you.
4. **If the internet fails, it continues** — automatic fallback to local Ollama, degraded mode.
5. **Delivery** — code, passing tests, documentation and a JSON log (who did what, how much it cost, how long it took).

### Example 2: night shift

You, on the 00:00–08:00 shift, write:

> "O Kafka está com backlog, o que eu faço?"

The council answers in 1 minute, with cited steps and without inventing:
1. Check the consumer-group lag and which partition is stuck.
2. Check the consumer logs before restarting anything.
3. Do not discard messages without confirming transactional integrity.

If the answer is not in the base, it says "I don't know" — like Aegis Support.

## Current status — v0.1.0 (skeleton, 09/12/2026)

Local skeleton created at `~/workspace/projetos-github/seraphiel-council/` — **no GitHub repo yet, no push, no real LLM call** (providers are interfaces/stubs). Tests: **27 passing** (`python3 -m unittest discover -s tests`). CLI and API verified (`python3 cli.py build "..."` and `GET /saude`, `POST /perguntar`).

## Next steps

1. Review this document with Sérgio (repo name, MIT licence, main language).
2. Create the GitHub repo with this README + folder skeleton.
3. First council working with free Gemini (Light mode, L1) — only after Sérgio provides a key, never hardcoded.
4. Then: live token panel and 3D office connected to the real council.

## Research sources (09/12/2026)

- CrewAI ~61.6k stars, LangGraph ~46k, AutoGen ~62k and archived 20/11/2026 — GitHub API via https://www.pondero.ai/agents/guides/top-open-source-ai-tools-github-ranked/ (07/12/2026) and https://www.agentsidekick.dev/reports/open-source-agent-infrastructure/ (09/12/2026).
- LiteLLM (budget, `max_budget`/`soft_budget`, budget reservation), compaction (Claude Code), loop limits (LangGraph/CrewAI/AutoGen), autonomy L0–L4 (Google SRE) and Ralph Loop — research done in the 09/12/2026 conversation, at Sérgio's request.
