def validate_float(value, name: str) -> float:
    """
    Ensure that the provided value is a float.
    If possible, convert it to float. Otherwise raise an error.
    """

    try:
        return float(value)
    except (TypeError, ValueError):
        raise ValueError(f"{name} must be a float number. Received: {value}")