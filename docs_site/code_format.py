"""Escreve uma chamada como código, quebrando em linhas quando não cabe na largura."""

from dataclasses import dataclass

_WIDTH = 76
_INDENT = "    "


@dataclass
class Call:
    """Chamada com argumentos posicionais (nome `None`) e nomeados."""

    function: str
    args: list[tuple[str | None, "Node"]]


@dataclass
class Sequence:
    """Lista de valores."""

    items: list["Node"]


type Node = str | Call | Sequence


def _parts(node: Call | Sequence) -> tuple[str, list[tuple[str, Node]], str]:
    if isinstance(node, Sequence):
        return "[", [("", item) for item in node.items], "]"
    args = [(f"{name}=" if name else "", value) for name, value in node.args]
    return f"{node.function}(", args, ")"


def _inline(node: Node) -> str:
    if isinstance(node, str):
        return node
    start, items, end = _parts(node)
    return start + ", ".join(prefix + _inline(item) for prefix, item in items) + end


def _render(node: Node, depth: int, used: int) -> str:
    """`node` em uma linha se couber depois de `used` colunas; senão, um item por linha."""
    line = _inline(node)
    if isinstance(node, str) or used + len(line) <= _WIDTH or not _parts(node)[1]:
        return line
    start, items, end = _parts(node)
    if len(items) == 1 and isinstance(items[0][1], Sequence):
        prefix, item = items[0]
        return start + prefix + _render(item, depth, used + len(start + prefix)) + end
    indent = _INDENT * (depth + 1)
    lines = [
        f"{indent}{prefix}{_render(item, depth + 1, len(indent) + len(prefix) + 1)},"
        for prefix, item in items
    ]
    return "\n".join([start, *lines, _INDENT * depth + end])


def statement(node: Node, prefix: str = "") -> str:
    """`node` como uma instrução, depois de `prefix` (a atribuição, quando houver)."""
    return prefix + _render(node, 0, len(prefix))
