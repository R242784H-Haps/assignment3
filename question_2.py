"""
Define a Python function calculate_average that accepts a variable number of
arguments (using *args) and returns the average of those numbers. Include
appropriate documentation for the function using a docstring.
"""


def calculate_average(*args):
    """
    Calculate the average of a variable number of numeric arguments.

    Parameters
    ----------
    *args : float or int
        A variable number of numeric values to be averaged.

    Returns
    -------
    float
        The average of the provided numbers.

    Raises
    ------
    ValueError
        If no arguments are provided.
    """
    if not args:
        raise ValueError("At least one number must be provided to calculate the average.")

    return sum(args) / len(args)


# Example usage
print(calculate_average(10, 20, 30))  # Output: 20.0
