class CallbackRecorderMock(list):
    """Callable that records the argument it is called with, to stand in for a callback."""

    def __call__(self, value):
        self.append(value)
