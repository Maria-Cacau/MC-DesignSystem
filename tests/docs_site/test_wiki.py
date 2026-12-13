"""Scenarios of docs_site/wiki.py:

- The catalog gives the tabs, the order and the titles
- Each section becomes a tab with its pages
- Wiki links become links between site pages
- External links and anchors stay
- A link to a page outside the catalog fails with its name
"""

import pytest

from docs_site.wiki import pages, write_wiki

CATALOG = {
    "Regras": {"Arquitetura": "Arquitetura", "Novo-componente": "Novo componente"},
    "Decisões": {"ADR-0001-Fontes": "0001 · Fontes"},
}


@pytest.fixture
def wiki(tmp_path):
    folder = tmp_path / "wiki"
    folder.mkdir()
    texts = {
        "Home": "# Home",
        "Arquitetura": "Ver [ADR](ADR-0001-Fontes) e [[Novo componente|Novo-componente]].",
        "Novo-componente": "[guia](https://x.y/z) e [parte](#parte)",
        "ADR-0001-Fontes": "Ver [[Arquitetura]] e [regras](Arquitetura#camadas).",
    }
    for name, text in texts.items():
        (folder / f"{name}.md").write_text(text, encoding="utf-8")
    return folder


@pytest.fixture
def root(tmp_path):
    folder = tmp_path / "docs"
    folder.mkdir()
    return folder


class TestPages:
    def test_the_catalog_gives_the_tabs_the_order_and_the_titles(self):
        # When
        found = [(page.section, page.title, page.path) for page in pages(CATALOG)]
        # Then
        assert found == [
            ("Regras", "Arquitetura", "regras/arquitetura.md"),
            ("Regras", "Novo componente", "regras/novo-componente.md"),
            ("Decisões", "0001 · Fontes", "decisoes/adr-0001-fontes.md"),
        ]


class TestWriteWiki:
    def test_each_section_becomes_a_tab_with_its_pages(self, wiki, root):
        # When
        navigation = write_wiki(wiki, root, CATALOG)
        # Then
        assert [next(iter(tab)) for tab in navigation] == ["Regras", "Decisões"]
        assert navigation[1] == {
            "Decisões": [{"0001 · Fontes": "decisoes/adr-0001-fontes.md"}]
        }
        assert (root / "decisoes" / "adr-0001-fontes.md").is_file()

    def test_wiki_links_become_links_between_site_pages(self, wiki, root):
        # When
        write_wiki(wiki, root, CATALOG)
        # Then
        rules = (root / "regras" / "arquitetura.md").read_text(encoding="utf-8")
        decision = (root / "decisoes" / "adr-0001-fontes.md").read_text(
            encoding="utf-8"
        )
        assert "[ADR](../decisoes/adr-0001-fontes.md)" in rules
        assert "[Novo componente](../regras/novo-componente.md)" in rules
        assert "[Arquitetura](../regras/arquitetura.md)" in decision
        assert "[regras](../regras/arquitetura.md#camadas)" in decision

    def test_external_links_and_anchors_stay(self, wiki, root):
        # When
        write_wiki(wiki, root, CATALOG)
        # Then
        page = (root / "regras" / "novo-componente.md").read_text(encoding="utf-8")
        assert page == "[guia](https://x.y/z) e [parte](#parte)"

    def test_a_link_to_a_page_outside_the_catalog_fails_with_its_name(self, wiki, root):
        # Given
        (wiki / "Arquitetura.md").write_text("[[Sumida]]", encoding="utf-8")
        # When / Then
        with pytest.raises(ValueError, match="Arquitetura.md links to 'Sumida'"):
            write_wiki(wiki, root, CATALOG)
