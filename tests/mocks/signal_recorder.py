class SignalRecorderMock(list):
    """List that collects the first argument of every emission of a signal."""

    def __init__(self, signal):
        super().__init__()
        signal.connect(self.append)
