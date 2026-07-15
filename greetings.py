def greet(name: str) -> str:
    """Return a friendly greeting for the given name."""
    if not name or not name.strip():
        raise ValueError("name must not be empty")
    return f"Hello, {name}!"
