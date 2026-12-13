# 0005 · Fontes

- **Data:** 2026-12-12
- **Status:** aceita

## Contexto

O DS usa Segoe UI Variable (sans), Cascadia Code (mono) e uma fonte de ícones própria.

## Decisão

- Segoe UI Variable vem do sistema.
- Cascadia Code virá do `mc-assets`; hoje vem do sistema no runner.
- O pacote carrega só a `mc-icons`.

## Consequências

- O pacote fica leve e sem fonte de terceiros redistribuída.
- Até a Cascadia entrar no `mc-assets`, o visual mono depende do sistema.
