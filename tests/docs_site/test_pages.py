"""Scenarios of the generated pages (docs_site/component_pages.py and foundation_pages.py):

- The catalog has every component with stories, once
- Every component gets its three tabs
- The usage tab shows each text and every approved image
- A component without images still gets its pages
- Every link and image of the pages exists
- Every token shows up in the foundations
- Every rule and decision is in the menu, by its title
- The decisions index lists every decision
- The whole site builds without warnings
"""

import dataclasses
import re

import pytest

import docs_site.__main__ as docs_site
from docs_site import component_pages
from docs_site.catalog import CATALOG
from docs_site.component_pages import COMPONENTS, slug, write_components
from docs_site.docstring import parse
from docs_site.foundation_pages import write_foundations
from mc_designsystem.tokens import COLORS, LAYOUT, DSIcon, DSPaletteRole
from tests.stories.registry import REGISTRY
from tests.support.snapshot import baseline_path

_LINK = re.compile(r"\]\(([^)#]+)\)")


@pytest.fixture(scope="module")
def site(tmp_path_factory, qapp):
    root = tmp_path_factory.mktemp("docs")
    write_components(root)
    write_foundations(root)
    return root


class TestCatalog:
    def test_the_catalog_has_every_component_with_stories_once(self):
        # Given
        names = [name for group in CATALOG.values() for name in group]
        # When / Then
        assert sorted(names) == sorted(COMPONENTS)


class TestComponentPages:
    def test_every_component_gets_its_three_tabs(self, site):
        # When / Then
        for component in COMPONENTS.values():
            folder = site / "componentes" / slug(component)
            for tab in ("index.md", "api.md", "acessibilidade.md"):
                assert (folder / tab).is_file(), f"{folder.name}/{tab}"

    def test_the_usage_tab_shows_each_text_and_every_approved_image(self, site):
        # Given
        for component in COMPONENTS.values():
            doc = parse(component.__doc__)
            # When
            page = (site / "componentes" / slug(component) / "index.md").read_text(
                encoding="utf-8"
            )
            # Then
            assert f"**Quando usar**\n\n{doc.use}" in page
            assert f"**Quando evitar**\n\n{doc.avoid}" in page
            gallery = page.partition("## Variações")[2]
            for story in REGISTRY:
                path = baseline_path(story.id)
                if story.component is component and path.exists():
                    assert f"/{path.name})" in gallery

    def test_a_component_without_images_still_gets_its_pages(
        self, tmp_path, monkeypatch
    ):
        # Given
        monkeypatch.setattr(component_pages, "baseline_path", tmp_path.joinpath)
        page = component_pages.ComponentPages(COMPONENTS["DSBadge"], "Badge", tmp_path)
        # When
        page.write()
        # Then
        assert "**[Badge]" in page.card()
        assert "DSBadge" in component_pages.without_images()

    def test_every_link_and_image_of_the_pages_exists(self, site):
        # When
        broken = [
            f"{page.relative_to(site)} -> {link}"
            for page in site.rglob("*.md")
            for link in _LINK.findall(page.read_text(encoding="utf-8"))
            if not link.startswith("http") and not (page.parent / link).exists()
        ]
        # Then
        assert broken == []


class TestFoundationPages:
    def test_every_token_shows_up_in_the_foundations(self, site):
        # Given
        text = "".join(
            page.read_text(encoding="utf-8")
            for page in (site / "fundamentos").glob("*.md")
        )
        names = [field.name for field in dataclasses.fields(COLORS)]
        names += [field.name for field in dataclasses.fields(LAYOUT)]
        names += [role.value for role in DSPaletteRole] + [icon.name for icon in DSIcon]
        # When / Then
        assert [name for name in names if f"<code>{name}</code>" not in text] == []


class TestWrittenPages:
    def test_every_rule_and_decision_is_in_the_menu_by_its_title(self):
        for folder in ("regras", "decisoes"):
            # Given
            files = {
                path.name for path in (docs_site._HERE / "pages" / folder).iterdir()
            }
            # When
            menu = docs_site._section(folder)
            # Then
            assert {next(iter(item.values())) for item in menu} == {
                f"{folder}/{name}" for name in files
            }
            assert all(next(iter(item)) for item in menu)

    def test_the_decisions_index_lists_every_decision(self):
        # Given
        folder = docs_site._HERE / "pages" / "decisoes"
        index = (folder / "index.md").read_text(encoding="utf-8")
        # When / Then
        for page in folder.glob("0*.md"):
            assert f"]({page.name})" in index


class TestBuild:
    def test_the_whole_site_builds_without_warnings(self):
        # Given
        pytest.importorskip("zensical")
        # When / Then
        assert docs_site.main() == 0
