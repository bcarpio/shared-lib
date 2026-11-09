"""Math helpers exported by shared-lib (the PRODUCER repo)."""


def add(a, b, carry=0, _verify_probe=None):
    """Return the sum of a and b (plus an optional carry)."""
    return a + b + carry


def multiply(a, b):
    """Return the product of a and b."""
    return a * b
