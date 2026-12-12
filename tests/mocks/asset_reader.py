from mc_designsystem._assets import read_asset


class ReadAssetSpy:
    """Wraps read_asset and records the path of every call."""

    def __init__(self):
        self.requested = []

    def __call__(self, path):
        self.requested.append(path)
        return read_asset(path)
