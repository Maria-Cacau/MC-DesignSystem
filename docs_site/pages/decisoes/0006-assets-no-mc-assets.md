# 0006 · Assets centralizados no MC-Assets

- **Data:** 2026-12-12
- **Status:** aceita

## Contexto

Imagens e fontes eram copiadas entre repositórios, inclusive imagens do app dentro do DS.

## Decisão

Os assets ficam no repositório MC-Assets, publicado como pacote `mc-assets`, com os enums `MCAssets` e `MCFonts` gerados. As imagens do app saíram do DS.

## Consequências

- Um único lugar para cada asset.
- O DS só carrega o que é dele (a fonte de ícones).
