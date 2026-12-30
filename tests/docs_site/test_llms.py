"""Scenarios of the text of the site (docs_site/llms.py and llms_preprocess.py):

- The description is the first sentence under the title, without its links
- An abbreviation does not end the description
- A component tab is described with its title
- A page with no paragraph under its title fails with its name
- Each tab of the menu is a section of llms.txt, with its pages in order
- The pages are adjusted before becoming text
- A whole site has nothing missing
- A page missing from a text file is reported
- A page without a pointer to its text, or with a wrong one, is reported
- Colors, icons, type styles and measures become lists with their values
- The component name is apart from the version
- The API and accessibility copies name their tab
- The labels of an API member stay in the text
- A missing text fails the build
"""

import pytest

import docs_site.__main__ as docs_site
from docs_site import llms, llms_preprocess

_URL = "https://site.test/"
_NAVIGATION = [{"Regras": [{"Testes": "regras/testes.md"}]}]
_COPY = "# Testes\n\nText.\n"
_DESCRIBEDBY = '<link rel="describedby" href="../../llms.txt">'
_ALTERNATE = '<link rel="alternate" type="text/markdown" href="./index.md">'
_LINE = (
    '<p class="mc-ai">Lendo com uma IA? <a href="./index.md">Página</a> · '
    '<a href="../../llms-full.txt">Todas</a></p>'
)
_PAGE = f"<html><head>{_DESCRIBEDBY}{_ALTERNATE}</head><h1>Testes</h1>{_LINE}</html>"


def _write(root, files):
    for path, text in files.items():
        file = root / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(text, encoding="utf-8")


def _broken(site, **changed):
    files = {
        "regras/testes/index.html": _PAGE,
        "regras/testes/index.md": _COPY,
        "llms.txt": f"- [Testes](<{_URL}regras/testes/index.md>)\n",
        "llms-full.txt": f"# Regras\n\n{_COPY}",
    }
    _write(site, files | changed)
    return llms.broken(_NAVIGATION, site, _URL)


class TestDescribe:
    def test_the_first_sentence_under_the_title_comes_without_links(self):
        # Given
        page = "# Cores\n\nCada [cor](x.md) tem um papel. Mais.\n\nOutro.\n"
        # When / Then
        assert llms.describe(page, "cores.md") == "Cada cor tem um papel."

    def test_an_abbreviation_does_not_end_the_description(self):
        # Given
        page = "# A\n\nHandlers (ex.: `loading`), e.g. um deles, ex. Outro. Fim.\n"
        # When
        found = llms.describe(page, "a.md")
        # Then
        assert found == "Handlers (ex.: `loading`), e.g. um deles, ex. Outro."

    def test_a_component_tab_is_described_with_its_title(self):
        # Given
        page = "---\ntitle: Botão · API\n---\n\n# Botão\n\nUm botão.\n"
        # When / Then
        assert llms.describe(page, "api.md") == "Botão · API: Um botão."

    @pytest.mark.parametrize("block", ["## Camadas", "- **Data:** hoje", "| A |", ""])
    def test_a_page_with_no_paragraph_under_its_title_fails(self, block):
        # When / Then
        with pytest.raises(ValueError, match=r"a\.md has no paragraph"):
            llms.describe(f"# A\n\n{block}\n", "a.md")


class TestPlugin:
    def test_each_tab_is_a_section_with_its_pages_in_order(self, tmp_path):
        # Given
        navigation = [
            {"Início": "index.md"},
            {"Componentes": [{"Ações": [{"Botão": ["b.md", {"API": "api.md"}]}]}]},
        ]
        _write(
            tmp_path,
            {path: f"# T\n\n{path}\n" for path in ("index.md", "b.md", "api.md")},
        )
        # When
        found = llms.plugin(navigation, tmp_path, _URL, "https://repo.test")
        # Then
        assert list(found["llmstxt"]["sections"].items()) == [
            ("Início", [{"index.md": "index.md"}]),
            ("Componentes", [{"b.md": "b.md"}, {"api.md": "api.md"}]),
        ]

    def test_the_pages_are_adjusted_before_becoming_text(self, tmp_path):
        # When
        found = llms.plugin([], tmp_path, _URL, "https://repo.test")
        # Then
        assert found["llmstxt"]["preprocess"] == llms_preprocess.__file__


class TestBroken:
    def test_a_whole_site_has_nothing_missing(self, tmp_path):
        # When / Then
        assert _broken(tmp_path) == []

    @pytest.mark.parametrize(
        ("file", "missing"),
        [
            ("regras/testes/index.md", ["Markdown copy", "text in llms-full.txt"]),
            ("llms.txt", ["entry in llms.txt"]),
            ("llms-full.txt", ["text in llms-full.txt"]),
        ],
    )
    def test_a_page_missing_from_a_text_file_is_reported(self, tmp_path, file, missing):
        # When
        found = _broken(tmp_path, **{file: "\n"})
        # Then
        assert found == [f"regras/testes.md: {what}" for what in missing]

    @pytest.mark.parametrize(
        ("old", "new", "what"),
        [
            (_LINE, "", "line under the title"),
            ('<a href="./index.md">', '<a href="../index.md">', "line under the title"),
            (_DESCRIBEDBY, "", "describedby link"),
            (_ALTERNATE, "", "alternate link"),
        ],
    )
    def test_a_wrong_pointer_to_the_text_is_reported(self, tmp_path, old, new, what):
        # Given
        page = {"regras/testes/index.html": _PAGE.replace(old, new)}
        # When / Then
        assert _broken(tmp_path, **page) == [f"regras/testes.md: {what}"]


class TestPreprocess:
    @pytest.mark.parametrize(
        ("board", "item"),
        [
            (
                '<div class="mc-sw">\n<div><i style="background:#fff"></i>'
                "<code>bg</code><span>#FFFFFF</span></div>\n</div>",
                "<code>bg</code>: #FFFFFF",
            ),
            (
                '<div class="mc-ic">\n<div><i>\ue000</i><code>SAVE</code></div>\n</div>',
                "<code>SAVE</code>",
            ),
            (
                '<div class="mc-ty">\n<div><p class="mono" style="x">ORD</p>'
                "<code>mono</code><span>12 pt · Bold</span></div>\n</div>",
                "<code>mono</code>: 12 pt · Bold · Cascadia Code",
            ),
            (
                '<div class="mc-sp">\n<div><code>space4</code>'
                '<i style="width:16px"></i><span>4 px</span></div>\n</div>',
                "<code>space4</code>: 4 px",
            ),
            (
                '<div class="mc-ra">\n<div><i style="border-radius:4px"></i>'
                "<code>radius4</code></div>\n</div>",
                "<code>radius4</code>",
            ),
        ],
    )
    def test_a_board_becomes_a_list_with_its_values(self, board, item):
        # When
        found = llms_preprocess.preprocess(board, "fundamentos/x/index.md")
        # Then
        assert found == f"<ul><li>{item}</li>\n</ul>"

    def test_the_labels_of_an_api_member_stay_in_the_text(self):
        # Given
        label = '<small class="doc doc-label"><code>{}</code></small>'
        labels = "\n".join(label.format(name) for name in ("property", "writable"))
        html = f'<h3>width_mode\n<span class="doc doc-labels">\n{labels}\n</span></h3>'
        # When
        found = llms_preprocess.preprocess(html, "componentes/button/index.md")
        # Then
        assert found == "<h3>width_mode\n (property, writable)</h3>"

    def test_the_component_name_is_apart_from_the_version(self):
        # Given
        html = "<code>DSButton</code><span>mc-designsystem 1.0.0</span>"
        # When
        found = llms_preprocess.preprocess(html, "componentes/button/index.md")
        # Then
        assert "</code> · <span>mc-designsystem" in found

    @pytest.mark.parametrize(
        ("output", "title"),
        [
            ("componentes/button/api/index.md", "Botão · API"),
            ("componentes/button/acessibilidade/index.md", "Botão · Acessibilidade"),
            ("componentes/button/index.md", "Botão"),
        ],
    )
    def test_a_tab_names_itself_in_its_title(self, output, title):
        # When
        found = llms_preprocess.preprocess("<h1>Botão</h1>", output)
        # Then
        assert found == f"<h1>{title}</h1>"


class TestMain:
    def test_a_missing_text_fails_the_build(self, tmp_path, monkeypatch, qapp):
        # Given
        (tmp_path / "_Sidebar.md").write_text("**Regras**\n- [[Testes]]\n")
        (tmp_path / "Testes.md").write_text("# Testes\n\nComo testar.\n")
        monkeypatch.setenv("DOCS_WIKI", str(tmp_path))
        monkeypatch.setattr(docs_site, "_BUILD", tmp_path / "build")
        monkeypatch.setattr(docs_site, "_build", lambda *_: 0)
        # When / Then
        with pytest.raises(SystemExit, match="Pages missing from the text"):
            docs_site.main()
