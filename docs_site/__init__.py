"""Gerador do site de documentação: lê código, stories, imagens aprovadas e tokens."""

import os

# O mesmo tamanho de letra e de pixel das imagens aprovadas; vale antes de o Qt ser carregado.
os.environ.setdefault("QT_SCALE_FACTOR", "1")
os.environ.setdefault("QT_ENABLE_HIGHDPI_SCALING", "0")
os.environ.setdefault("QT_FONT_DPI", "96")
