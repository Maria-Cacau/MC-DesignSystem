"""Exemplo de código pronto para copiar, com os imports que ele usa."""

import ast

from PyQt6 import QtCore, QtGui, QtWidgets

from mc_designsystem import components, tokens

_MODULES = {
    "PyQt6.QtCore": QtCore,
    "PyQt6.QtGui": QtGui,
    "PyQt6.QtWidgets": QtWidgets,
    "mc_designsystem.components": components,
    "mc_designsystem.tokens": tokens,
}


def with_imports(example: str, component: str | None = None) -> str:
    """`example` com os imports do Qt e do pacote no topo; `component`, quando dado, entra sempre."""
    names = [
        node for node in ast.walk(ast.parse(example)) if isinstance(node, ast.Name)
    ]
    assigned = {node.id for node in names if isinstance(node.ctx, ast.Store)}
    pending = {node.id for node in names} - assigned | (
        {component} if component else set()
    )
    lines = ["import datetime\n"] if "datetime" in pending else []
    for path, module in _MODULES.items():
        found = sorted(name for name in pending if hasattr(module, name))
        pending -= set(found)
        if found:
            lines.append(f"from {path} import {', '.join(found)}")
    return "\n".join([*lines, "", example])
