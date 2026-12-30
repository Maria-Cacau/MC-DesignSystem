"""Ajusta o HTML de uma página antes de ele virar texto; o site em si não muda.

O Zensical executa este arquivo pelo caminho e chama `preprocess`. Os quadros de cores, tipos,
ícones e medidas são desenhos: sem o ajuste, os valores saem colados e os ícones, ilegíveis. E a
limpeza do texto descarta os rótulos da API, como `writable`.
"""

import re
from pathlib import Path

from mc_designsystem.tokens import DSFontFamily

_BOARD = re.compile(
    r'<div class="mc-(?:sw|ic|ty|sp|ra)">\s*((?:<div>.*?</div>\s*)+)</div>', re.DOTALL
)
_ITEM = re.compile(r"<div>(.*?)</div>", re.DOTALL)
_SAMPLE = re.compile(r'<p class="(sans|mono)"[^>]*>.*?</p>', re.DOTALL)
_DRAWING = re.compile(r"<i\b[^>]*>.*?</i>", re.DOTALL)
_LABELS = re.compile(
    r'<span class="doc doc-labels">\s*((?:<small\b[^>]*><code>[^<]*</code></small>\s*)+)</span>'
)
_FAMILIES = {"sans": DSFontFamily.SANS, "mono": DSFontFamily.MONO}
# As abas de um componente têm o mesmo título na página; no texto, cada uma diz qual é.
_TABS = {"api/index.md": "API", "acessibilidade/index.md": "Acessibilidade"}


def _item(match: re.Match) -> str:
    sample = _SAMPLE.search(match[1])
    text = _DRAWING.sub("", _SAMPLE.sub("", match[1]))
    text = re.sub(r"</code>\s*<span>", "</code>: ", text).replace("</span>", "")
    if sample:
        text += f" · {_FAMILIES[sample[1]].value.name}"
    return f"<li>{text.strip()}</li>"


def _board(match: re.Match) -> str:
    return f"<ul>{_ITEM.sub(_item, match[1])}</ul>"


def _labels(match: re.Match) -> str:
    return f" ({', '.join(re.findall(r'<code>([^<]*)</code>', match[1]))})"


def preprocess(html: str, output: str) -> str:
    """Troca os quadros por listas, separa o nome da versão, nomeia a aba e mantém os rótulos.

    Args:
        html: Conteúdo da página.
        output: Caminho do arquivo de texto no site.

    Returns:
        O HTML que será convertido em Markdown.
    """
    for suffix, tab in _TABS.items():
        if Path(output).as_posix().endswith(f"/{suffix}"):
            html = html.replace("</h1>", f" · {tab}</h1>", 1)
    html = html.replace(
        "</code><span>mc-designsystem ", "</code> · <span>mc-designsystem "
    )
    return _BOARD.sub(_board, _LABELS.sub(_labels, html))
