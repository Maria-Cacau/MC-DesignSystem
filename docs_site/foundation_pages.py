"""Páginas dos fundamentos, geradas dos tokens: cores, tipografia, ícones e espaçamento."""

import dataclasses
import shutil
from importlib.resources import as_file, files
from pathlib import Path

from PyQt6.QtGui import QColor, QFont

from mc_designsystem.tokens import (
    COLORS,
    LAYOUT,
    TYPOGRAPHY,
    DSFontFamily,
    DSIcon,
    DSPalette,
    DSPaletteRole,
    DSTypographyToken,
)

from .api import members

_COLOR_GROUPS = {"bg": "Fundo", "fg": "Texto", "border": "Borda", "status": "Status"}
_PX_PER_PT = 96 / 72
_SPACE_SCALE = 4
_PILL_PREVIEW = 32


def _swatches(colors: dict[str, QColor]) -> str:
    items = [
        f'<div><i style="background:{color.name()}"></i><code>{name}</code>'
        f"<span>{color.name().upper()}</span></div>"
        for name, color in colors.items()
    ]
    return "\n".join(['<div class="mc-sw">', *items, "</div>\n"])


def _colors() -> str:
    tokens = {
        field.name: getattr(COLORS, field.name) for field in dataclasses.fields(COLORS)
    }
    lines = [
        "# Cores\n",
        (
            "Cada cor tem um papel, e o componente pede o papel, não o código. Para mudar as cores "
            "de um componente, passe outra `DSPalette`.\n"
        ),
    ]
    for prefix, title in _COLOR_GROUPS.items():
        group = {
            name: color
            for name, color in tokens.items()
            if name.startswith(f"{prefix}_")
        }
        lines += [f"## {title}\n", _swatches(group)]
    palette = DSPalette()
    roles = {role.value: palette.color(role) for role in DSPaletteRole}
    lines += [
        "## Papéis da paleta\n",
        "O que cada campo da `DSPalette` pinta, com o valor padrão.\n",
        _swatches(roles),
        "## Criar uma paleta\n",
        *[f"::: {path}\n" for path in members(DSPalette).methods.values()],
    ]
    return "\n".join(lines)


def _type_sample(name: str, token: DSTypographyToken) -> str:
    mono = token.family is DSFontFamily.MONO
    weight = QFont.Weight(token.weight)
    return (
        f'<div><p class="{"mono" if mono else "sans"}" style="font-size:'
        f'{token.size_pt * _PX_PER_PT:.1f}px;font-weight:{weight.value}">'
        f"{'ORD-0001 128,50' if mono else 'Pedidos da semana'}</p>"
        f"<code>{name}</code><span>{token.size_pt} pt · {weight.name}</span></div>"
    )


def _typography() -> str:
    samples = [
        _type_sample(name, token)
        for name, token in vars(type(TYPOGRAPHY)).items()
        if isinstance(token, DSTypographyToken)
    ]
    return "\n".join(
        [
            "# Tipografia\n",
            (
                f"{DSFontFamily.SANS.value.name} nos textos e {DSFontFamily.MONO.value.name} em "
                "códigos e números. As duas vêm do Windows; em outro sistema, o navegador mostra uma "
                "fonte parecida.\n"
            ),
            '<div class="mc-ty">',
            *samples,
            "</div>\n",
        ]
    )


def _icons() -> str:
    items = [
        f"<div><i>&#x{ord(icon.value):x};</i><code>{icon.name}</code></div>"
        for icon in DSIcon
    ]
    return "\n".join(
        [
            "# Ícones\n",
            (
                "Os ícones são uma fonte, a `mc-icons`: ganham a cor e o tamanho do texto. Chame "
                "`load_fonts()` uma vez, depois de criar a `QApplication`.\n"
            ),
            (
                "```python\nfrom mc_designsystem.components import DSImage\n"
                "from mc_designsystem.tokens import DSIcon\n\n"
                "image = DSImage.from_icon(DSIcon.SEARCH)\n```\n"
            ),
            '<div class="mc-ic">',
            *items,
            "</div>\n",
        ]
    )


def _layout() -> str:
    values = {
        field.name: getattr(LAYOUT, field.name) for field in dataclasses.fields(LAYOUT)
    }
    spaces = [
        f'<div><code>{name}</code><i style="width:{value * _SPACE_SCALE}px"></i>'
        f"<span>{value} px</span></div>"
        for name, value in values.items()
        if name.startswith("space")
    ]
    radii = [
        f'<div><i style="border-radius:{min(value, _PILL_PREVIEW)}px"></i>'
        f"<code>{name}</code></div>"
        for name, value in values.items()
        if name.startswith("radius")
    ]
    return "\n".join(
        [
            "# Espaçamento e cantos\n",
            "Distâncias e raios em pixels. O número no nome é o valor.\n",
            "## Espaçamento\n",
            '<div class="mc-sp">',
            *spaces,
            "</div>\n",
            "## Cantos\n",
            '<div class="mc-ra">',
            *radii,
            "</div>\n",
        ]
    )


_PAGES = {
    "Cores": ("cores.md", _colors),
    "Tipografia": ("tipografia.md", _typography),
    "Ícones": ("icones.md", _icons),
    "Espaçamento e cantos": ("espacamento.md", _layout),
}


def write_foundations(root: Path) -> list:
    """Escreve as páginas dos fundamentos e a fonte de ícones; devolve o menu delas."""
    folder = root / "fundamentos"
    folder.mkdir(parents=True, exist_ok=True)
    assets = root / "assets"
    assets.mkdir(exist_ok=True)
    font = files("mc_designsystem") / "assets" / DSFontFamily.ICON.value.file
    with as_file(font) as path:
        shutil.copy(path, assets / "mc-icons.ttf")
    for name, build in _PAGES.values():
        (folder / name).write_text(build(), encoding="utf-8")
    return [{title: f"fundamentos/{name}"} for title, (name, _) in _PAGES.items()]
