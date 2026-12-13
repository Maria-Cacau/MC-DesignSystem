"""Papel de estilo: propriedade dinâmica que os seletores QSS do design system usam no lugar do `objectName`."""

from enum import Enum

from PyQt6.QtWidgets import QWidget

_PROPERTY = "dsRole"


class DSStyleRole(Enum):
    """Papel de estilo de um widget interno, alvo dos seletores QSS do design system.

    O `objectName` é reservado ao identificador de teste; o estilo escolhe o widget pela propriedade
    `dsRole`, definida por `ds_set_style_role` e selecionada por `ds_style_selector`.
    """

    ICON_LABEL = "icon-label"
    INPUT_EDITOR = "input-editor"
    CONTAINER = "container"
    SECTION_HEADER = "section-header"
    SIDEBAR = "sidebar"
    SIDEBAR_DIVIDER = "sidebar-divider"
    NAV_ITEM_TEXT = "nav-item-text"
    DIALOG = "dialog"
    DIALOG_BAND = "dialog-band"
    NOTICE = "notice"
    NOTICE_TEXT = "notice-text"
    NOTICE_TRAILING = "notice-trailing"
    STATUS_BAR = "status-bar"
    STATUS_BAR_TEXT = "status-bar-text"
    STATUS_BAR_TRAILING = "status-bar-trailing"
    EMPTY_STATE_TITLE = "empty-state-title"
    EMPTY_STATE_MESSAGE = "empty-state-message"
    EMPTY_STATE_ACTIONS = "empty-state-actions"
    TABLE_VIEW = "table-view"
    TABLE_HEADER = "table-header"
    TABLE_HEADER_SLOT = "table-header-slot"
    TABLE_FOOTER_SLOT = "table-footer-slot"
    SCROLL_AREA = "scroll-area"
    SCROLL_CONTENT = "scroll-content"


def ds_set_style_role(widget: QWidget, role: DSStyleRole) -> None:
    """Marca o widget com o papel de estilo, para o QSS selecioná-lo sem depender do `objectName`."""
    widget.setProperty(_PROPERTY, role.value)


def ds_style_selector(role: DSStyleRole) -> str:
    """Seletor QSS dos widgets com o papel indicado."""
    return f'[{_PROPERTY}="{role.value}"]'
