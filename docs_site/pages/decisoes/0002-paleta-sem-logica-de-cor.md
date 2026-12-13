# 0002 · Paleta sem lógica de cor

- **Data:** 2026-12-12
- **Status:** aceita

## Contexto

Componentes precisam de variações de cor (marca, escuro, status) sem que o DS adivinhe a cor certa.

## Decisão

`DSPalette` é só um grupo de cores por papel (`DSPaletteRole`). O DS não escolhe cor por claridade ou contraste. Customizar é passar outra paleta; atalhos como `from_accent(color, on_color=...)` só derivam valores fixos da cor recebida (`fill_hover = color.darker(110)`, `tint` com alpha fixo), sem escolher cor; o consumidor passa `on_color` explicitamente.

## Consequências

- O resultado é previsível: a cor que aparece é a que foi passada.
- O consumidor decide o contraste (ex.: passa `on_color`).
