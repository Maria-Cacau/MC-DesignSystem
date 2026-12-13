# 0001 · DS como pacote Python em repositório próprio

- **Data:** 2026-12-12
- **Status:** aceita

## Contexto

O design system nasceu dentro do Maria-Cacau-App e precisava evoluir com versão e testes próprios, pensado como base escalável.

## Decisão

O DS vive no repositório MC-DesignSystem e é publicado no PyPI como `mc-designsystem` (import `mc_designsystem`). O app trava a versão com `==`.

## Consequências

- Mudança no DS só chega ao app com uma nova versão publicada e o bump explícito no app.
- O DS tem CI, release e snapshots próprios.
