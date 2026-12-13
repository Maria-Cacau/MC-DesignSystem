# 0004 · Snapshots gerados e comparados só no Windows

- **Data:** 2026-12-12
- **Status:** aceita

## Contexto

O app é Windows-first. A fonte Segoe UI Variable vem do sistema e não é redistribuível, então outro sistema renderiza diferente.

## Decisão

As imagens de snapshot são geradas e comparadas só no runner Windows da CI. Fora do Windows, os testes de snapshot pulam (`MC_SNAPSHOT_ANY_OS=1` força uma prévia local).

## Consequências

- A baseline é fiel ao que o usuário vê.
- Quem desenvolve em macOS/Linux depende da CI para validar o visual.
