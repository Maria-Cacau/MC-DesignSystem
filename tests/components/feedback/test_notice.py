"""Scenarios of DSNotice (components/feedback/notice.py):

- Notice defaults
- Notice palette from status
- Notice palette from accent
- Notice status wins over accent
- Notice palette wins over accent and status
- Notice setters recompute palette
- Notice set text
- Notice set palette none returns to derived
- Notice status colors text with on tint
- Notice without image has no icon even with status
- Notice icon image becomes glyph text
- Notice pixmap image becomes pixmap
- Notice set image none removes icon
- Notice has no trailing by default
- Notice trailing is placed right of the text and centered
- Notice set trailing replaces and deletes the previous one
- Notice set trailing none removes
- Notice takes ownership of trailing
- Identifier names trailing slot
- Identifier names text and icon
- Icon added later is named
- Set identifier none clears the parts
- Icon removed later is no longer found
- Icon, trailing slot and links stay on the tint under an opaque ancestor
- Links wrap inside a narrow notice and use the font of the text
- Icon is left of the text
- Notice has no links by default and takes no room for them
- Links are kept in order, under the text; set links replaces them and keeps its own copy
- Empty links remove them
- Repeated keys raise on creation and on set links, which leaves the notice as it was
- Link text is shown literally, HTML characters included
- The list breaks between links, never inside a name (spaces and punctuation)
- Links follow the color of the variant, also after it changes
- Click and Tab plus Enter emit the key object of the chosen link
- Shift+Tab leaves the list backwards, and removing the links drops its focus
- Identifier names the links part
- Icon sits in the middle of the notice, or on the first line when asked, also with a taller
  trailing widget, after toggling, adding and removing the image
- Text and links stay together, centred, when the trailing widget is taller
- Notice keeps the height of its content next to a table
- Height is right immediately after set text and set links

Left out: pixel looks, which belong to the snapshots; `DSNoticeLink` alone is in
test_notice_link.py.
"""

from dataclasses import replace
from math import ceil

import pytest
from PyQt6.QtCore import QEvent, QPoint, QRect, Qt
from PyQt6.QtGui import QColor, QPixmap, QTextDocument
from PyQt6.QtWidgets import (
    QApplication,
    QLabel,
    QLineEdit,
    QPushButton,
    QTableWidget,
    QVBoxLayout,
    QWidget,
)

from mc_designsystem.components import DSButton, DSImage, DSNotice, DSNoticeLink
from mc_designsystem.components.buttons.types import DSButtonType
from mc_designsystem.components.images._image_label import DSImageLabel
from mc_designsystem.tokens import (
    TYPOGRAPHY,
    DSIcon,
    DSPalette,
    DSStatusType,
    qss_color,
)
from tests.mocks.signal_recorder import SignalRecorderMock
from tests.mocks.sized_widget import SizedWidgetStub
from tests.support.values import BLUE

DATE = DSNoticeLink("delivery_date", "Data de entrega")
PHONE = DSNoticeLink("phone", "Telefone")
LONG_TEXT = "O pedido tem campos obrigatórios em branco e não pode ser enviado. " * 3
WIDTH = 420


def _links_label(notice):
    return notice.findChild(QLabel, "n.links")


def _text_label(notice):
    return notice.findChild(QLabel, "n.text")


def _rect(notice, widget):
    return QRect(widget.mapTo(notice, QPoint(0, 0)), widget.size())


def _document(label, width=-1):
    document = QTextDocument()
    document.setDefaultFont(label.font())
    document.setHtml(label.text())
    document.setTextWidth(width)
    document.documentLayout().documentSize()
    return document


def _visible_text(text):
    return text.replace("\u2060", "").replace("\xa0", " ")


def _lines(label, width):
    document = _document(label, width)
    block = document.begin()
    layout = block.layout()
    lines = []
    for index in range(layout.lineCount()):
        line = layout.lineAt(index)
        start = line.textStart()
        lines.append(_visible_text(block.text()[start : start + line.textLength()]))
    return lines


def _link_colors(notice):
    document = _document(_links_label(notice))
    block = document.begin()
    fragments = block.begin()
    colors = set()
    while not fragments.atEnd():
        fragment = fragments.fragment()
        if fragment.charFormat().isAnchor():
            colors.add(fragment.charFormat().foreground().color().name())
        fragments += 1
    return colors


def _show(notice, width=WIDTH):
    notice.resize(width, notice.heightForWidth(width))
    notice.show()
    return notice


def _click_across(qtbot, label):
    for x in range(0, label.width(), 3):
        qtbot.mouseClick(
            label, Qt.MouseButton.LeftButton, pos=QPoint(x, label.height() // 2)
        )


@pytest.fixture
def small_text(monkeypatch):
    font = replace(TYPOGRAPHY.caption_medium, size_pt=6)
    monkeypatch.setattr(TYPOGRAPHY, "caption_medium", font)


@pytest.fixture
def make_notice(qtbot):
    def build(*args, **kwargs):
        notice = DSNotice(*args, **kwargs)
        qtbot.addWidget(notice)
        return notice

    return build


class TestNotice:
    def test_notice_defaults(self, make_notice):
        # When
        notice = make_notice("msg")
        # Then
        assert notice.text == "msg"
        assert notice.status is None
        assert notice.accent is None
        assert notice.palette == DSPalette()

    def test_notice_palette_from_status(self, make_notice):
        # When
        notice = make_notice("x", status=DSStatusType.ERROR)
        # Then
        assert notice.palette == DSStatusType.ERROR.palette

    def test_notice_palette_from_accent(self, make_notice):
        # When / Then
        assert make_notice("x", accent=BLUE).palette == DSPalette.from_accent(BLUE)

    def test_notice_status_wins_over_accent(self, make_notice):
        # When
        notice = make_notice("x", status=DSStatusType.ERROR, accent=BLUE)
        # Then
        assert notice.palette == DSStatusType.ERROR.palette

    def test_notice_palette_wins_over_accent_and_status(self, make_notice):
        # Given
        custom = DSPalette(fill=BLUE)
        # When
        notice = make_notice(
            "x", status=DSStatusType.ERROR, accent=BLUE, palette=custom
        )
        # Then
        assert notice.palette is custom

    def test_notice_setters_recompute_palette(self, make_notice):
        # Given
        notice = make_notice("x")
        # When
        notice.set_accent(BLUE)
        # Then
        assert notice.palette == DSPalette.from_accent(BLUE)
        # When
        notice.set_status(DSStatusType.WARNING)
        # Then
        assert notice.palette == DSStatusType.WARNING.palette
        # When
        notice.set_status(None)
        # Then
        assert notice.palette == DSPalette.from_accent(BLUE)
        # When
        notice.set_accent(None)
        # Then
        assert notice.palette == DSPalette()

    def test_notice_set_text(self, make_notice):
        # Given
        notice = make_notice("x")
        # When
        notice.set_text("y")
        # Then
        assert notice.text == "y"

    def test_notice_set_palette_none_returns_to_derived(self, make_notice):
        # Given
        notice = make_notice(
            "x", status=DSStatusType.INFO, palette=DSPalette(fill=BLUE)
        )
        # When
        notice.set_palette(None)
        # Then
        assert notice.palette == DSStatusType.INFO.palette

    def test_notice_status_colors_text_with_on_tint(self, make_notice):
        # When
        notice = make_notice("x", status=DSStatusType.ERROR)
        # Then
        assert qss_color(notice.palette.on_tint) in notice.styleSheet()
        assert qss_color(notice.palette.tint) in notice.styleSheet()

    def test_notice_without_image_has_no_icon_even_with_status(self, make_notice):
        # When / Then
        assert make_notice("x", status=DSStatusType.ERROR)._icon_label is None

    def test_notice_icon_image_becomes_glyph_text(self, make_notice):
        # When
        notice = make_notice("x", DSImage.from_icon(DSIcon.CHECK))
        # Then
        assert notice._icon_label.text() == DSIcon.CHECK.value
        assert notice.image.icon_glyph is DSIcon.CHECK

    def test_notice_pixmap_image_becomes_pixmap(self, make_notice, image):
        # When
        notice = make_notice("x", image)
        # Then
        assert notice._icon_label.text() == ""
        assert not notice._icon_label.pixmap().isNull()

    def test_notice_set_image_none_removes_icon(self, make_notice):
        # Given
        notice = make_notice("x", DSImage.from_icon(DSIcon.CHECK))
        # When
        notice.set_image(None)
        # Then
        assert notice._icon_label is None


class TestNoticeTrailing:
    def test_notice_has_no_trailing_by_default(self, make_notice):
        # When
        notice = make_notice("msg")
        # Then
        assert notice.trailing is None

    def test_notice_trailing_is_placed_right_of_the_text_and_centered(
        self, make_notice
    ):
        # Given
        button = QPushButton("Rename")
        notice = make_notice("msg", trailing=button)
        notice.resize(400, 80)
        notice.show()
        text = notice.findChildren(QLabel)[0]
        # Then
        assert notice.trailing is button
        assert (
            button.mapTo(notice, button.rect().topLeft()).x() >= text.geometry().right()
        )
        assert button.mapTo(notice, button.rect().center()).y() == pytest.approx(
            notice.height() / 2, abs=1
        )

    def test_notice_set_trailing_replaces_and_deletes_the_previous_one(
        self, make_notice, qtbot
    ):
        # Given
        first = QPushButton("A")
        second = QPushButton("B")
        notice = make_notice("msg", trailing=first)
        destroyed = []
        first.destroyed.connect(lambda: destroyed.append(True))
        # When
        notice.set_trailing(second)
        # Then
        assert notice.trailing is second
        assert first.parent() is None
        qtbot.waitUntil(lambda: bool(destroyed), timeout=1000)

    def test_notice_set_trailing_none_removes(self, make_notice):
        # Given
        notice = make_notice("msg", trailing=QPushButton("A"))
        # When
        notice.set_trailing(None)
        # Then
        assert notice.trailing is None
        assert notice.findChildren(QPushButton) == []

    def test_notice_takes_ownership_of_trailing(self, make_notice):
        # Given
        button = QPushButton("A")
        # When
        notice = make_notice("msg", trailing=button)
        # Then
        assert isinstance(button.parent(), QWidget)
        assert notice.isAncestorOf(button)


class TestNoticeIdentifier:
    def test_identifier_names_text_and_icon(self, add):
        # When
        notice = add(
            DSNotice("Saved", DSImage.from_icon(DSIcon.CHECK), identifier="saved")
        )
        # Then
        assert notice.objectName() == "saved"
        assert notice.findChild(QLabel, "saved.text").text() == "Saved"
        assert notice.findChild(DSImageLabel, "saved.icon") is not None

    def test_icon_added_later_is_named(self, add):
        # Given
        notice = add(DSNotice("Saved", identifier="saved"))
        # When
        notice.set_image(DSImage.from_icon(DSIcon.CHECK))
        # Then
        assert notice.findChild(DSImageLabel, "saved.icon") is not None

    def test_set_identifier_none_clears_the_parts(self, add):
        # Given
        notice = add(
            DSNotice("Saved", DSImage.from_icon(DSIcon.CHECK), identifier="saved")
        )
        # When
        notice.set_identifier(None)
        # Then
        assert notice.findChild(QLabel, "saved.text") is None
        assert notice.findChild(DSImageLabel, "saved.icon") is None

    def test_icon_removed_later_is_no_longer_found(self, add):
        # Given
        notice = add(
            DSNotice("Saved", DSImage.from_icon(DSIcon.CHECK), identifier="saved")
        )
        # When
        notice.set_image(None)
        # Then
        assert notice.findChild(DSImageLabel, "saved.icon") is None

    def test_identifier_names_trailing_slot(self, add):
        # Given
        button = QPushButton("Rename")
        # When
        notice = add(DSNotice("Saved", trailing=button, identifier="saved"))
        # Then
        slot = notice.findChild(QWidget, "saved.trailing")
        assert slot is not None
        assert slot.isAncestorOf(button)


class TestNoticeBackground:
    @staticmethod
    def _closest(color, options):
        return min(
            options,
            key=lambda name: sum(
                (a - b) ** 2
                for a, b in zip(
                    color.getRgb()[:3], options[name].getRgb()[:3], strict=True
                )
            ),
        )

    @pytest.mark.parametrize("status", [DSStatusType.WARNING, DSStatusType.ERROR])
    def test_icon_trailing_slot_and_links_stay_on_the_tint_under_an_opaque_ancestor(
        self, qtbot, status
    ):
        # Given
        host = QWidget()
        host.setStyleSheet("background: white")
        layout = QVBoxLayout(host)
        notice = DSNotice(
            "msg",
            image=DSImage.from_icon(DSIcon.WARNING),
            status=status,
            trailing=DSButton("Rename", DSButtonType.SECONDARY),
            links=[PHONE],
            identifier="n",
        )
        layout.addWidget(notice)
        qtbot.addWidget(host)
        host.setFixedWidth(500)
        host.show()
        image = notice.grab().toImage()
        icon = notice._icon_label.geometry()
        slot = notice._trailing_slot.geometry()
        links = _links_label(notice).geometry()
        options = {"tint": notice.palette.tint, "white": QColor("white")}
        # When
        behind_icon = image.pixelColor(icon.left(), icon.top())
        around_button = image.pixelColor(slot.left(), slot.top())
        behind_links = image.pixelColor(links.right(), links.top())
        # Then
        assert self._closest(behind_icon, options) == "tint"
        assert self._closest(around_button, options) == "tint"
        assert self._closest(behind_links, options) == "tint"


class TestNoticeLinks:
    def test_notice_has_no_links_by_default_and_takes_no_room_for_them(
        self, make_notice
    ):
        # When
        notice = _show(make_notice("msg", identifier="n"))
        # Then
        assert notice.links == ()
        assert not _links_label(notice).isVisibleTo(notice)

    def test_links_are_shown_in_order_under_the_text(self, make_notice):
        # When
        notice = _show(make_notice("msg", links=[PHONE, DATE], identifier="n"))
        # Then
        shown = _visible_text(_document(_links_label(notice)).toPlainText())
        assert notice.links == (PHONE, DATE)
        assert shown.split() == ["Telefone", "Data", "de", "entrega"]
        assert _links_label(notice).isVisibleTo(notice)
        assert (
            _rect(notice, _links_label(notice)).top()
            > _rect(notice, _text_label(notice)).bottom()
        )

    def test_links_wrap_inside_a_narrow_notice(self, make_notice):
        # Given
        names = ["Nome do cliente", "Telefone", "Data de entrega", "Forma de pagamento"]
        links = [DSNoticeLink(index, name) for index, name in enumerate(names)]
        # When
        notice = _show(make_notice("msg", links=links, identifier="n"), 300)
        # Then
        label = _links_label(notice)
        assert label.height() >= 2 * label.fontMetrics().height()
        assert _rect(notice, label).right() < 300

    def test_links_use_the_font_of_the_text(self, make_notice):
        # When
        notice = _show(make_notice("msg", links=[PHONE], identifier="n"))
        # Then
        assert _links_label(notice).font() == _text_label(notice).font()

    def test_set_links_replaces_them_and_keeps_its_own_copy(self, make_notice):
        # Given
        notice = make_notice("msg", links=[PHONE], identifier="n")
        links = [DATE]
        # When
        notice.set_links(links)
        links.append(PHONE)
        # Then
        assert notice.links == (DATE,)
        shown = _visible_text(_document(_links_label(notice)).toPlainText())
        assert shown == "Data de entrega"

    def test_empty_links_remove_them(self, make_notice):
        # Given
        plain_height = make_notice("msg").heightForWidth(WIDTH)
        notice = _show(make_notice("msg", links=[PHONE], identifier="n"))
        # When
        notice.set_links([])
        # Then
        assert notice.links == ()
        assert not _links_label(notice).isVisibleTo(notice)
        assert notice.heightForWidth(WIDTH) == plain_height

    def test_repeated_keys_raise_on_creation(self, make_notice):
        # When / Then
        with pytest.raises(ValueError):
            make_notice("msg", links=[PHONE, DSNoticeLink("phone", "Celular")])

    def test_repeated_keys_on_set_links_leave_the_notice_as_it_was(
        self, make_notice, qtbot
    ):
        # Given
        notice = _show(make_notice("msg", links=[PHONE], identifier="n"))
        clicked = SignalRecorderMock(notice.link_clicked)
        height = notice.heightForWidth(WIDTH)
        # When
        with pytest.raises(ValueError):
            notice.set_links([DATE, DSNoticeLink("delivery_date", "Prazo")])
        _click_across(qtbot, _links_label(notice))
        # Then
        assert notice.links == (PHONE,)
        shown = _visible_text(_document(_links_label(notice)).toPlainText())
        assert shown == "Telefone"
        assert notice.heightForWidth(WIDTH) == height
        assert set(clicked) == {"phone"}

    @pytest.mark.parametrize(
        "name",
        [
            "<b>Total</b>",
            "Pães & doces",
            "a &amp; b",
            'Caixa "grande" <12',
        ],
    )
    def test_link_text_is_shown_literally(self, make_notice, name):
        # When
        notice = make_notice("msg", links=[DSNoticeLink(1, name)], identifier="n")
        # Then
        shown = _document(_links_label(notice)).toPlainText()
        assert _visible_text(shown) == name

    @pytest.mark.parametrize(
        "names",
        [
            ["Data de entrega", "Nome do cliente", "Forma de pagamento"],
            ["CPF/CNPJ-do-titular", "E-mail-de-contato", "Valor(R$)total"],
            ["(Sinal) pago?!", "Rua,número.bairro", "50%+10%=60%"],
            ["Início—Fim—do—prazo", "Antes—depois—entrega", "Loja—fábrica—correio"],
        ],
    )
    def test_the_list_breaks_between_links_never_inside_a_name(
        self, make_notice, names
    ):
        # Given
        links = [DSNoticeLink(index, name) for index, name in enumerate(names)]
        notice = make_notice("msg", links=links, identifier="n")
        label = _links_label(notice)
        alone = [make_notice("msg", links=[link], identifier="n") for link in links]
        widest = max(_document(_links_label(one)).idealWidth() for one in alone)
        gap = label.fontMetrics().horizontalAdvance("\xa0" * 4)
        # When
        layouts = [
            _lines(label, width)
            for width in range(ceil(widest) + gap, 3 * ceil(widest), 3)
        ]
        # Then
        assert max(len(lines) for lines in layouts) == 3
        for lines in layouts:
            assert all(any(name in line for line in lines) for name in names)

    def test_links_of_a_neutral_notice_use_the_text_color(self, make_notice):
        # Given
        palette = DSPalette(text=QColor("#112233"), on_tint=QColor("#445566"))
        # When
        notice = make_notice("msg", links=[PHONE], palette=palette, identifier="n")
        # Then
        assert _link_colors(notice) == {"#112233"}

    @pytest.mark.parametrize(
        "variant", [{"status": DSStatusType.ERROR}, {"accent": BLUE}]
    )
    def test_links_of_a_tinted_notice_use_the_on_tint_color(self, make_notice, variant):
        # Given
        palette = DSPalette(text=QColor("#112233"), on_tint=QColor("#445566"))
        # When
        notice = make_notice(
            "msg", links=[PHONE], palette=palette, identifier="n", **variant
        )
        # Then
        assert _link_colors(notice) == {"#445566"}

    @pytest.mark.parametrize("status", [DSStatusType.ERROR, DSStatusType.WARNING])
    def test_links_follow_a_status_set_later(self, make_notice, status):
        # Given
        notice = make_notice("msg", links=[PHONE], identifier="n")
        # When
        notice.set_status(status)
        # Then
        assert _link_colors(notice) == {status.palette.on_tint.name()}

    def test_identifier_names_the_links_part(self, make_notice):
        # Given
        notice = make_notice("msg", links=[PHONE])
        # When
        notice.set_identifier("form")
        # Then
        assert "Telefone" in notice.findChild(QLabel, "form.links").text()

    def test_set_identifier_none_clears_the_links_part(self, make_notice):
        # Given
        notice = make_notice("msg", links=[PHONE], identifier="form")
        # When
        notice.set_identifier(None)
        # Then
        assert notice.findChild(QLabel, "form.links") is None


class TestNoticeLinkActivation:
    def test_click_emits_the_key_object_of_the_clicked_link(self, make_notice, qtbot):
        # Given
        first, second = ("field", 10), ("field", 20)
        links = [DSNoticeLink(first, "Telefone"), DSNoticeLink(second, "Endereço")]
        notice = _show(make_notice("msg", links=links, identifier="n"))
        clicked = SignalRecorderMock(notice.link_clicked)
        # When
        _click_across(qtbot, _links_label(notice))
        # Then
        keys = list(clicked)
        changes = [key for i, key in enumerate(keys) if i == 0 or key != keys[i - 1]]
        assert changes == [first, second]
        assert keys[0] is first
        assert keys[-1] is second

    def test_click_after_set_links_emits_the_new_key(self, make_notice, qtbot):
        # Given
        notice = _show(make_notice("msg", links=[PHONE], identifier="n"))
        notice.set_links([DATE])
        clicked = SignalRecorderMock(notice.link_clicked)
        # When
        _click_across(qtbot, _links_label(notice))
        # Then
        assert set(clicked) == {"delivery_date"}

    @pytest.mark.parametrize(
        ("tabs", "key"), [(2, "delivery_date"), (3, "phone"), (4, "total")]
    )
    def test_tab_reaches_each_link_and_enter_emits_its_key(self, qtbot, tabs, key):
        # Given
        host = QWidget()
        layout = QVBoxLayout(host)
        field = QLineEdit()
        notice = DSNotice("msg", links=[DATE, PHONE, DSNoticeLink("total", "Total")])
        layout.addWidget(field)
        layout.addWidget(notice)
        qtbot.addWidget(host)
        host.show()
        host.activateWindow()
        qtbot.waitUntil(host.isActiveWindow, timeout=1000)
        field.setFocus()
        clicked = SignalRecorderMock(notice.link_clicked)
        # When
        for _ in range(tabs):
            qtbot.keyClick(QApplication.focusWidget(), Qt.Key.Key_Tab)
        qtbot.keyClick(QApplication.focusWidget(), Qt.Key.Key_Return)
        # Then
        assert clicked == [key]

    @pytest.mark.parametrize("links", [[DATE], [DATE, PHONE]])
    def test_shift_tab_leaves_the_list_backwards(self, qtbot, links):
        # Given
        host = QWidget()
        layout = QVBoxLayout(host)
        before, after = QLineEdit(), QLineEdit()
        for widget in (before, DSNotice("msg", links=links), after):
            layout.addWidget(widget)
        qtbot.addWidget(host)
        host.show()
        host.activateWindow()
        qtbot.waitUntil(host.isActiveWindow, timeout=1000)
        after.setFocus()
        # When
        for _ in range(len(links) + 2):
            qtbot.keyClick(QApplication.focusWidget(), Qt.Key.Key_Backtab)
        # Then
        assert before.hasFocus()

    def test_removing_the_links_does_not_keep_focus_on_the_hidden_list(self, qtbot):
        # Given
        notice = DSNotice("msg", links=[DATE, PHONE], identifier="n")
        qtbot.addWidget(notice)
        notice.show()
        notice.activateWindow()
        qtbot.waitUntil(notice.isActiveWindow, timeout=1000)
        label = _links_label(notice)
        label.setFocus(Qt.FocusReason.TabFocusReason)
        assert label.hasFocus()
        # When
        notice.set_links([])
        # Then
        assert not label.hasFocus()


class TestNoticeIconAlignment:
    @staticmethod
    def _make(make_notice, text=LONG_TEXT, **kwargs):
        return make_notice(
            text, DSImage.from_icon(DSIcon.WARNING), identifier="n", **kwargs
        )

    @staticmethod
    def _icon_center(notice):
        icon = notice.findChild(DSImageLabel, "n.icon")
        return _rect(notice, icon).top() + icon.height() / 2

    @staticmethod
    def _first_line_center(notice):
        label = _text_label(notice)
        return _rect(notice, label).top() + label.fontMetrics().height() / 2

    @staticmethod
    def _ink_center(image, rect):
        rows = [
            y
            for y in range(rect.top(), rect.bottom() + 1)
            if any(
                image.pixelColor(x, y).lightness() < 128
                for x in range(rect.left(), rect.right() + 1)
            )
        ]
        band = [y for index, y in enumerate(rows) if y == rows[0] + index]
        return (band[0] + band[-1]) / 2

    def test_icon_is_left_of_the_text(self, make_notice):
        # When
        notice = _show(self._make(make_notice))
        # Then
        icon = notice.findChild(DSImageLabel, "n.icon")
        assert _rect(notice, icon).right() < _rect(notice, _text_label(notice)).left()

    def test_icon_sits_in_the_middle_of_the_notice_by_default(self, make_notice):
        # When
        notice = _show(self._make(make_notice))
        # Then
        assert notice.icon_on_first_line is False
        assert self._icon_center(notice) == pytest.approx(notice.height() / 2, abs=1)

    @pytest.mark.parametrize("text", ["Falta o telefone.", LONG_TEXT])
    @pytest.mark.parametrize("links", [(), (PHONE,)])
    def test_icon_follows_the_first_line(self, make_notice, text, links):
        # When
        notice = _show(
            self._make(make_notice, text, links=links, icon_on_first_line=True)
        )
        # Then
        assert notice.icon_on_first_line is True
        assert self._icon_center(notice) == pytest.approx(
            self._first_line_center(notice), abs=1
        )

    @pytest.mark.parametrize(
        ("text", "links"),
        [
            ("Falta o telefone.", ()),
            ("Falta o telefone.", (PHONE,)),
            (LONG_TEXT, ()),
            (LONG_TEXT, (PHONE,)),
        ],
        ids=["short", "short-links", "long", "long-links"],
    )
    def test_icon_follows_the_first_line_beside_a_taller_trailing(
        self, make_notice, text, links
    ):
        # Given
        notice = self._make(
            make_notice,
            text,
            links=links,
            trailing=SizedWidgetStub(40, 160),
            icon_on_first_line=True,
        )
        _show(notice)
        pixmap = QPixmap(notice.size())
        pixmap.fill(QColor("white"))
        notice.render(pixmap, flags=QWidget.RenderFlag.DrawChildren)
        image = pixmap.toImage()
        icon = notice.findChild(DSImageLabel, "n.icon")
        # When
        icon_center = self._ink_center(image, _rect(notice, icon))
        line_center = self._ink_center(image, _rect(notice, _text_label(notice)))
        # Then
        assert icon_center == pytest.approx(line_center, abs=3)

    @pytest.mark.parametrize("on_first_line", [False, True])
    @pytest.mark.parametrize("links", [(), (PHONE,)])
    def test_text_block_is_centered_beside_a_taller_trailing(
        self, make_notice, links, on_first_line
    ):
        # When
        notice = _show(
            self._make(
                make_notice,
                "Falta o telefone.",
                links=links,
                trailing=SizedWidgetStub(40, 160),
                icon_on_first_line=on_first_line,
            )
        )
        # Then
        top = _rect(notice, _text_label(notice)).top()
        last = _links_label(notice) if links else _text_label(notice)
        bottom = _rect(notice, last).bottom() + 1
        assert (top + bottom) / 2 == pytest.approx(notice.height() / 2, abs=1)

    def test_icon_taller_than_the_line_shares_its_center(self, make_notice, small_text):
        # When
        notice = _show(self._make(make_notice, "msg", icon_on_first_line=True))
        # Then
        icon = notice.findChild(DSImageLabel, "n.icon")
        assert icon.width() > _text_label(notice).fontMetrics().height()
        assert icon.height() >= icon.width()
        assert self._icon_center(notice) == pytest.approx(
            self._first_line_center(notice), abs=1
        )

    def test_set_icon_on_first_line_moves_the_icon_up(self, make_notice):
        # Given
        notice = _show(self._make(make_notice))
        # When
        notice.set_icon_on_first_line(True)
        # Then
        assert notice.icon_on_first_line is True
        assert self._icon_center(notice) == pytest.approx(
            self._first_line_center(notice), abs=1
        )

    def test_set_icon_on_first_line_false_returns_the_icon_to_the_middle(
        self, make_notice
    ):
        # Given
        notice = _show(self._make(make_notice, icon_on_first_line=True))
        # When
        notice.set_icon_on_first_line(False)
        notice.resize(WIDTH, notice.heightForWidth(WIDTH))
        # Then
        assert notice.icon_on_first_line is False
        assert self._icon_center(notice) == pytest.approx(notice.height() / 2, abs=1)

    def test_image_added_later_follows_the_first_line(self, make_notice):
        # Given
        notice = _show(
            make_notice(LONG_TEXT, identifier="n", icon_on_first_line=True), 440
        )
        # When
        notice.set_image(DSImage.from_icon(DSIcon.WARNING))
        QApplication.processEvents()
        # Then
        assert self._icon_center(notice) == pytest.approx(
            self._first_line_center(notice), abs=1
        )

    def test_removing_the_image_gives_back_the_room_of_the_first_line(
        self, make_notice, small_text
    ):
        # Given
        plain_height = make_notice("msg").heightForWidth(WIDTH)
        notice = self._make(make_notice, "msg", icon_on_first_line=True)
        # When
        notice.set_image(None)
        QApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
        # Then
        assert notice.heightForWidth(WIDTH) == plain_height

    def test_text_and_links_stay_together_beside_a_taller_trailing(self, make_notice):
        # When
        notice = _show(
            make_notice(
                "msg",
                links=[PHONE],
                trailing=SizedWidgetStub(40, 120),
                identifier="n",
            )
        )
        # Then
        text = _rect(notice, _text_label(notice))
        links = _rect(notice, _links_label(notice))
        label = _text_label(notice)
        assert label.height() == label.heightForWidth(label.width())
        assert links.top() - text.bottom() - 1 == 4


class TestNoticeHeight:
    @pytest.mark.parametrize(
        "options",
        [
            {},
            {"links": [PHONE]},
            {"links": [PHONE], "icon_on_first_line": True},
        ],
    )
    def test_notice_keeps_the_height_of_its_content_next_to_a_table(
        self, qtbot, options
    ):
        # Given
        host = QWidget()
        layout = QVBoxLayout(host)
        notice = DSNotice("msg", DSImage.from_icon(DSIcon.WARNING), **options)
        table = QTableWidget(20, 3)
        layout.addWidget(notice)
        layout.addWidget(table)
        qtbot.addWidget(host)
        host.resize(500, 700)
        # When
        host.show()
        # Then
        assert notice.height() == notice.sizeHint().height()
        assert table.height() > 500

    @pytest.mark.parametrize(
        ("before", "change", "after"),
        [
            (
                {"text": "msg"},
                lambda notice: notice.set_text(LONG_TEXT),
                {"text": LONG_TEXT},
            ),
            (
                {"text": LONG_TEXT},
                lambda notice: notice.set_text("msg"),
                {"text": "msg"},
            ),
            (
                {"text": "msg"},
                lambda notice: notice.set_links([PHONE]),
                {"text": "msg", "links": [PHONE]},
            ),
            (
                {"text": "msg", "links": [PHONE]},
                lambda notice: notice.set_links([]),
                {"text": "msg"},
            ),
        ],
        ids=["longer-text", "shorter-text", "links", "no-links"],
    )
    def test_height_is_right_immediately_after_a_change(
        self, qtbot, before, change, after
    ):
        # Given
        image = DSImage.from_icon(DSIcon.WARNING)
        reference = DSNotice(image=image, **after)
        notice = DSNotice(image=image, **before)
        # Fora de uma tela, o Qt pode dar ao aviso o QSS de um widget já destruído, sem a borda.
        host = QWidget()
        layout = QVBoxLayout(host)
        layout.addWidget(reference)
        layout.addWidget(notice)
        qtbot.addWidget(host)
        host.show()
        expected = reference.heightForWidth(WIDTH)
        previous = notice.heightForWidth(WIDTH)
        # When
        change(notice)
        # Then
        assert previous != expected
        assert notice.heightForWidth(WIDTH) == expected
