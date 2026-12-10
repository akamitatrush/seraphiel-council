# Exemplo — SaaS de superendividamento (fluxo esperado)

> Pedido do usuário (português):
> "Cria um SaaS para escritório de advocacia gerenciar superendividamento,
> com portal do cliente para subir documentos"

## Fluxo (modo completo, conselho dev)
1. Mary (Analista) — brief: 6 seções do formulário (dados, despesas fixas,
   descontos, dívidas mensais, dívidas vencidas, documentos).
2. John (PM) — PRD: portal do cliente, pré-verificação de IA, fila do advogado.
3. Winston (Arquiteto) — arquitetura: API + front, banco, fila, RAG da Lei 14.181/2021.
4. Amelia (Dev) — código: API + telas, em paralelo Back/Front.
5. QA — testes: totais automáticos, documentos obrigatórios, carta de renegociação.
6. Red (Red Team) — tenta quebrar: upload malicioso, dado sensível exposto.
   Blue/Segurança responde e corrige.
7. Juízes avaliam anonimamente; Seraphiel sintetiza acordos e divergências.
8. Você aprova com 1 clique ("aprovo") — só aí gera o código final.

## Entrega
Código + testes passando + documentação + log em JSON
(quem disse o quê, qual modelo, quanto custou, quanto tempo levou).

## Se a internet cair
Fallback automático para Ollama local — modo degradado, continua trabalhando.
