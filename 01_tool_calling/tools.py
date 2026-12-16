
def calculate_average(numbers: list[float]) -> float:
    """Calculate the arithmetic mean of a list of numbers."""

    if not numbers:
        raise ValueError("The list cannot be empty.")

    return sum(numbers) / len(numbers)


def calculate_percentage_change(
    old_value: float,
    new_value: float
) -> float:
    """Calculate the percentage change between two values."""

    if old_value == 0:
        raise ValueError("The initial value cannot be zero.")

    return ((new_value - old_value) / old_value) * 100


def calculate_total(numbers: list[float]) -> float:
    """Calculate the sum of a list of numbers."""

    return sum(numbers)
