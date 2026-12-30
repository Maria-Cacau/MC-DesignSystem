"""Images of the snapshot stories, loaded from the test fixtures (never from the package)."""

from pathlib import Path

from mc_designsystem.components import DSAnimation, DSImage

_FIXTURES = Path(__file__).resolve().parent / "fixtures"


def logo_image() -> DSImage:
    """The Maria Cacau logo, stand-in for a photo."""
    return DSImage.from_file(str(_FIXTURES / "logo-icone.png"))


def loading_animation() -> DSAnimation:
    """A generic spinner: 8 dots lighting up in turn, 100 ms each."""
    return DSAnimation.from_file(str(_FIXTURES / "loading.gif"))
