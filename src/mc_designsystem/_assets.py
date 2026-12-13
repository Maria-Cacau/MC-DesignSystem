"""Leitura dos arquivos empacotados em `assets/`."""

from importlib.resources import files


def read_asset(relative_path: str) -> bytes:
    """Read a file from the package's assets folder."""
    return (files("mc_designsystem") / "assets" / relative_path).read_bytes()
