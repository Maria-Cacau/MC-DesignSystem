def is_running(widget) -> bool:
    return widget._animation.state().name == "Running"
