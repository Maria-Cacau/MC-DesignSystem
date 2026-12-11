from importlib.resources import files


def asset(relative_path: str) -> str:
    """Resolve a path inside the package's assets folder to a filesystem path."""
    return str(files("mc_designsystem") / "assets" / relative_path)
