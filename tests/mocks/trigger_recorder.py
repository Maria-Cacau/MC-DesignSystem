class TriggerRecorderMock:
    """Action trigger that records the dialogs it receives and answers a fixed result."""

    def __init__(self, result=True, on_call=None):
        self.result = result
        self.on_call = on_call
        self.calls = []

    def __call__(self, dialog):
        self.calls.append(dialog)
        if self.on_call is not None:
            self.on_call(dialog)
        return self.result
