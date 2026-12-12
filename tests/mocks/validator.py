class ValidatorMock:
    """Form validator that records the values it receives and answers a fixed set of errors."""

    def __init__(self, errors=None):
        self.errors = errors or {}
        self.calls = []

    def __call__(self, values):
        self.calls.append(dict(values))
        return self.errors
