# 0003 · Sem opacidade em tokens

- **Data:** 2026-12-12
- **Status:** aceita

## Contexto

Tokens com alpha não se traduzem bem para outras plataformas e escondem a cor real.

## Decisão

Tokens são só cores sólidas. O alpha é aplicado pelo componente. O desabilitado do `DSButton` usa a transparência padrão e não é sobrescrito.

## Exceção

Cores de estado em `DSPalette` — `text_disabled` com alpha, `focus_ring` e `shadow` derivados com alpha — podem carregar opacidade. São cores de estado derivadas, não de marca: o alpha é parte do significado delas. A regra segue valendo para as cores de marca.

## Consequências

- Os tokens servem a web e mobile futuros sem conversão.
- Cada componente declara a transparência que usa.
