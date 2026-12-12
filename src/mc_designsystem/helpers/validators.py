from enum import Enum

from PyQt6.QtCore import QObject, QRegularExpression
from PyQt6.QtGui import QRegularExpressionValidator


class DSInputValidator(Enum):
    INTEGER = r"^\d*$"
    DECIMAL = r"^\d*(,\d{0,2})?$"

    @property
    def pattern(self) -> str:
        return self.value

    def create(self, parent: QObject | None = None) -> QRegularExpressionValidator:
        return QRegularExpressionValidator(QRegularExpression(self.pattern), parent)
