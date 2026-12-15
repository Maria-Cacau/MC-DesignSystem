# MC-DesignSystem

[![Version](https://img.shields.io/pypi/v/mc-designsystem?label=version&color=orange)](https://pypi.org/project/mc-designsystem/)
![Language](https://img.shields.io/badge/language-Python_3.13-blue?logo=python)
![Framework](https://img.shields.io/badge/framework-PyQt6-red)
[![License](https://img.shields.io/badge/license-CC--BY--NC--4.0-brightgreen)](https://github.com/Maria-Cacau/MC-DesignSystem/blob/main/LICENSE)

Design system of the Maria Cacau desktop app: PyQt6 components and tokens, published as the Python
package [`mc-designsystem`](https://pypi.org/project/mc-designsystem/).

**[Documentation site](https://maria-cacau.github.io/MC-DesignSystem/)** — every component with images, animations, when to use it and the code of
each variation, in Portuguese.

#### Index

- [Install](#install)
- [Quick usage](#quick-usage)
- [Components available](#components-available)
- [Colors](#colors)
- [Coming from 1.x](#coming-from-1x)
- [Development](#development)

## Install

```bash
pip install mc-designsystem
```

## Quick usage

```python
from PyQt6.QtWidgets import QApplication, QVBoxLayout, QWidget

from mc_designsystem.components import DSButton, DSStatusBar, DSTextInput
from mc_designsystem.tokens import DSStatusType, load_fonts

app = QApplication([])
load_fonts()  # once, after the QApplication: registers the icon font

name = DSTextInput(label="Cliente", placeholder="Nome completo")
save = DSButton("Salvar")
save.set_action(lambda: status.set_text(f"{name.text} salvo"))
status = DSStatusBar("Pronto", DSStatusType.SUCCESS, trailing="v2.0.0")

window = QWidget()
layout = QVBoxLayout(window)
for widget in (name, save, status):
    layout.addWidget(widget)
window.show()
app.exec()
```

## Components available

Components come from `mc_designsystem.components`; tokens (`DSStatusType`, `load_fonts`) come from `mc_designsystem.tokens`.

| Group | Components |
|---|---|
| Actions | `DSButton`, `DSSegmented`, `DSTabs` |
| Inputs | `DSTextInput`, `DSAreaInput`, `DSDateInput`, `DSSelectInput`, `DSCheckbox`, `DSInputGroup` |
| Feedback | `DSNotice`, `DSBadge`, `DSProgressBar`, `DSStatusBar`, `DSDialog`, `DSEmptyState` |
| Data | `DSTable`, `DSDetailList`, `DSStatCard`, `DSBarChart` |
| Navigation | `DSSidebar` |
| Structure | `DSContainer`, `DSSectionHeader`, `DSScrollArea`, `DSScrollBar`, `DSLabel` |
| Images | `DSImage`, `DSIconLabel`, `DSAvatar`, `DSAvatarProfile`, `DSCircle` |

Every component takes `identifier=`, which names it and its parts for automated tests.

Text uses two Windows system fonts, Segoe UI Variable and Cascadia Code; only the icon font is bundled, and `load_fonts()` registers it, so call it once after creating the `QApplication`.

## Colors

Components read their colors from a `DSPalette` — to change them, pass another palette instead of
styling the widget.

```python
from PyQt6.QtGui import QColor

from mc_designsystem.components import DSButton
from mc_designsystem.tokens import DSPalette

green = DSPalette(fill=QColor("#2F7D4F"), fill_hover=QColor("#256340"))
confirm = DSButton("Confirmar", palette=green)
```

## Coming from 1.x

**The whole API changed in 2.0.0**: there is no compatibility layer, so an app on 1.x keeps its
version pinned until its screens are migrated.

## Development

| Where | What it has |
|---|---|
| [`CONTRIBUTING.md`](https://github.com/Maria-Cacau/MC-DesignSystem/blob/main/CONTRIBUTING.md) | Branches, pull requests, tests, snapshots and release |
| [Documentation site](https://maria-cacau.github.io/MC-DesignSystem/) | Components, API, foundations, rules and decisions |
| [`Maria-Cacau-Actions`](https://github.com/Maria-Cacau/Maria-Cacau-Actions) | CI and release workflows |
