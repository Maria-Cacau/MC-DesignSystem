from enum import StrEnum


class DSImageAsset(StrEnum):
    """Arquivos em maria_cacau/assets/images, pelo caminho relativo à pasta assets."""

    BACKGROUND = "images/background.png"
    LOGO = "images/logo-icone.png"
    APP_ICON_WINDOWS = "images/logo-icone.ico"
    APP_ICON_MAC = "images/logo-icone.icns"
