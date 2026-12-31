"""Sufixos das partes internas nomeadas a partir do identificador de um componente."""

from enum import Enum


class DSIdentifierPart(Enum):
    """Sufixo de uma parte interna de componente, concatenado ao identificador com `.`.

    Todo nome de parte do design system sai daqui: `customer.field`, `orders_nav.item.orders`,
    `status_tabs.option.pending`. Partes de coleção levam a chave do elemento depois do sufixo.
    """

    FIELD = "field"
    LABEL = "label"
    ERROR = "error"
    TEXT = "text"
    TITLE = "title"
    SUBTITLE = "subtitle"
    MESSAGE = "message"
    DETAIL = "detail"
    VALUE = "value"
    TRAILING = "trailing"
    ACCESSORY = "accessory"
    ICON = "icon"
    AVATAR = "avatar"
    ITEM = "item"
    OPTION = "option"
    ACTION = "action"
    ACTIONS = "actions"
    POPUP = "popup"
    WINDOW = "window"
    CALENDAR = "calendar"
    TABLE = "table"
    HEADER = "header"
    HEADER_ROW = "header_row"
    FOOTER_ROW = "footer_row"
    CUSTOM_HEADER = "custom_header"
    CUSTOM_FOOTER = "custom_footer"
    CELL = "cell"
    SCROLL = "scroll"
    LINKS = "links"
    ANIMATION = "animation"
