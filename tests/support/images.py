"""Images of the snapshot stories, loaded from the test fixtures (never from the package)."""

from io import BytesIO
from pathlib import Path

from PIL import Image

from mc_designsystem.components import DSAnimation, DSImage

_FIXTURES = Path(__file__).resolve().parent / "fixtures"


def logo_image() -> DSImage:
    """The Maria Cacau logo, stand-in for a photo."""
    return DSImage.from_file(str(_FIXTURES / "logo-icone.png"))


def loading_animation() -> DSAnimation:
    """A generic spinner: 8 dots lighting up in turn, 100 ms each."""
    return DSAnimation.from_file(str(_FIXTURES / "loading.gif"))


def animated_bytes(
    colors: list[str],
    size: tuple[int, int] = (40, 20),
    *,
    file_format: str = "GIF",
    duration_ms: int = 20,
    loop: int | None = 0,
) -> bytes:
    """One solid frame per color; `loop=0` repeats forever, `loop=None` plays once."""
    frames = [Image.new("RGB", size, color) for color in colors]
    options = {} if loop is None else {"loop": loop}
    buffer = BytesIO()
    frames[0].save(
        buffer,
        file_format,
        save_all=len(frames) > 1,
        append_images=frames[1:],
        duration=duration_ms,
        **options,
    )
    return buffer.getvalue()
