# Plugins — a comunidade cria aqui

> Como criar um conselho, um cargo, um modelo ou um juiz novo.

## Um conselho novo
1. Crie `council/councils/meu_conselho.py` com um `Council(name=..., roles=[...], role_by_step={...})`.
2. Registre em `council/councils/__init__.py` (`COUNCILS["meu_conselho"] = ...`).
3. Adicione testes em `tests/test_councils.py`.

## Um cargo novo
Adicione uma entrada em `council/agents/roles.yaml` — sem mudar código:
```yaml
- name: Novo
  role: Dev
  model: gemini-2.5-flash
  style: descolado
```

## Um modelo novo
Adicione uma linha em `council/providers/base.py` (`MODELS`):
` "meu-modelo": ("Vendor", "online", "MINHA_API_KEY"),`
ou `"local"` no lugar da variável de ambiente, para modelo offline.

## Um juiz novo
Crie em `council/judges/` uma função `judge(answers) -> list` e registre no orquestrador.
