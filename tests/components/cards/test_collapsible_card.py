"""Cenários de DSCollapsibleCard (components/cards/collapsible_card.py):

- Padrões e valores do construtor, inclusive o `parent`
- Largura natural comporta o título, com e sem asterisco
- Soltar o mouse fora do cabeçalho não alterna
- Altura recolhida é a do cabeçalho mais a borda
- Título guardado como informado, exibido em maiúsculas, anunciado e medido pelo cabeçalho
- Título longo é cortado sem empurrar a largura mínima nem o asterisco para fora
- Clique em todo o cabeçalho, Espaço, Return e Enter alternam; outra tecla e o conteúdo não
- `expanded_changed` só quando o estado muda, por `set_expanded` e `toggle`
- Descrição acessível acompanha o estado
- Recolhido ou sem conteúdo ocupa só o cabeçalho; não estica na vertical
- Conteúdo que quebra linha aparece inteiro quando o card muda de largura
- Segurar Enter alterna uma vez só; a imagem é carregada uma vez só
- Conteúdo: mostrar, trocar, remover, repetir, trocar recolhido; o anterior é destruído
- Imagem: posição, cor própria, cor do título, pixmap, remoção e largura do cabeçalho
- Obrigatório: asterisco na cor de erro, cinza quando desabilitado, e largura
- Status na borda, volta à borda normal e convive com a troca de paleta
- Anel de foco só pelo teclado, preservado quando a janela devolve o foco
- Sem máscara de recorte
- Nome literal da parte do identificador

Fora: aparência (seta, tipografia, espaçamentos, sombra), coberta pelos snapshots; o contrato
geral de identificador, em tests/helpers/identifier.
"""

from dataclasses import replace

import pytest
from PyQt6.QtCore import QCoreApplication, QEvent, QPoint, Qt
from PyQt6.QtGui import QColor, QKeyEvent, QPixmap
from PyQt6.QtWidgets import (
    QAbstractButton,
    QApplication,
    QLabel,
    QLineEdit,
    QVBoxLayout,
    QWidget,
)

from mc_designsystem.components import DSCollapsibleCard, DSImage
from mc_designsystem.tokens import DSIcon, DSPalette, DSStatusType, qss_color
from tests.mocks.signal_recorder import SignalRecorderMock
from tests.mocks.sized_widget import SizedWidgetStub
from tests.support.pixels import ink_bounds
from tests.support.values import BLUE, RED

LONG_TITLE = "Dados completos do cliente e endereço de entrega do pedido"
FOCUS = Qt.FocusReason


def _flush_deletes() -> None:
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)


def _header(card: DSCollapsibleCard) -> QAbstractButton:
    card.set_identifier("card")
    return card.findChild(QAbstractButton, "card.header")


def _snapshot(card: DSCollapsibleCard, width: int = 300):
    header = _header(card)
    card.setFixedWidth(width)
    card.show()
    return header.grab().toImage()


def _is_red(color: QColor) -> bool:
    return color.red() - color.green() > 60 and color.red() - color.blue() > 60


def _is_blue(color: QColor) -> bool:
    return color.blue() - color.red() > 60


def _destroyed_flag(widget: QWidget) -> list[bool]:
    flag = []
    widget.destroyed.connect(lambda: flag.append(True))
    return flag


@pytest.fixture
def show(add, qtbot):
    hosts = []

    def build(card):
        host = add(QWidget())
        hosts.append(host)
        layout = QVBoxLayout(host)
        field = QLineEdit()
        layout.addWidget(field)
        layout.addWidget(card)
        host.resize(400, 500)
        host.show()
        host.activateWindow()
        qtbot.waitUntil(host.isActiveWindow)
        field.setFocus(FOCUS.OtherFocusReason)
        return field

    return build


class TestCollapsibleCardState:
    def test_defaults(self, add):
        # When
        card = add(DSCollapsibleCard("Cliente"))
        # Then
        assert card.title == "Cliente"
        assert card.expanded is True
        assert card.required is False
        assert card.status is None
        assert card.content is None
        assert card.image is None

    def test_constructor_values(self, add, image):
        # Given
        content = QWidget()
        # When
        card = add(
            DSCollapsibleCard(
                "Entrega",
                content,
                image,
                expanded=False,
                status=DSStatusType.WARNING,
                required=True,
            )
        )
        # Then
        assert card.title == "Entrega"
        assert card.content is content
        assert card.image is image
        assert card.expanded is False
        assert card.status is DSStatusType.WARNING
        assert card.required is True

    def test_parent_receives_the_card(self, add):
        # Given
        host = add(QWidget())
        # When
        card = DSCollapsibleCard("Cliente", parent=host)
        # Then
        assert card.parentWidget() is host

    def test_set_title_updates_the_title_and_the_accessible_name(self, add):
        # Given
        card = add(DSCollapsibleCard("Cliente"))
        header = _header(card)
        assert header.accessibleName() == "Cliente"
        # When
        card.set_title("Pagamento")
        # Then
        assert card.title == "Pagamento"
        assert header.accessibleName() == "Pagamento"

    @pytest.mark.parametrize(
        ("expanded", "before", "after"),
        [(True, "Expandido", "Recolhido"), (False, "Recolhido", "Expandido")],
    )
    def test_accessible_description_follows_the_state(
        self, add, expanded, before, after
    ):
        # Given
        card = add(DSCollapsibleCard("Cliente", expanded=expanded))
        header = _header(card)
        assert header.accessibleDescription() == before
        # When
        card.toggle()
        # Then
        assert header.accessibleDescription() == after

    @pytest.mark.parametrize("initial", [True, False])
    def test_setting_the_same_state_does_not_emit(self, add, initial):
        # Given
        card = add(DSCollapsibleCard("Cliente", expanded=initial))
        changes = SignalRecorderMock(card.expanded_changed)
        # When
        card.set_expanded(initial)
        # Then
        assert changes == []
        assert card.expanded is initial

    def test_each_change_by_code_emits_the_new_state(self, add):
        # Given
        card = add(DSCollapsibleCard("Cliente"))
        changes = SignalRecorderMock(card.expanded_changed)
        # When
        card.set_expanded(False)
        card.toggle()
        card.toggle()
        # Then
        assert changes == [False, True, False]
        assert card.expanded is False


class TestCollapsibleCardInteraction:
    @pytest.mark.parametrize("x", [2, 150, -3], ids=["left", "middle", "right"])
    def test_click_anywhere_on_the_header_toggles(self, add, show, qtbot, x):
        # Given
        card = add(DSCollapsibleCard("Cliente", QWidget()))
        show(card)
        header = _header(card)
        changes = SignalRecorderMock(card.expanded_changed)
        point = QPoint(x % header.width(), 20)
        # When
        qtbot.mouseClick(header, Qt.MouseButton.LeftButton, pos=point)
        qtbot.mouseClick(header, Qt.MouseButton.LeftButton, pos=point)
        # Then
        assert changes == [False, True]

    @pytest.mark.parametrize(
        "key",
        [Qt.Key.Key_Space, Qt.Key.Key_Return, Qt.Key.Key_Enter],
        ids=["space", "return", "enter"],
    )
    def test_key_toggles(self, add, show, qtbot, key):
        # Given
        card = add(DSCollapsibleCard("Cliente"))
        show(card)
        changes = SignalRecorderMock(card.expanded_changed)
        # When
        qtbot.keyClick(_header(card), key)
        # Then
        assert changes == [False]
        assert card.expanded is False

    @pytest.mark.parametrize("key", [Qt.Key.Key_Return, Qt.Key.Key_Enter])
    def test_holding_enter_toggles_once(self, add, show, key):
        # Given
        card = add(DSCollapsibleCard("Cliente"))
        show(card)
        changes = SignalRecorderMock(card.expanded_changed)
        header = _header(card)
        # When
        for repeated in (False, True, True):
            QApplication.sendEvent(
                header,
                QKeyEvent(
                    QEvent.Type.KeyPress,
                    key,
                    Qt.KeyboardModifier.NoModifier,
                    "",
                    repeated,
                ),
            )
        # Then
        assert changes == [False]

    def test_other_key_does_not_toggle(self, add, show, qtbot):
        # Given
        card = add(DSCollapsibleCard("Cliente"))
        show(card)
        # When
        qtbot.keyClick(_header(card), Qt.Key.Key_A)
        # Then
        assert card.expanded is True

    def test_click_on_the_content_does_not_toggle(self, add, show, qtbot):
        # Given
        content = SizedWidgetStub(200, 50)
        card = add(DSCollapsibleCard("Cliente", content))
        show(card)
        # When
        qtbot.mouseClick(content, Qt.MouseButton.LeftButton)
        # Then
        assert card.expanded is True

    def test_release_outside_the_header_does_not_toggle(self, add, show, qtbot):
        # Given
        card = add(DSCollapsibleCard("Cliente"))
        show(card)
        header = _header(card)
        changes = SignalRecorderMock(card.expanded_changed)
        # When
        qtbot.mousePress(header, Qt.MouseButton.LeftButton)
        qtbot.mouseRelease(header, Qt.MouseButton.LeftButton, pos=QPoint(10, 100))
        # Then
        assert changes == []
        assert card.expanded is True

    def test_tab_reaches_the_header(self, add, show, qtbot):
        # Given
        card = add(DSCollapsibleCard("Cliente"))
        field = show(card)
        header = _header(card)
        # When
        qtbot.keyClick(field, Qt.Key.Key_Tab)
        # Then
        assert header.hasFocus()


class TestCollapsibleCardContent:
    def test_expanded_card_shows_header_and_content(self, add, show):
        # Given
        content = SizedWidgetStub(200, 50)
        card = add(DSCollapsibleCard("Cliente", content))
        # When
        show(card)
        # Then
        assert content.isVisible()
        assert card.height() >= 40 + 50 + 24

    def test_collapsed_card_is_only_the_header(self, add, show):
        # Given
        content = SizedWidgetStub(200, 50)
        card = add(DSCollapsibleCard("Cliente", content))
        show(card)
        expanded_height = card.sizeHint().height()
        # When
        card.set_expanded(False)
        # Then
        assert not content.isVisibleTo(card)
        assert card.sizeHint().height() == expanded_height - 74

    def test_collapsed_height_is_the_header_plus_the_border(self, add, show):
        # Given
        card = add(DSCollapsibleCard("Cliente", QWidget(), expanded=False))
        # When
        show(card)
        # Then
        assert card.height() == 42

    def test_card_without_content_has_no_body_padding(self, add):
        # Given
        collapsed = add(DSCollapsibleCard("Cliente", QWidget(), expanded=False))
        # When
        empty = add(DSCollapsibleCard("Cliente"))
        # Then
        assert empty.sizeHint().height() == collapsed.sizeHint().height()

    def test_card_does_not_stretch_vertically(self, add, show):
        # Given
        card = add(DSCollapsibleCard("Cliente"))
        # When
        show(card)
        # Then
        assert card.height() == card.sizeHint().height()

    def test_wrapped_content_is_never_cut_when_the_width_changes(
        self, add, show, qtbot
    ):
        # Given
        content = QLabel("palavra " * 60)
        content.setWordWrap(True)
        card = add(DSCollapsibleCard("Cliente", content))
        show(card)
        heights = []
        for width in (400, 220, 400):
            # When
            card.window().resize(width, 900)
            # Then
            qtbot.waitUntil(lambda: card.height() == card.heightForWidth(card.width()))
            assert content.height() >= content.heightForWidth(content.width())
            heights.append(card.height())
        assert heights[1] > heights[0] == heights[2]

    def test_content_added_to_an_empty_card_is_shown(self, add, show, qtbot):
        # Given
        card = add(DSCollapsibleCard("Cliente"))
        show(card)
        content = SizedWidgetStub(200, 50)
        # When
        card.set_content(content)
        # Then
        assert card.content is content
        qtbot.waitUntil(content.isVisible)

    def test_replacing_destroys_the_previous_content(self, add, show, qtbot):
        # Given
        old = QWidget()
        destroyed = _destroyed_flag(old)
        card = add(DSCollapsibleCard("Cliente", old))
        show(card)
        new = SizedWidgetStub(200, 50)
        # When
        card.set_content(new)
        _flush_deletes()
        # Then
        assert card.content is new
        qtbot.waitUntil(new.isVisible)
        assert destroyed == [True]

    def test_removing_destroys_the_content_and_leaves_the_header(self, add, show):
        # Given
        content = SizedWidgetStub(200, 50)
        destroyed = _destroyed_flag(content)
        card = add(DSCollapsibleCard("Cliente", content))
        show(card)
        expanded_height = card.sizeHint().height()
        # When
        card.set_content(None)
        _flush_deletes()
        # Then
        assert card.content is None
        assert destroyed == [True]
        assert card.sizeHint().height() == expanded_height - 74

    def test_setting_the_same_content_keeps_it_alive(self, add):
        # Given
        content = QWidget()
        destroyed = _destroyed_flag(content)
        card = add(DSCollapsibleCard("Cliente", content))
        # When
        card.set_content(content)
        _flush_deletes()
        # Then
        assert card.content is content
        assert destroyed == []

    def test_content_replaced_while_collapsed_appears_on_expand(self, add, show, qtbot):
        # Given
        card = add(DSCollapsibleCard("Cliente", QWidget(), expanded=False))
        show(card)
        new = SizedWidgetStub(200, 50)
        # When
        card.set_content(new)
        # Then
        assert not new.isVisibleTo(card)
        # When
        card.set_expanded(True)
        # Then
        qtbot.waitUntil(new.isVisible)


class TestCollapsibleCardTitle:
    def test_title_is_drawn_in_uppercase(self, add):
        # Given
        lower = add(DSCollapsibleCard("cliente"))
        upper = add(DSCollapsibleCard("CLIENTE"))
        other = add(DSCollapsibleCard("entrega"))
        # When
        drawn = _snapshot(lower)
        # Then
        assert drawn == _snapshot(upper)
        assert drawn != _snapshot(other)

    def test_longer_title_widens_the_hint_but_not_the_minimum(self, add):
        # Given
        card = add(DSCollapsibleCard("Cliente"))
        hint = card.sizeHint().width()
        minimum = card.minimumSizeHint().width()
        # When
        card.set_title(LONG_TITLE)
        # Then
        assert card.sizeHint().width() > hint
        assert card.minimumSizeHint().width() == minimum

    @pytest.mark.parametrize("required", [False, True], ids=["plain", "required"])
    def test_natural_width_fits_the_title(self, add, required):
        # Given
        title = "dados do cliente"
        card = add(DSCollapsibleCard(title, required=required))
        wide = add(DSCollapsibleCard(title, required=required))
        # When
        natural = _snapshot(card, width=card.sizeHint().width())
        # Then
        assert natural.width() < 298
        assert natural == _snapshot(wide).copy(0, 0, natural.width(), 40)

    def test_long_title_is_cut_before_the_right_padding(self, add):
        # Given
        card = add(DSCollapsibleCard(LONG_TITLE))
        # When
        drawn = _snapshot(card, width=200)
        # Then
        end = drawn.width()
        background = drawn.pixelColor(end - 1, 0)
        assert all(
            drawn.pixelColor(x, y) == background
            for x in range(end - 18, end)
            for y in range(drawn.height())
        )

    def test_required_mark_survives_a_long_title(self, add):
        # Given
        card = add(DSCollapsibleCard(LONG_TITLE, required=True))
        # When
        drawn = _snapshot(card, width=200)
        # Then
        _, _, right, _ = ink_bounds(drawn, _is_red)
        assert right < drawn.width() - 18


class TestCollapsibleCardRequired:
    def test_mark_is_drawn_in_red_only_when_required(self, add):
        # Given
        card = add(DSCollapsibleCard("Cliente"))
        assert ink_bounds(_snapshot(card), _is_red) is None
        # When
        card.set_required(True)
        # Then
        assert card.required is True
        assert ink_bounds(_snapshot(card), _is_red) is not None
        # When
        card.set_required(False)
        # Then
        assert card.required is False
        assert ink_bounds(_snapshot(card), _is_red) is None

    def test_mark_is_not_red_when_disabled(self, add):
        # Given
        card = add(DSCollapsibleCard("Cliente", required=True))
        # When
        card.setEnabled(False)
        # Then
        assert ink_bounds(_snapshot(card), _is_red) is None

    def test_mark_takes_room_in_the_header(self, add):
        # Given
        card = add(DSCollapsibleCard("Cliente"))
        plain = card.sizeHint().width()
        # When
        card.set_required(True)
        # Then
        assert card.sizeHint().width() > plain
        # When
        card.set_required(False)
        # Then
        assert card.sizeHint().width() == plain


class TestCollapsibleCardImage:
    def test_pixmap_is_drawn_between_the_chevron_and_the_title(self, add, image):
        # Given
        card = add(DSCollapsibleCard("Cliente"))
        # When
        card.set_image(image)
        # Then
        assert card.image is image
        assert ink_bounds(_snapshot(card), _is_red) == (40, 12, 55, 27)

    def test_image_is_loaded_once_for_all_repaints(self, add):
        # Given
        loads = []

        def load():
            loads.append(True)
            pixmap = QPixmap(20, 20)
            pixmap.fill(QColor("red"))
            return pixmap

        card = add(DSCollapsibleCard("Cliente", image=DSImage(load)))
        # When
        for _ in range(3):
            _snapshot(card)
        # Then
        assert len(loads) == 1

    def test_removing_the_image_clears_it(self, add, image):
        # Given
        card = add(DSCollapsibleCard("Cliente", image=image))
        # When
        card.set_image(None)
        # Then
        assert card.image is None
        assert ink_bounds(_snapshot(card), _is_red) is None

    def test_image_takes_room_in_the_header(self, add, image):
        # Given
        card = add(DSCollapsibleCard("Cliente"))
        plain = card.minimumSizeHint().width()
        # When
        card.set_image(image)
        # Then
        assert card.minimumSizeHint().width() > plain
        # When
        card.set_image(None)
        # Then
        assert card.minimumSizeHint().width() == plain

    def test_icon_keeps_its_own_color(self, add):
        # Given
        icon = DSImage.from_icon(DSIcon.CHECK, color=RED)
        # When
        card = add(DSCollapsibleCard("Cliente", image=icon))
        # Then
        left, _, right, _ = ink_bounds(_snapshot(card), _is_red)
        assert left >= 40
        assert right <= 55

    def test_icon_without_color_follows_the_title_color(self, add):
        # Given
        palette = replace(DSPalette(), text_muted=BLUE)
        plain = add(DSCollapsibleCard("I", palette=palette))
        icon = DSImage.from_icon(DSIcon.CHECK)
        card = add(DSCollapsibleCard("I", image=icon, palette=palette))
        # When
        drawn = _snapshot(card).copy(40, 12, 16, 16)
        # Then
        assert ink_bounds(drawn, _is_blue) is not None
        assert drawn != _snapshot(plain).copy(40, 12, 16, 16)


class TestCollapsibleCardStyle:
    @pytest.mark.parametrize("status", list(DSStatusType), ids=lambda s: s.name)
    def test_status_colors_the_border(self, add, status):
        # Given
        card = add(DSCollapsibleCard("Cliente"))
        # When
        card.set_status(status)
        # Then
        assert card.status is status
        assert f"border: 1px solid {qss_color(status.color)}" in card.styleSheet()

    def test_status_in_the_constructor_colors_the_border(self, add):
        # When
        card = add(DSCollapsibleCard("Cliente", status=DSStatusType.ERROR))
        # Then
        expected = qss_color(DSStatusType.ERROR.color)
        assert f"border: 1px solid {expected}" in card.styleSheet()

    def test_clearing_the_status_restores_the_palette_border(self, add):
        # Given
        palette = replace(DSPalette(), border_subtle=BLUE)
        card = add(
            DSCollapsibleCard("Cliente", status=DSStatusType.ERROR, palette=palette)
        )
        # When
        card.set_status(None)
        # Then
        assert card.status is None
        assert f"border: 1px solid {qss_color(BLUE)}" in card.styleSheet()

    def test_new_palette_recolors_the_card_and_keeps_the_status(self, add):
        # Given
        card = add(DSCollapsibleCard("Cliente", status=DSStatusType.SUCCESS))
        # When
        card.set_palette(replace(DSPalette(), surface=BLUE, border_subtle=RED))
        # Then
        assert f"background-color: {qss_color(BLUE)}" in card.styleSheet()
        expected = qss_color(DSStatusType.SUCCESS.color)
        assert f"border: 1px solid {expected}" in card.styleSheet()

    def test_card_is_not_masked(self, add, show):
        # Given
        card = add(DSCollapsibleCard("Cliente"))
        # When
        show(card)
        card.resize(320, 120)
        # Then
        assert card.mask().isEmpty()


class TestCollapsibleCardFocusRing:
    @staticmethod
    def _ringed(header: QAbstractButton) -> bool:
        return header.grab().toImage().pixelColor(2, 20) == BLUE

    @pytest.fixture
    def header(self, add, show):
        palette = replace(DSPalette(), border_focus=BLUE)
        card = add(DSCollapsibleCard("Cliente", palette=palette))
        show(card)
        return _header(card)

    @pytest.mark.parametrize(
        ("reason", "ringed"),
        [
            (FOCUS.TabFocusReason, True),
            (FOCUS.BacktabFocusReason, True),
            (FOCUS.ShortcutFocusReason, True),
            (FOCUS.MouseFocusReason, False),
            (FOCUS.OtherFocusReason, False),
        ],
        ids=["tab", "backtab", "shortcut", "mouse", "other"],
    )
    def test_ring_depends_on_how_focus_arrived(self, header, reason, ringed):
        # When
        header.setFocus(reason)
        # Then
        assert header.hasFocus()
        assert self._ringed(header) is ringed

    def test_no_ring_without_focus(self, header):
        # Given
        header.setFocus(FOCUS.TabFocusReason)
        # When
        header.clearFocus()
        # Then
        assert not self._ringed(header)

    @pytest.mark.parametrize(
        "restored",
        [FOCUS.ActiveWindowFocusReason, FOCUS.PopupFocusReason],
        ids=["window", "popup"],
    )
    @pytest.mark.parametrize(
        ("first", "ringed"),
        [(FOCUS.TabFocusReason, True), (FOCUS.MouseFocusReason, False)],
        ids=["keyboard", "mouse"],
    )
    def test_restored_focus_keeps_the_previous_choice(
        self, header, first, ringed, restored
    ):
        # Given
        header.setFocus(first)
        header.clearFocus()
        # When
        header.setFocus(restored)
        # Then
        assert self._ringed(header) is ringed

    def test_mouse_press_removes_the_ring(self, header, qtbot):
        # Given
        header.setFocus(FOCUS.TabFocusReason)
        # When
        qtbot.mouseClick(header, Qt.MouseButton.LeftButton)
        # Then
        assert header.hasFocus()
        assert not self._ringed(header)

    def test_key_press_brings_the_ring_back(self, header, qtbot):
        # Given
        header.setFocus(FOCUS.MouseFocusReason)
        # When
        qtbot.keyClick(header, Qt.Key.Key_Space)
        # Then
        assert self._ringed(header)


class TestCollapsibleCardIdentifier:
    def test_header_part_is_named_after_the_identifier(self, add):
        # When
        card = add(DSCollapsibleCard("Cliente", identifier="client"))
        # Then
        assert card.objectName() == "client"
        assert card.findChild(QAbstractButton, "client.header") is not None
