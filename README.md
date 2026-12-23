# MC-DesignSystem

[![Version](https://img.shields.io/pypi/v/mc-designsystem?label=version&color=orange)](https://pypi.org/project/mc-designsystem/)
![Python](https://img.shields.io/badge/python-3.13+-blue?logo=python)
![PyQt6](https://img.shields.io/badge/PyQt6-41CD52?logo=qt&logoColor=white)
[![License](https://img.shields.io/badge/license-CC%20BY--NC%204.0-brightgreen)](https://github.com/Maria-Cacau/MC-DesignSystem/blob/main/LICENSE)

Design system do app da Maria Cacau: componentes PyQt6 prontos, com as cores, as fontes e os ícones da marca.

<p align="center">
  <img width="48%" src="https://raw.githubusercontent.com/Maria-Cacau/MC-DesignSystem/main/tests/snapshots/ds_table/kinds-filled.png" alt="Tabela de pedidos fictícios, com o status de cada um"/>
  <img width="48%" src="https://raw.githubusercontent.com/Maria-Cacau/MC-DesignSystem/main/tests/snapshots/ds_dialog/formulario-default.png" alt="Diálogo com dois campos de texto e os botões Conectar e Cancelar"/>
</p>

<details>
<summary>Índice</summary>

- [Instalar](#instalar)
- [Uso rápido](#uso-rápido)
- [Componentes](#componentes)
- [Documentação](#documentação)

</details>

## Instalar

Precisa do Python 3.13 ou mais novo.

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

## Componentes

| Grupo | Componentes |
|---|---|
| [Ações](https://maria-cacau.github.io/MC-DesignSystem/componentes/#acoes) | `DSButton`, `DSSegmented`, `DSTabs` |
| [Entradas](https://maria-cacau.github.io/MC-DesignSystem/componentes/#entradas) | `DSTextInput`, `DSAreaInput`, `DSDateInput`, `DSSelectInput`, `DSCheckbox`, `DSInputGroup` |
| [Feedback](https://maria-cacau.github.io/MC-DesignSystem/componentes/#feedback) | `DSNotice`, `DSBadge`, `DSProgressBar`, `DSStatusBar`, `DSDialog`, `DSEmptyState` |
| [Dados](https://maria-cacau.github.io/MC-DesignSystem/componentes/#dados) | `DSTable`, `DSDetailList`, `DSStatCard` |
| [Gráficos](https://maria-cacau.github.io/MC-DesignSystem/componentes/#graficos) | `DSBarChart` |
| [Navegação](https://maria-cacau.github.io/MC-DesignSystem/componentes/#navegacao) | `DSSidebar` |
| [Estrutura](https://maria-cacau.github.io/MC-DesignSystem/componentes/#estrutura) | `DSContainer`, `DSSectionHeader`, `DSScrollArea`, `DSScrollBar`, `DSLabel` |
| [Imagens](https://maria-cacau.github.io/MC-DesignSystem/componentes/#imagens) | `DSImage`, `DSIconLabel`, `DSAvatar`, `DSAvatarProfile`, `DSCircle` |

## Documentação

- [Site](https://maria-cacau.github.io/MC-DesignSystem/): cada componente com imagens, código e quando usar
- [Cores](https://maria-cacau.github.io/MC-DesignSystem/fundamentos/cores/): como trocar a paleta de um componente
- [Wiki](https://github.com/Maria-Cacau/MC-DesignSystem/wiki): regras de código e decisões
- [Como contribuir](https://github.com/Maria-Cacau/MC-DesignSystem/blob/main/CONTRIBUTING.md): testes, snapshots e
  release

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
