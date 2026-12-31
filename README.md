# MC-DesignSystem

[![Version](https://img.shields.io/pypi/v/mc-designsystem?label=version&color=orange)](https://pypi.org/project/mc-designsystem/)
[![CI](https://img.shields.io/github/actions/workflow/status/Maria-Cacau/MC-DesignSystem/release.yml?branch=main&event=push&label=CI)](https://github.com/Maria-Cacau/MC-DesignSystem/actions/workflows/release.yml?query=branch%3Amain)
![Python](https://img.shields.io/badge/python-3.13+-blue?logo=python)
![PyQt6](https://img.shields.io/badge/PyQt6-41CD52?logo=qt&logoColor=white)
[![Documentation](https://img.shields.io/badge/GitHub_Pages-documentation-8250df?logo=githubpages&logoColor=white)](https://maria-cacau.github.io/MC-DesignSystem/)
[![License](https://img.shields.io/badge/license-CC%20BY--NC%204.0-brightgreen)](https://github.com/Maria-Cacau/MC-DesignSystem/blob/main/LICENSE)

Design system do app da Maria Cacau: componentes PyQt6 prontos, com as cores, as fontes e os ícones da marca.

<p align="center">
  <img width="48%" src="https://raw.githubusercontent.com/Maria-Cacau/MC-DesignSystem/main/tests/snapshots/ds_table/kinds-filled.png" alt="Tabela de pedidos fictícios, com o status de cada um"/>
  <img width="48%" src="https://raw.githubusercontent.com/Maria-Cacau/MC-DesignSystem/main/tests/snapshots/ds_dialog/formulario-default.png" alt="Diálogo com dois campos de texto e os botões Conectar e Cancelar"/>
</p>

<details>
<summary>Índice</summary>

- [Requisitos](#requisitos)
- [Instalar](#instalar)
- [Uso rápido](#uso-rápido)
- [Documentação](#documentação)

</details>

## Requisitos

| Ferramenta | Versão |
|---|---|
| Python | 3.13 ou mais novo |

## Instalar

```bash
pip install mc-designsystem
```

## Uso rápido

```python
from PyQt6.QtWidgets import QApplication, QVBoxLayout, QWidget

from mc_designsystem.components import DSButton, DSStatusBar, DSTextInput
from mc_designsystem.tokens import DSStatusType, load_fonts

app = QApplication([])
load_fonts()  # uma vez, depois da QApplication: registra a fonte de ícones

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

Os textos usam fontes do Windows (Segoe UI Variable e Cascadia Code). Em outro sistema, a aparência muda um pouco.

## Documentação

> [!IMPORTANT]
> A documentação completa do design system está no [site](https://maria-cacau.github.io/MC-DesignSystem/).

## Autor

<table>
    <tr>
        <td align="center">
            <a href="https://github.com/Gui25Reis">
                <img src="https://avatars1.githubusercontent.com/u/48360732" width="100px;" alt="Foto do Gui Reis no GitHub"/><br>
                <sub>
                    <b>Gui Reis</b>
                </sub>
            </a>
        </td>
    </tr>
</table>
