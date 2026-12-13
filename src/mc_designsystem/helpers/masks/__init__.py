"""Máscaras de entrada (CPF, CNPJ, CEP, telefone, moeda) e o handler que as aplica a um `QLineEdit`."""

from .handler import DSMaskHandler
from .maskable import DSMaskable
from .types import DSInputMask

__all__ = ["DSInputMask", "DSMaskHandler", "DSMaskable"]
