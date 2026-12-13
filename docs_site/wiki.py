"""Textos da wiki no site: a wiki guarda os arquivos, e `catalog.py` diz quais entram e onde."""

import re
import subprocess
from dataclasses import dataclass
from pathlib import Path

WIKI_URL = "https://github.com/Maria-Cacau/MC-DesignSystem.wiki.git"
_WIKI_LINK = re.compile(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]")
_LINK = re.compile(r"\]\((?!https?:|mailto:|#)([^)#\s]+)(#[^)]*)?\)")


@dataclass(frozen=True)
class WikiPage:
    """Página da wiki que aparece no site: arquivo, nome no menu e aba."""

    name: str
    title: str
    section: str

    @property
    def path(self) -> str:
        """Caminho da página no site, dentro da pasta da aba."""
        return f"{_slug(self.section)}/{_slug(self.name)}.md"


def _slug(text: str) -> str:
    plain = text.lower().translate(str.maketrans("áâãàéêíóôõúç", "aaaaeeiooouc"))
    return re.sub(r"[^a-z0-9]+", "-", plain).strip("-")


def clone(target: Path) -> Path:
    """Baixa a wiki publicada em `target`."""
    subprocess.run(["git", "clone", "-q", "--depth=1", WIKI_URL, target], check=True)
    return target


def pages(catalog: dict[str, dict[str, str]]) -> list[WikiPage]:
    """Páginas de `catalog`, na ordem do menu."""
    return [
        WikiPage(name, title, section)
        for section, items in catalog.items()
        for name, title in items.items()
    ]


def _convert(text: str, page: WikiPage, known: dict[str, WikiPage]) -> str:
    """Troca os links da wiki pelos do site; um link para página fora dele é erro."""

    def target(name: str) -> str:
        linked = known.get(name.replace(" ", "-"))
        if linked is None:
            raise ValueError(
                f"{page.name}.md links to {name!r}, which is not in the site catalog"
            )
        return f"../{linked.path}"

    text = _WIKI_LINK.sub(lambda m: f"[{m[1]}]({target(m[2] or m[1])})", text)
    return _LINK.sub(
        lambda m: m[0] if m[1].startswith("../") else f"]({target(m[1])}{m[2] or ''})",
        text,
    )


def write_wiki(
    wiki: Path, root: Path, catalog: dict[str, dict[str, str]]
) -> list[dict[str, list]]:
    """Escreve as páginas da wiki em `root` e devolve o menu das abas dela."""
    listed = pages(catalog)
    known = {page.name: page for page in listed}
    navigation: dict[str, list] = {}
    for page in listed:
        text = (wiki / f"{page.name}.md").read_text(encoding="utf-8")
        target = root / page.path
        target.parent.mkdir(exist_ok=True)
        target.write_text(_convert(text, page, known), encoding="utf-8")
        navigation.setdefault(page.section, []).append({page.title: page.path})
    return [{section: items} for section, items in navigation.items()]
