"""Gera o site em `build/docs-site/site`: `python -m docs_site`."""

import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

from PyQt6.QtWidgets import QApplication

from tests.support.snapshot import font_report

from . import llms
from .component_pages import without_images, write_components
from .foundation_pages import write_foundations
from .wiki import clone, write_wiki

_HERE = Path(__file__).parent
_REPO = _HERE.parent
_BUILD = _REPO / "build" / "docs-site"
_QUICK_USAGE = "<!-- README: quick usage -->"
_LOCAL_WIKI = "DOCS_WIKI"
_ATTEMPTS = 4
# Numa publicação por versão, a CI diz o endereço da pasta da versão (`.../2.2/`) e o número dela.
_SITE_URL = os.environ.get(
    "SITE_URL", "https://maria-cacau.github.io/MC-DesignSystem/"
)
_VERSION = os.environ.get("SITE_VERSION")
_REPO_URL = "https://github.com/Maria-Cacau/MC-DesignSystem"


def _wiki() -> Path:
    """Pasta da wiki: a de `DOCS_WIKI`, para ver uma mudança antes de publicar, ou um clone."""
    local = os.environ.get(_LOCAL_WIKI)
    return Path(local) if local else clone(_BUILD / "wiki")


def _home() -> str:
    readme = (_REPO / "README.md").read_text(encoding="utf-8")
    example = re.search(r"```python\n(.*?)\n```", readme, re.DOTALL)[1]
    page = (_HERE / "pages" / "index.md").read_text(encoding="utf-8")
    return page.replace(_QUICK_USAGE, example)


def _config(navigation: list, root: Path) -> dict:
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
        "site_url": _SITE_URL,
        "repo_url": _REPO_URL,
        "theme": {
            "custom_dir": "theme",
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
        # O seletor lê o `versions.json` da pasta acima; sem publicação por versão ele não existe.
        "extra": {"version": {"provider": "mike"}} if _VERSION else {},
        "plugins": [
            "search",
            {"mkdocstrings": {"handlers": {"python": handler}}},
            llms.plugin(navigation, root, _SITE_URL, _REPO_URL),
        ],
        "markdown_extensions": [
            "attr_list",
            "md_in_html",
            "tables",
            "pymdownx.superfences",
            "pymdownx.highlight",
        ],
        "nav": navigation,
    }


def unfinished(root: Path, site: Path) -> list[str]:
    """Arquivos de `root` que o site não tem, ou tem pela metade."""
    missing = []
    for source in sorted(path for path in root.rglob("*") if path.is_file()):
        relative = source.relative_to(root)
        if source.suffix != ".md":
            built = site / relative
            is_whole = built.is_file() and built.stat().st_size > 0
        else:
            folder = (
                relative.parent if source.stem == "index" else relative.with_suffix("")
            )
            built = site / folder / "index.html"
            is_whole = built.is_file() and built.read_text(
                encoding="utf-8"
            ).rstrip().endswith("</html>")
        if not is_whole:
            missing.append(relative.as_posix())
    return missing


def _build(config: Path, root: Path, site: Path) -> int:
    """Roda o Zensical e confere o resultado: ele pode sair com sucesso deixando páginas vazias."""
    for _ in range(_ATTEMPTS):
        code = subprocess.run(
            [sys.executable, "-m", "zensical", "build", "-f", str(config), "--strict"],
            check=False,
        ).returncode
        if code:
            return code
        missing = unfinished(root, site)
        if not missing:
            return 0
        print(f"Unfinished files, building again: {', '.join(missing)}", flush=True)
    return 1


def _check_fonts() -> None:
    """Carrega as fontes; no Windows, onde as imagens aprovadas são feitas, todas precisam existir."""
    lines, found = font_report()
    print("\n".join(lines[1:]), flush=True)
    if sys.platform == "win32" and not found:
        sys.exit("Missing fonts: the text of the animations would not be drawn")


def main() -> int:
    """Escreve as páginas e monta o site; devolve o código de saída do Zensical."""
    if missing := without_images():
        sys.exit(f"Components without an approved image: {', '.join(missing)}")
    app = QApplication.instance() or QApplication(sys.argv)
    _check_fonts()
    shutil.rmtree(_BUILD, ignore_errors=True)
    root = _BUILD / "docs"
    (root / "assets").mkdir(parents=True)
    (root / "index.md").write_text(_home(), encoding="utf-8")
    shutil.copy(_HERE / "theme" / "mc.css", root / "assets")
    # Só o template: o que está na pasta do tema vai para o site.
    (_BUILD / "theme").mkdir()
    shutil.copy(_HERE / "theme" / "main.html", _BUILD / "theme")
    navigation = [
        {"Início": "index.md"},
        {"Fundamentos": write_foundations(root)},
        {"Componentes": write_components(root)},
        *write_wiki(_wiki(), root),
    ]
    app.processEvents()
    config = _BUILD / "mkdocs.yml"
    config.write_text(
        json.dumps(_config(navigation, root), ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    site = _BUILD / "site"
    if code := _build(config, root, site):
        return code
    if missing := llms.broken(navigation, site, _SITE_URL):
        sys.exit(f"Pages missing from the text of the site: {', '.join(missing)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
