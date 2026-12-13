class FontDatabaseMock:
    """Stands in for QFontDatabase when registering an application font fails."""

    @staticmethod
    def addApplicationFontFromData(_data):
        return -1
