"""Scenarios of the search rows of DSSelectInput (components/inputs/_internal/search.py):

TestSearchDelegateMatch:
- The matched excerpt is bold, in the original case of the name (lower, upper, accented letter),
  and the parts of the name do not overlap
- The name starts after the code
- Nothing is bold when browsing or when only the code matches

TestSearchDelegateTrailing:
- A trailing wider than half of the row is cut, and the name stays
- Trailing is drawn whole at the end of the row, after the name
- No trailing draws only the name
- Trailing and name colors follow whether the option is enabled
- A long name is cut before the trailing, bold excerpt included
- The ellipsis is drawn once and is never bold

TestSearchDelegateCTA:
- The label is drawn after the icon of the CTA, or alone without an image
- The icon keeps its own color, else the muted one
- A pixmap image is drawn at the icon size
- An image that does not load still draws the label
- A long label is cut inside the row, with and without icon
- A new CTA without image drops the previous one
- Each CTA draws its own image, and only the row that Enter triggers is highlighted

Each row is painted by the delegate of the open list on a 300 px wide row, so the content goes from
10 to 290. Left out, covered by no test since the open list has no snapshot: backgrounds, separators and
vertical positions inside the row.
"""

import itertools
from dataclasses import replace

import pytest
from PyQt6.QtCore import QEvent, QRect, Qt
from PyQt6.QtGui import QColor, QFont, QFontMetricsF, QImage, QKeyEvent
from PyQt6.QtWidgets import (
    QApplication,
    QLineEdit,
    QStyle,
    QStyleOptionViewItem,
)

from mc_designsystem.components import DSImage, DSOption, DSSelectCTA, DSSelectInput
from mc_designsystem.tokens import DSIcon
from tests.mocks import PainterSpy

LONG = "Tablete " + "muito recheado " * 8


def type_into(line, text):
    """One key press per character; `keyClicks` aborts the process on accented ones."""
    for character in text:
        event = QKeyEvent(
            QEvent.Type.KeyPress,
            Qt.Key.Key_unknown,
            Qt.KeyboardModifier.NoModifier,
            character,
        )
        QApplication.sendEvent(line, event)


@pytest.fixture
def make(add):
    built = []

    def build(options, typed="", action=None, image=None):
        select = add(DSSelectInput(options, "Produto"))
        built.append(select)
        select.set_palette(
            replace(
                select.palette,
                text=QColor("#111111"),
                text_muted=QColor("#222222"),
                text_subtle=QColor("#333333"),
            )
        )
        if action is not None:
            select.set_ctas([DSSelectCTA("add", action, image)])
        select.show()
        select.set_searchable(True)
        select.open_popup()
        type_into(select.findChild(QLineEdit), typed)
        return select

    yield build
    for select in built:
        select.popup_view().hide()


def paint(select, row=0):
    view = select.popup_view()
    index = view.model().index(row, 0)
    option = QStyleOptionViewItem()
    option.rect = QRect(0, 0, 300, 30)
    option.state = (
        QStyle.StateFlag.State_Enabled
        if index.flags() & Qt.ItemFlag.ItemIsEnabled
        else QStyle.StateFlag.State_None
    )
    canvas = QImage(300, 30, QImage.Format.Format_ARGB32_Premultiplied)
    painter = PainterSpy(canvas)
    try:
        view.itemDelegate().paint(painter, option, index)
    finally:
        painter.end()
    return painter


def bold(painter):
    return "".join(
        drawn.text
        for drawn in painter.texts
        if drawn.font.weight() == QFont.Weight.Bold
    )


def texts(painter):
    return [drawn.text for drawn in painter.texts if drawn.text]


def end_of(drawn):
    return drawn.rect.left() + QFontMetricsF(drawn.font).horizontalAdvance(drawn.text)


class TestSearchDelegateMatch:
    @pytest.mark.parametrize(
        ("name", "typed", "parts", "excerpt"),
        [
            ("Bombom trufado", "truf", ["Bombom ", "truf", "ado"], "truf"),
            ("Bombom trufado", "BOMBOM", ["Bombom", " trufado"], "Bombom"),
            ("Caixa Presente", "presente", ["Caixa ", "Presente"], "Presente"),
            ("SÃO PAULO", "são", ["SÃO", " PAULO"], "SÃO"),
            ("İİİ Bombom", "bombom", ["İİİ ", "Bombom"], "Bombom"),
            ("Kit (4) Bombom", "(4)", ["Kit ", "(4)", " Bombom"], "(4)"),
        ],
    )
    def test_matched_excerpt_is_bold(self, make, name, typed, parts, excerpt):
        # Given
        select = make([DSOption("a", name)], typed)
        # When
        painter = paint(select)
        # Then
        assert texts(painter) == parts
        assert bold(painter) == excerpt
        segments = [drawn for drawn in painter.texts if drawn.text]
        for previous, following in itertools.pairwise(segments):
            assert following.rect.left() >= end_of(previous) - 0.5

    def test_nothing_is_bold_when_browsing(self, make):
        # Given
        select = make([DSOption("a", "Bombom trufado")])
        # When
        painter = paint(select)
        # Then
        assert texts(painter) == ["Bombom trufado"]
        assert bold(painter) == ""

    def test_nothing_is_bold_when_only_the_code_matches(self, make):
        # Given
        select = make([DSOption("a", "Bombom trufado", code="BM01")], "bm01")
        # When
        painter = paint(select)
        # Then
        assert texts(painter) == ["BM01", "Bombom trufado"]
        assert bold(painter) == ""
        code, name = painter.texts
        assert name.rect.left() >= end_of(code)


class TestSearchDelegateTrailing:
    @pytest.mark.parametrize("trailing", ["R$ 1.250,00", "12 un."])
    def test_trailing_is_drawn_at_the_end_of_the_row(self, make, trailing):
        # Given
        select = make([DSOption("a", "Tablete", trailing=trailing)])
        # When
        painter = paint(select)
        # Then
        end, name = painter.texts
        assert (name.text, end.text) == ("Tablete", trailing)
        assert end.rect.right() == 290
        assert end.rect.width() == pytest.approx(
            QFontMetricsF(end.font).horizontalAdvance(trailing), abs=1
        )
        assert name.rect.right() <= end.rect.left() - 8

    def test_trailing_never_takes_more_than_half_of_the_row(self, make):
        # Given
        select = make([DSOption("a", "Tablete", trailing="R$ 12,50 " * 12)])
        # When
        painter = paint(select)
        # Then
        end, name = painter.texts
        assert end.text.endswith("…")
        assert end.rect.width() <= 140
        assert end.rect.right() == 290
        assert name.text == "Tablete"

    @pytest.mark.parametrize("trailing", [None, ""])
    def test_no_trailing_draws_only_the_name(self, make, trailing):
        # Given
        select = make([DSOption("a", "Tablete", trailing=trailing)])
        # When
        painter = paint(select)
        # Then
        assert [drawn.text for drawn in painter.texts] == ["Tablete"]

    @pytest.mark.parametrize(
        ("enabled", "name_color", "trailing_color"),
        [(True, "#111111", "#222222"), (False, "#333333", "#333333")],
    )
    def test_colors_follow_enabled(self, make, enabled, name_color, trailing_color):
        # Given
        select = make([DSOption("a", "Tablete", enabled, trailing="12 un.")])
        # When
        end, name = paint(select).texts
        # Then
        assert name.color.name() == name_color
        assert end.color.name() == trailing_color

    def test_long_name_is_cut_before_the_trailing(self, make):
        # Given
        select = make([DSOption("a", LONG, trailing="R$ 1.250,00")])
        # When
        end, name = paint(select).texts
        # Then
        assert name.text.endswith("…")
        assert LONG.startswith(name.text[:-1])
        assert end.text == "R$ 1.250,00"
        assert end_of(name) <= end.rect.left() - 8

    def test_bold_excerpt_of_a_long_name_still_ends_before_the_trailing(self, make):
        # Given
        select = make([DSOption("a", "W" * 80, trailing="12 un.")], "w" * 30)
        # When
        end, *segments = paint(select).texts
        # Then
        assert segments[-1].text.endswith("…")
        assert end_of(segments[-1]) <= end.rect.left() - 8 + 1

    @pytest.mark.parametrize(
        ("name", "typed"),
        [(LONG + "final", "final"), ("W" * 80, "w" * 60)],
        ids=["match-cut-away", "match-partly-cut"],
    )
    def test_cut_name_has_one_ellipsis_that_is_never_bold(self, make, name, typed):
        # Given
        select = make([DSOption("a", name, trailing="12 un.")], typed)
        # When
        painter = paint(select)
        # Then
        shown = "".join(drawn.text for drawn in painter.texts[1:])
        assert shown.count("…") == 1
        assert name.startswith(shown.replace("…", ""))
        assert "…" not in bold(painter)


class TestSearchDelegateCTA:
    @staticmethod
    def build(make, image=None, label=lambda text: f"Adicionar {text}"):
        return make([DSOption("a", "A")], "zzz", label, image)

    def test_label_is_drawn_alone_without_image(self, make):
        # Given
        select = self.build(make)
        # When
        painter = paint(select)
        # Then
        assert texts(painter) == ["Adicionar zzz"]
        assert painter.texts[0].rect.left() == 10
        assert painter.pixmaps == []

    @pytest.mark.parametrize("icon", [DSIcon.PLUS, DSIcon.SEARCH])
    def test_label_is_drawn_after_the_icon(self, make, icon):
        # Given
        select = self.build(make, DSImage.from_icon(icon))
        # When
        glyph, label = paint(select).texts
        # Then
        assert (glyph.text, label.text) == (icon.value, "Adicionar zzz")
        assert glyph.rect.left() == 10
        assert label.rect.left() == 33

    @pytest.mark.parametrize(
        ("color", "expected"),
        [(None, "#222222"), (QColor("#abcdef"), "#abcdef")],
    )
    def test_icon_color(self, make, color, expected):
        # Given
        select = self.build(make, DSImage.from_icon(DSIcon.PLUS, color=color))
        # When
        glyph = paint(select).texts[0]
        # Then
        assert glyph.color.name() == expected

    def test_pixmap_image_is_drawn_at_the_icon_size(self, make, image):
        # Given
        select = self.build(make, image)
        # When
        painter = paint(select)
        # Then
        [pixmap] = painter.pixmaps
        size = pixmap.deviceIndependentSize()
        assert (size.width(), size.height()) == (15, 15)
        assert pixmap.toImage().pixelColor(7, 7).name() == "#ff0000"
        assert texts(painter) == ["Adicionar zzz"]

    def test_image_that_does_not_load_still_draws_the_label(self, make):
        # Given
        select = self.build(make, DSImage.from_bytes(b"not an image"))
        # When
        painter = paint(select)
        # Then
        assert painter.pixmaps == []
        assert texts(painter) == ["Adicionar zzz"]

    @pytest.mark.parametrize("image", [None, DSImage.from_icon(DSIcon.PLUS)])
    def test_long_label_is_cut_inside_the_row(self, make, image):
        # Given
        select = self.build(make, image, label=lambda text: LONG)
        # When
        label = paint(select).texts[-1]
        # Then
        assert label.text.endswith("…")
        assert end_of(label) <= 290

    def test_new_cta_without_image_drops_the_previous_one(self, make):
        # Given
        select = self.build(make, DSImage.from_icon(DSIcon.PLUS))
        select.set_ctas([DSSelectCTA("add", lambda text: f"Criar {text}")])
        # When
        type_into(select.findChild(QLineEdit), "z")
        # Then
        assert texts(paint(select)) == ["Criar zzzz"]

    def test_each_cta_draws_its_own_image(self, make):
        # Given
        select = make([DSOption("a", "A")], "zzz")
        select.set_ctas(
            [
                DSSelectCTA("a", "Um", DSImage.from_icon(DSIcon.PLUS)),
                DSSelectCTA("b", "Dois"),
                DSSelectCTA("c", "Três", DSImage.from_icon(DSIcon.SEARCH)),
            ]
        )
        # When
        type_into(select.findChild(QLineEdit), "z")
        # Then
        assert [texts(paint(select, row)) for row in range(3)] == [
            [DSIcon.PLUS.value, "Um"],
            ["Dois"],
            [DSIcon.SEARCH.value, "Três"],
        ]

    def test_only_the_row_that_enter_triggers_is_highlighted(self, make):
        # Given
        select = make([DSOption("a", "A")], "zzz")
        select.set_ctas([DSSelectCTA("a", "Um"), DSSelectCTA("b", "Dois")])
        type_into(select.findChild(QLineEdit), "z")
        # Then
        assert [self.highlighted(select, row) for row in range(2)] == [True, False]
        # When
        view = select.popup_view()
        view.setCurrentIndex(view.model().index(1, 0))
        # Then
        assert not self.highlighted(select, 0)
        assert self.highlighted(select, 1)

    @staticmethod
    def highlighted(select, row):
        view = select.popup_view()
        option = QStyleOptionViewItem()
        option.rect = QRect(0, 0, 300, 30)
        option.state = QStyle.StateFlag.State_Enabled
        canvas = QImage(300, 30, QImage.Format.Format_ARGB32_Premultiplied)
        painter = PainterSpy(canvas)
        view.itemDelegate().paint(painter, option, view.model().index(row, 0))
        painter.end()
        return canvas.pixelColor(299, 5) == select.palette.surface_subtle
