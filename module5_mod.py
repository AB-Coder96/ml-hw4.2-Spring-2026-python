# module5_mod.py

class NumberStore:
    """Stores numbers and supports insertion + 1-based index search."""

    def __init__(self, capacity: int):
        if not isinstance(capacity, int) or capacity <= 0:
            raise ValueError("N must be a positive integer.")
        self._capacity = capacity
        self._data = []

    def insert(self, value: int) -> None:
        """Insert a number until reaching capacity."""
        if len(self._data) >= self._capacity:
            raise IndexError("Cannot insert more than N numbers.")
        self._data.append(value)

    def find_index_1based(self, target: int) -> int:
        """Return 1-based index of target if found, else -1."""
        for i, val in enumerate(self._data, start=1):
            if val == target:
                return i
        return -1
