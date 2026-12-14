"""Páginas da wiki no site: o `_Sidebar.md` dela define as abas, a ordem e os nomes."""

import re
import subprocess
from dataclasses import dataclass
from pathlib import Path

WIKI_URL = "https://github.com/Maria-Cacau/MC-DesignSystem.wiki.git"
_SECTION = re.compile(r"^\*\*([^\[\]*]+)\*\*$")
_ITEM = re.compile(r"^- \[\[([^\]|]+)(?:\|([^\]]+))?\]\]$")
_WIKI_LINK = re.compile(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]")
_LINK = re.compile(r"\]\((?!https?:|mailto:|#)([^)#\s]+)(#[^)]*)?\)")


@dataclass(frozen=True)
class WikiPage:
    """Página listada no menu da wiki."""

    name: str
    title: str
    section: str

    @property
    def path(self) -> str:
        """Caminho da página no site, dentro da pasta da seção."""
        return f"{_slug(self.section)}/{_slug(self.name)}.md"


def _slug(text: str) -> str:
    plain = text.lower().translate(str.maketrans("áâãàéêíóôõúç", "aaaaeeiooouc"))
    return re.sub(r"[^a-z0-9]+", "-", plain).strip("-")


def clone(target: Path) -> Path:
    """Baixa a wiki publicada em `target`."""
    subprocess.run(["git", "clone", "-q", "--depth=1", WIKI_URL, target], check=True)
    return target


def pages(wiki: Path) -> list[WikiPage]:
    """Páginas do `_Sidebar.md`, na ordem dele; as que vêm antes da primeira seção ficam de fora."""
    found, section = [], ""
    for line in (wiki / "_Sidebar.md").read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if title := _SECTION.match(line):
            section = title[1]
        elif section and (item := _ITEM.match(line)):
            name = item[2] or item[1]
            found.append(WikiPage(name.replace(" ", "-"), item[1], section))
        elif section and line:
            raise ValueError(f"_Sidebar.md has a line the site cannot read: {line!r}")
    if not found:
        raise ValueError("_Sidebar.md has no section with pages")
    return found


def _convert(text: str, page: WikiPage, known: dict[str, WikiPage]) -> str:
    """Troca os links da wiki pelos do site; um link para página fora do menu é erro."""

    def target(name: str) -> str:
        linked = known.get(name.replace(" ", "-"))
        if linked is None:
            raise ValueError(
                f"{page.name}.md links to {name!r}, which is not in the menu"
            )
        return f"../{linked.path}"

    text = _WIKI_LINK.sub(lambda m: f"[{m[1]}]({target(m[2] or m[1])})", text)
    return _LINK.sub(
        lambda m: m[0] if m[1].startswith("../") else f"]({target(m[1])}{m[2] or ''})",
        text,
    )


def write_wiki(wiki: Path, root: Path) -> list[dict[str, list]]:
    """Escreve as páginas da wiki em `root` e devolve uma aba por seção."""
    listed = pages(wiki)
    known = {page.name: page for page in listed}
    navigation: dict[str, list] = {}
    for page in listed:
        text = (wiki / f"{page.name}.md").read_text(encoding="utf-8")
        target = root / page.path
        target.parent.mkdir(exist_ok=True)
        target.write_text(_convert(text, page, known), encoding="utf-8")
        navigation.setdefault(page.section, []).append({page.title: page.path})
    return [{section: items} for section, items in navigation.items()]
