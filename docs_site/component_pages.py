"""Páginas dos componentes: uso, API, acessibilidade e a visão geral."""

import shutil
from importlib.metadata import version
from pathlib import Path

from tests.stories.registry import MODULES, MOTION, REGISTRY
from tests.support.snapshot import baseline_path
from tests.support.story import (
    DSMotionStory,
    DSStory,
    DSStoryState,
    component_slug,
)

from . import api, example
from .catalog import CATALOG
from .docstring import ComponentDoc, parse
from .motion import record
from .story_code import story_code

COMPONENTS = {module.COMPONENT.__name__: module.COMPONENT for module in MODULES}
_STATES = {
    DSStoryState.DEFAULT: "Padrão",
    DSStoryState.HOVER: "Mouse em cima",
    DSStoryState.FOCUS: "Com foco",
    DSStoryState.PRESSED: "Pressionado",
    DSStoryState.DISABLED: "Desabilitado",
    DSStoryState.EMPTY: "Vazio",
    DSStoryState.FILLED: "Preenchido",
    DSStoryState.ERROR: "Erro",
    DSStoryState.SELECTED: "Selecionado",
    DSStoryState.LOADING: "Carregando",
}


def slug(component: type) -> str:
    """Nome do componente na URL: `DSTextInput` vira `text-input`."""
    return component_slug(component).removeprefix("ds_").replace("_", "-")


def _file(story: DSStory) -> str:
    """Nome da imagem da story no site: a aprovada, ou a gravação quando ela se mexe."""
    extension = "webp" if isinstance(story, DSMotionStory) else "png"
    return f"{story.variant}-{story.state.value}.{extension}"


class ComponentPages:
    """Escreve em `root` as páginas e as imagens de um componente."""

    def __init__(self, component: type, name: str, root: Path) -> None:
        self._component = component
        self._name = name
        self._root = root
        self._slug = slug(component)
        self._doc: ComponentDoc = parse(component.__doc__)
        moving = [story for story in MOTION if story.component is component]
        moving_ids = {story.id for story in moving}
        self._stories: list[DSStory] = [
            story
            for story in REGISTRY
            if story.component is component
            and story.id not in moving_ids
            and baseline_path(story.id).exists()
        ] + moving

    def write(self) -> None:
        """Copia as imagens e escreve as três abas."""
        images = self._root / "assets" / self._slug
        images.mkdir(parents=True, exist_ok=True)
        for story in self._stories:
            if isinstance(story, DSMotionStory):
                record(story, images / _file(story))
            else:
                shutil.copy(baseline_path(story.id), images)
        folder = self._root / "componentes" / self._slug
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "index.md").write_text(self._usage(), encoding="utf-8")
        (folder / "api.md").write_text(self._api(), encoding="utf-8")
        (folder / "acessibilidade.md").write_text(
            self._accessibility(), encoding="utf-8"
        )

    def card(self) -> str:
        """Miniatura do componente na visão geral."""
        link = f"{self._slug}/index.md"
        cover = self._cover()
        image = ""
        if cover:
            path = f"../assets/{self._slug}/{_file(cover)}"
            image = f"[![{self._name}]({path}){{ .mc-thumb }}]({link})"
        return (
            f"-   {image}\n\n"
            f"    **[{self._name}]({link})**\n\n    {self._doc.summary}\n"
        )

    def navigation(self) -> dict:
        """Entrada do menu: a aba de uso é a página, e as outras ficam dentro dela."""
        base = f"componentes/{self._slug}"
        return {
            self._name: [
                f"{base}/index.md",
                {"API": f"{base}/api.md"},
                {"Acessibilidade": f"{base}/acessibilidade.md"},
            ]
        }

    def _cover(self) -> DSStory | None:
        """Story que melhor mostra o componente: a primeira que não está vazia."""
        return next(
            (
                story
                for story in self._stories
                if story.state is not DSStoryState.EMPTY and story.variant != "empty"
            ),
            self._stories[0] if self._stories else None,
        )

    def _header(self, current: str) -> str:
        tabs = {
            "Uso": "index.md",
            "API": "api.md",
            "Acessibilidade": "acessibilidade.md",
        }
        links = " ".join(
            f"[{tab}]({page}){'{ .on }' if tab == current else ''}"
            for tab, page in tabs.items()
        )
        title = self._name if current == "Uso" else f"{self._name} · {current}"
        return (
            f"---\ntitle: {title}\n---\n\n# {self._name}\n\n{self._doc.summary}\n\n"
            f'<span class="mc-meta"><code>{self._component.__name__}</code>'
            f"<span>mc-designsystem {version('mc-designsystem').split('+')[0]}</span></span>\n\n"
            f'<div class="mc-tabs" markdown>\n{links}\n</div>\n\n'
        )

    def _usage(self) -> str:
        doc = self._doc
        cover = self._cover()
        lines = [
            self._header("Uso"),
            '<div class="mc-use" markdown>',
            f'<div class="do" markdown>\n\n**Quando usar**\n\n{doc.use}\n\n</div>',
            f'<div class="dont" markdown>\n\n**Quando evitar**\n\n{doc.avoid}\n\n</div>',
            "</div>\n",
            "## Como usar\n",
            self._hero(cover) if cover else "",
            f"```python\n{example.with_imports(doc.example, self._component.__name__)}\n```\n",
        ]
        if doc.discussion:
            lines += ["## Comportamento\n", f"{doc.discussion}\n"]
        lines.append("## Variações\n")
        for state, title in _STATES.items():
            stories = [story for story in self._stories if story.state is state]
            if stories:
                lines += [f"### {title}\n", '<div class="mc-gallery" markdown>\n']
                lines += [self._figure(story, title) for story in stories]
                lines.append("</div>\n")
        return "\n".join(lines)

    def _hero(self, story: DSStory) -> str:
        image = f"../../assets/{self._slug}/{_file(story)}"
        return f"![{self._name}]({image}){{ .mc-hero }}\n"

    def _figure(self, story: DSStory, state: str) -> str:
        image = f"../../assets/{self._slug}/{_file(story)}"
        variant = story.variant.replace("-", " ")
        return (
            f"<figure markdown>\n![{variant}, {state}]({image})\n"
            f"{self._caption(story, variant)}</figure>\n"
        )

    def _caption(self, story: DSStory, variant: str) -> str:
        """Nome da variação, que abre o código dela quando há."""
        code = story_code(story)
        if code is None:
            return f"<figcaption>{variant}</figcaption>\n"
        return (
            '\n<details class="mc-code" markdown>\n'
            f"<summary><span>{variant}</span> Código</summary>\n\n"
            f"```python\n{example.with_imports(code, self._component.__name__)}\n```\n\n"
            "</details>\n"
        )

    def _api(self) -> str:
        members = api.members(self._component)
        lines = [
            self._header("API"),
            "## Parâmetros\n",
            f"{api.parameters(self._component)}\n",
        ]
        if members.signals:
            lines += ["## Sinais\n", f"{api.signals(self._component)}\n"]
        for title, paths in (
            ("Métodos", members.methods),
            ("Propriedades", members.properties),
        ):
            if paths:
                lines.append(f"## {title}\n")
                lines += [f"::: {path}\n" for path in paths.values()]
        types = api.support_types(self._component)
        if types:
            lines.append("## Tipos de apoio\n")
            lines += [api.support_type(kind) for kind in types]
        return "\n".join(lines)

    def _accessibility(self) -> str:
        return (
            f"{self._header('Acessibilidade')}## O que considerar\n\n"
            f"{self._doc.accessibility}\n"
        )


def without_images() -> list[str]:
    """Componentes que ainda não têm nenhuma imagem aprovada."""
    with_image = {
        story.component.__name__
        for story in REGISTRY
        if baseline_path(story.id).exists()
    }
    return sorted(set(COMPONENTS) - with_image)


def write_components(root: Path) -> list:
    """Escreve todas as páginas de componente e devolve o menu delas."""
    overview = [
        "# Componentes\n",
        "Comece pelo grupo que descreve o que a tela precisa fazer.\n",
    ]
    navigation: list = [{"Visão geral": "componentes/index.md"}]
    for group, items in CATALOG.items():
        pages = [
            ComponentPages(COMPONENTS[key], name, root) for key, name in items.items()
        ]
        for page in pages:
            page.write()
        overview += [f"## {group}\n", '<div class="grid cards" markdown>\n']
        overview += [page.card() for page in pages]
        overview.append("</div>\n")
        navigation.append({group: [page.navigation() for page in pages]})
    (root / "componentes" / "index.md").write_text(
        "\n".join(overview), encoding="utf-8"
    )
    return navigation
