"""Leitura da docstring de um componente nas partes que o site mostra."""

import inspect
import re
from dataclasses import dataclass, field

_SECTIONS = ("Quando usar", "Quando evitar", "Acessibilidade", "Args")
_EXAMPLE = re.compile(r"```python\n(.*?)```", re.DOTALL)
_ARGUMENT = re.compile(r"^(\w+): (.*(?:\n {4}.*)*)", re.MULTILINE)


@dataclass(frozen=True)
class ComponentDoc:
    """Docstring separada em resumo, discussão, exemplo, seções de uso e parâmetros."""

    summary: str
    discussion: str
    example: str
    use: str
    avoid: str
    accessibility: str
    arguments: dict[str, str] = field(default_factory=dict)


def parse(docstring: str) -> ComponentDoc:
    """Separa `docstring` em partes; a que não existe vem vazia."""
    text = inspect.cleandoc(docstring)
    example = _EXAMPLE.search(text)
    summary, *lines = _EXAMPLE.sub("", text).split("\n")
    parts: dict[str, list[str]] = {"": []}
    current = ""
    for line in lines:
        title = line.removesuffix(":")
        if line.endswith(":") and title in _SECTIONS:
            current = title
            parts[current] = []
            continue
        if current and line and not line.startswith(" "):
            current = ""
        parts[current].append(line)
    sections = {name: inspect.cleandoc("\n".join(body)) for name, body in parts.items()}
    return ComponentDoc(
        summary=summary,
        discussion=sections[""].strip(),
        example=example[1].rstrip() if example else "",
        use=sections.get("Quando usar", ""),
        avoid=sections.get("Quando evitar", ""),
        accessibility=sections.get("Acessibilidade", ""),
        arguments={
            name: " ".join(text.split())
            for name, text in _ARGUMENT.findall(sections.get("Args", ""))
        },
    )
