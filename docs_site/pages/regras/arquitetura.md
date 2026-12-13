# Arquitetura

## Camadas

Tudo em `src/mc_designsystem/`:

| Pasta | O que guarda |
|---|---|
| `tokens/` | Cores, tipografia, layout, paleta, status, ícones e fontes |
| `components/` | Um pacote por família (`buttons/`, `dialogs/`, `inputs/`…) |
| `helpers/` | Utilitários reaproveitáveis (identificadores, máscaras, seleção, validadores, hover) |
| `motion/` | Animações |
| `handlers/` | Controladores de comportamento (ex.: loading) |

## Nomes

- **Prefixo `DS` em todo tipo do DS**: classes, enums, protocols e mixins — inclusive os privados (`_DS…`).
- **Enum, não string**, para conjunto fechado de valores (ex.: `DSPaletteRole`).
- **Nome pelo propósito, não pela tecnologia.**
- **Tokens genéricos**, não específicos de um componente.

## Mixins

O mixin é dono do próprio estado:

- inicializa em `_init_x()` (ou `_setup_palette()`);
- expõe a API como property + `set_x()`;
- sem prefixo `_ds_` nos atributos e sem `getattr` com valor padrão para ler o próprio estado.

## Imagens, ícones e assets

- **Imagem só via `DSImage`** — nada de `QPixmap`/`QIcon` direto.
- **Ícone é fonte**: glifo da fonte `mc-icons`, escolhido por `DSIcon`.
- O pacote só carrega **fontes** (os ícones). Imagens do app não ficam no DS.
- Assets compartilhados ficam centralizados no repositório MC-Assets (pacote `mc-assets`) — ver [ADR 0006](../decisoes/0006-assets-no-mc-assets.md).
