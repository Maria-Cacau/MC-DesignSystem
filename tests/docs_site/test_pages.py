"""Scenarios of the generated pages (docs_site/component_pages.py and foundation_pages.py):

- The catalog has every component with stories, once
- Every component gets its three tabs
- The usage tab shows each text and every approved image, or its recording
- Each variation opens its code, except the ones that come from the mouse
- A component without images still gets its pages
- Every link and image of the pages exists
- Every token shows up in the foundations
- The whole site builds without warnings, with its text files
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
from tests.stories.registry import MOTION, REGISTRY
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

    def test_the_usage_tab_shows_each_text_and_every_approved_image_or_its_recording(
        self, site
    ):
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
            moving = {story.id for story in MOTION}
            for story in (*REGISTRY, *MOTION):
                path = baseline_path(story.id)
                is_moving = story.id in moving
                if story.component is component and (is_moving or path.exists()):
                    extension = ".webp" if is_moving else ".png"
                    assert f"/{path.with_suffix(extension).name})" in gallery

    def test_each_variation_opens_its_code_except_the_ones_from_the_mouse(self, site):
        # When
        page = (site / "componentes" / "button" / "index.md").read_text(
            encoding="utf-8"
        )
        figures = {
            re.search(r"/([\w-]+)\.(?:png|webp)", figure)[1]: figure
            for figure in page.split("<figure markdown>")[1:]
        }
        # Then
        assert (
            "from mc_designsystem.components import DSButton, DSButtonType\n\n"
            'button = DSButton("Salvar pedido", DSButtonType.SECONDARY)\n```'
        ) in figures["secondary-default"]
        assert "Código" not in figures["secondary-hover"]
        assert "<figcaption>secondary</figcaption>" in figures["secondary-hover"]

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


class TestBuild:
    def test_the_whole_site_builds_without_warnings(self, tmp_path, monkeypatch):
        # Given
        pytest.importorskip("zensical")
        (tmp_path / "_Sidebar.md").write_text("**Regras**\n- [[Testes]]\n")
        (tmp_path / "Testes.md").write_text("# Testes\n\nComo testar.\n")
        monkeypatch.setenv("DOCS_WIKI", str(tmp_path))
        # When / Then
        assert docs_site.main() == 0
        site = docs_site._BUILD / "site"
        assert "Como testar." in (site / "llms-full.txt").read_text(encoding="utf-8")
        colors = (site / "fundamentos/cores/index.md").read_text(encoding="utf-8")
        assert "- `bg_canvas`: " in colors
