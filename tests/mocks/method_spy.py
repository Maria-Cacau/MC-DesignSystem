class MethodSpy:
    """Replaces a bound method on an instance and counts the calls, still delegating."""

    def __init__(self, target, name):
        self.calls = []
        self._original = getattr(target, name)
        setattr(target, name, self)

    def __call__(self, *args, **kwargs):
        self.calls.append(1)
        return self._original(*args, **kwargs)
