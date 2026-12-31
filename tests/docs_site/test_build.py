"""Scenarios of the site build (docs_site/__main__.py):

- A whole site has nothing unfinished
- An empty page, a page cut in the middle, a missing page and an empty image are unfinished
- A build with unfinished files runs again until it is whole
- A site that never gets whole fails the build
- An error of the generator fails right away
- Only a build made for one version asks for the version selector
- A missing font fails the build on Windows, where the approved images are made, and only there
"""

from types import SimpleNamespace

import pytest

import docs_site.__main__ as docs_site

_PAGE = "<html>text</html>\n"


@pytest.fixture
def folders(tmp_path):
    root, site = tmp_path / "docs", tmp_path / "site"
    for path in ("index.md", "componentes/index.md", "componentes/button/api.md"):
        source = root / path
        source.parent.mkdir(parents=True, exist_ok=True)
        source.write_text("text", encoding="utf-8")
    (root / "image.png").write_bytes(b"image")
    return root, site


def _write_site(site):
    for page in ("", "componentes", "componentes/button/api"):
        (site / page).mkdir(parents=True, exist_ok=True)
        (site / page / "index.html").write_text(_PAGE, encoding="utf-8")
    (site / "image.png").write_bytes(b"image")


@pytest.fixture
def builds(monkeypatch):
    """Runs the given functions, one per build, in place of the generator."""
    ran = []

    def use(*steps, code=0):
        def run(*_, **__):
            steps[min(len(ran), len(steps) - 1)]()
            ran.append(code)
            return SimpleNamespace(returncode=code)

        monkeypatch.setattr(docs_site.subprocess, "run", run)
        return ran

    return use


class TestVersion:
    @pytest.mark.parametrize(
        ("version", "expected"),
        [("2.2", {"version": {"provider": "mike"}}), (None, {})],
    )
    def test_only_a_versioned_build_has_the_selector(
        self, monkeypatch, tmp_path, version, expected
    ):
        # Given
        monkeypatch.setattr(docs_site, "_VERSION", version)
        # When
        config = docs_site._config([], tmp_path)
        # Then
        assert config["extra"] == expected


class TestUnfinished:
    def test_a_whole_site_has_nothing_unfinished(self, folders):
        # Given
        root, site = folders
        _write_site(site)
        # When / Then
        assert docs_site.unfinished(root, site) == []

    def test_empty_cut_and_missing_files_are_unfinished(self, folders):
        # Given
        root, site = folders
        _write_site(site)
        (site / "index.html").write_text("", encoding="utf-8")
        (site / "componentes/index.html").write_text("<html>te", encoding="utf-8")
        (site / "componentes/button/api/index.html").unlink()
        (site / "image.png").write_bytes(b"")
        # When / Then
        assert docs_site.unfinished(root, site) == [
            "componentes/button/api.md",
            "componentes/index.md",
            "image.png",
            "index.md",
        ]


class TestBuild:
    def test_a_build_with_unfinished_files_runs_again_until_whole(
        self, folders, builds, tmp_path
    ):
        # Given
        root, site = folders

        def empty_page():
            _write_site(site)
            (site / "index.html").write_text("", encoding="utf-8")

        ran = builds(empty_page, empty_page, lambda: _write_site(site))
        # When / Then
        assert docs_site._build(tmp_path / "mkdocs.yml", root, site) == 0
        assert len(ran) == 3

    def test_a_site_that_never_gets_whole_fails_the_build(
        self, folders, builds, tmp_path
    ):
        # Given
        root, site = folders
        ran = builds(lambda: None)
        # When / Then
        assert docs_site._build(tmp_path / "mkdocs.yml", root, site) == 1
        assert len(ran) == docs_site._ATTEMPTS

    def test_an_error_of_the_generator_fails_right_away(
        self, folders, builds, tmp_path
    ):
        # Given
        root, site = folders
        ran = builds(lambda: _write_site(site), code=2)
        # When / Then
        assert docs_site._build(tmp_path / "mkdocs.yml", root, site) == 2
        assert len(ran) == 1


class TestFonts:
    @pytest.mark.parametrize(
        ("platform", "found", "fails"),
        [("win32", False, True), ("win32", True, False), ("linux", False, False)],
    )
    def test_a_missing_font_fails_the_build_only_on_windows(
        self, monkeypatch, platform, found, fails
    ):
        # Given
        monkeypatch.setattr(docs_site.sys, "platform", platform)
        monkeypatch.setattr(docs_site, "font_report", lambda: (["families"], found))
        # When / Then
        if fails:
            with pytest.raises(SystemExit, match="Missing fonts"):
                docs_site._check_fonts()
        else:
            docs_site._check_fonts()
