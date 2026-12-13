"""Validadores de entrada numérica para `QLineEdit`."""

from enum import Enum

from PyQt6.QtCore import QObject, QRegularExpression
from PyQt6.QtGui import QRegularExpressionValidator


class DSInputValidator(Enum):
    """Validador por expressão regular para campos numéricos.

    `INTEGER` aceita só dígitos; `DECIMAL` aceita dígitos com até duas casas após a vírgula.
    """

    INTEGER = r"^\d*$"
    DECIMAL = r"^\d*(,\d{0,2})?$"

    @property
    def pattern(self) -> str:
        """Expressão regular do validador."""
        return self.value

    def create(self, parent: QObject | None = None) -> QRegularExpressionValidator:
        """Cria o `QRegularExpressionValidator` pronto para `QLineEdit.setValidator`."""
        return QRegularExpressionValidator(QRegularExpression(self.pattern), parent)
