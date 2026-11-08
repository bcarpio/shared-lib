"""String helpers exported by shared-lib (the PRODUCER repo)."""


def shout(text):
    """Return text uppercased with an exclamation mark."""
    return text.upper() + "!"


def whisper(text):
    """Return text lowercased in parentheses."""
    return "(" + text.lower() + ")"
