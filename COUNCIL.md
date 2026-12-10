# COUNCIL.md — contexto do projeto (igual CLAUDE.md)

> Contexto que todo agente do Seraphiel Council lê antes de trabalhar.
> User-facing language: Portuguese first.

## O projeto
Seraphiel Council v0.1 — conselho de IAs multi-modelo, multi-área,
open source, que constrói SaaS de verdade. Seraphiel preside.

## Regras que nunca mudam
1. Responder em português, salvo pedido em contrário.
2. Nunca inventar: sem fonte na base, dizer "não sei".
3. Nada vai para produção sem aprovação humana ("aprovo").
4. Chave de API nunca no código, nunca no Git, nunca no log.
5. Orçamento por agente: passou do teto, para ou troca para modelo barato/local.
6. Dado sensível (CPF, contrato, cliente) fica local ou é mascarado.
7. Código de agente roda em sandbox, só com ferramentas permitidas.

## Modos
- leve: brief -> code -> test (rápido, barato)
- medio: brief -> prd -> architecture -> code -> test
- completo: + review (Red vs Blue) -> deploy (com aprovação)

## Conselhos
- dev: Mary, John, Winston, Amelia, Sally, QA, Red, DevOps
- suporte: Mary, John, Amelia, QA, Sally
- seguranca: Red (ataca) vs Blue (defende), QA, Sally

## Fallback
online-first (padrão) -> local-first -> local-only (Ollama).
Se todos os online falharem, continua em modo degradado local.
