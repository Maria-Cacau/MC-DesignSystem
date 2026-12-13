"""Gera o site em `build/docs-site/site`: `python -m docs_site`."""

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

from PyQt6.QtWidgets import QApplication

from .component_pages import without_images, write_components
from .foundation_pages import write_foundations

_HERE = Path(__file__).parent
_REPO = _HERE.parent
_BUILD = _REPO / "build" / "docs-site"
_QUICK_USAGE = "<!-- README: quick usage -->"


def _write_pages(root: Path) -> None:
    """Copia as páginas escritas à mão; a inicial recebe o exemplo do README."""
    shutil.copytree(_HERE / "pages", root)
    (root / "index.md").write_text(_home(), encoding="utf-8")


def _section(folder: str) -> list[dict[str, str]]:
    """Menu de uma pasta de páginas escritas à mão, com o título de cada uma."""
    return [
        {_title(page): f"{folder}/{page.name}"}
        for page in sorted((_HERE / "pages" / folder).glob("*.md"), key=_order)
    ]


def _order(page: Path) -> tuple[bool, str]:
    return page.name != "index.md", page.name


def _title(page: Path) -> str:
    first = page.read_text(encoding="utf-8").partition("\n")[0]
    return first.removeprefix("# ")


def _home() -> str:
    readme = (_REPO / "README.md").read_text(encoding="utf-8")
    example = re.search(r"```python\n(.*?)\n```", readme, re.DOTALL)[1]
    page = (_HERE / "pages" / "index.md").read_text(encoding="utf-8")
    return page.replace(_QUICK_USAGE, example)


def _config(navigation: list) -> dict:
    python_options = {
        "docstring_style": "google",
        "show_root_heading": True,
        "show_root_full_path": False,
        "show_source": False,
        "separate_signature": True,
        "show_signature_annotations": True,
        "heading_level": 3,
    }
    handler = {"paths": [str(_REPO / "src")], "options": python_options}
    return {
        "site_name": "MC Design System",
        "site_description": "Componentes PyQt6 da Maria Cacau",
        "site_url": "https://maria-cacau.github.io/MC-DesignSystem/",
        "repo_url": "https://github.com/Maria-Cacau/MC-DesignSystem",
        "theme": {
            "language": "pt-BR",
            "font": False,
            "features": [
                "navigation.tabs",
                "navigation.sections",
                "navigation.indexes",
                "navigation.footer",
                "content.code.copy",
                "search.highlight",
                "toc.follow",
            ],
            "palette": {"scheme": "default", "primary": "custom", "accent": "custom"},
        },
        "extra_css": ["assets/mc.css"],
        "plugins": ["search", {"mkdocstrings": {"handlers": {"python": handler}}}],
        "markdown_extensions": [
            "attr_list",
            "md_in_html",
            "tables",
            "pymdownx.superfences",
            "pymdownx.highlight",
        ],
        "nav": navigation,
    }


def main() -> int:
    """Escreve as páginas e monta o site; devolve o código de saída do Zensical."""
    if missing := without_images():
        sys.exit(f"Components without an approved image: {', '.join(missing)}")
    app = QApplication.instance() or QApplication(sys.argv)
    shutil.rmtree(_BUILD, ignore_errors=True)
    root = _BUILD / "docs"
    _write_pages(root)
    (root / "assets").mkdir()
    shutil.copy(_HERE / "theme" / "mc.css", root / "assets")
    navigation = [
        {"Início": "index.md"},
        {"Fundamentos": write_foundations(root)},
        {"Componentes": write_components(root)},
        {"Regras": _section("regras")},
        {"Decisões": _section("decisoes")},
    ]
    app.processEvents()
    config = _BUILD / "mkdocs.yml"
    config.write_text(
        json.dumps(_config(navigation), ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return subprocess.run(
        [sys.executable, "-m", "zensical", "build", "-f", str(config), "--strict"],
        check=False,
    ).returncode


if __name__ == "__main__":
    sys.exit(main())
