# 0009 · Diálogo nativo do Windows vestido com o DS

- **Data:** 2026-12-12
- **Status:** aceita

## Contexto

O app precisa de diálogos com a janela nativa do Windows e o visual do DS, sem que cada tela reimplemente o fluxo.

## Decisão

`DSDialog` usa a janela nativa vestida com o DS e é montado uma vez pelo construtor (`model`, `content`, `actions`, `width`). O conteúdo é uma view genérica do consumidor. A validação mora na ação (`on_trigger`), não no diálogo.

## Consequências

- O diálogo não conhece o formulário que exibe.
- Cada ação decide se fecha o diálogo.
