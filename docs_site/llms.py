"""O site em texto, para quem lê com uma IA (https://llmstxt.org), e a conferência dele."""

import re
from pathlib import Path
from urllib.parse import urljoin

_FULL = "llms-full.txt"
_PREPROCESS = Path(__file__).with_name("llms_preprocess.py")
_BLOCK = re.compile(r"#|\||```|~~~|>|!|<|[-*+] |\d+\. ")
_TAB_TITLE = re.compile(r"\A---\ntitle: (.+ · .+)\n---\n")
# Uma marca seguida de minúscula, ou de "ex", é abreviação.
_SENTENCE_END = re.compile(r"(?<!\bex)(?<!\bEx)[.!?](?= [^a-zà-ú]|$)")


def _paths(entry: str | list | dict) -> list[str]:
    """Páginas de uma entrada do menu, na ordem dele."""
    if isinstance(entry, str):
        return [entry]
    children = entry.values() if isinstance(entry, dict) else entry
    return [path for child in children for path in _paths(child)]


def describe(markdown: str, path: str) -> str:
    """Primeira frase do parágrafo logo abaixo do título da página, sem os links.

    Args:
        markdown: Texto da página, com ou sem o bloco de metadados no começo.
        path: Arquivo da página, citado no erro.

    Returns:
        A frase que descreve a página no `llms.txt`. Uma aba de componente, que no menu só tem o
        nome dela, leva antes o título da página.

    Raises:
        ValueError: Se não houver um parágrafo abaixo do título.
    """
    body = re.sub(r"\A---\n.*?\n---\n", "", markdown, flags=re.DOTALL).strip()
    lead = re.sub(r"\A# .*", "", body).strip().split("\n\n", 1)[0]
    if not lead or _BLOCK.match(lead):
        raise ValueError(f"{path} has no paragraph under its title, to describe it")
    text = " ".join(re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", lead).split())
    end = _SENTENCE_END.search(text)
    sentence = text[: end.end()] if end else text
    tab = _TAB_TITLE.match(markdown)
    return f"{tab[1]}: {sentence}" if tab else sentence


def plugin(navigation: list[dict], root: Path, site_url: str, repo_url: str) -> dict:
    """Configuração do plugin `llmstxt`, com uma seção por aba do menu.

    Args:
        navigation: O menu do site.
        root: Pasta com as páginas em Markdown.
        site_url: Endereço do site, com a barra no fim.
        repo_url: Endereço do repositório.

    Returns:
        A entrada da lista `plugins` do Zensical.
    """
    sections = {
        title: [
            {path: describe((root / path).read_text(encoding="utf-8"), path)}
            for path in _paths(children)
        ]
        for entry in navigation
        for title, children in entry.items()
    }
    return {
        "llmstxt": {
            "full_output": _FULL,
            "markdown_description": (
                f"[Todas as páginas em um arquivo]({site_url}{_FULL}), "
                f"[repositório no GitHub]({repo_url})."
            ),
            "preprocess": str(_PREPROCESS),
            "sections": sections,
        }
    }


def _read(file: Path) -> str:
    return file.read_text(encoding="utf-8") if file.is_file() else ""


def _missing_copy(
    path: str, address: str, index: str, full: str, copy: str
) -> list[str]:
    checks = {
        "Markdown copy": copy,
        "entry in llms.txt": f"(<{address}>)" in index,
        f"text in {_FULL}": copy and copy in full,
    }
    return [f"{path}: {what}" for what, found in checks.items() if not found]


def _wrong_pointers(path: str, html: str, address: str, site_url: str) -> list[str]:
    head, _, body = html.partition("</head>")
    line = re.search(r'</h1><p class="mc-ai">(.*?)</p>', body, re.DOTALL)
    page = address.removesuffix("index.md")
    checks = {
        "line under the title": (
            re.findall(r'href="([^"]*)"', line[1]) if line else [],
            [address, site_url + _FULL],
        ),
        "describedby link": (
            re.findall(r'<link rel="describedby" href="([^"]*)">', head),
            [site_url + "llms.txt"],
        ),
        "alternate link": (
            re.findall(
                r'<link rel="alternate" type="text/markdown" href="([^"]*)">', head
            ),
            [address],
        ),
    }
    return [
        f"{path}: {what}"
        for what, (links, expected) in checks.items()
        if [urljoin(page, link) for link in links] != expected
    ]


def broken(navigation: list[dict], site: Path, site_url: str) -> list[str]:
    """O que falta para cada página do menu estar em texto e apontar para ele.

    Args:
        navigation: O menu do site.
        site: Pasta do site montado.
        site_url: Endereço do site, com a barra no fim.

    Returns:
        Um item por falta, com a página e o que faltou; vazio quando está tudo certo.
    """
    index, full = _read(site / "llms.txt"), _read(site / _FULL)
    found = []
    for path in _paths(navigation):
        source = Path(path)
        folder = source.parent if source.stem == "index" else source.with_suffix("")
        copy_path = (folder / "index.md").as_posix()
        address = site_url + copy_path
        found += _missing_copy(
            path, address, index, full, _read(site / copy_path).strip()
        )
        html = _read(site / folder / "index.html")
        found += _wrong_pointers(path, html, address, site_url)
    return found
