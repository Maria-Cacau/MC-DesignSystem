from tests.mocks.callback_recorder import CallbackRecorderMock


class SignalRecorderMock(CallbackRecorderMock):
    """CallbackRecorderMock already connected to a signal."""

    def __init__(self, signal):
        super().__init__()
        signal.connect(self)
