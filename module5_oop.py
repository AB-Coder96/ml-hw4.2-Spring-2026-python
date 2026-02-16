# module5_oop.py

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


def _read_int(prompt: str) -> int:
    """Read an integer from input with a prompt."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter an integer.")


def main() -> None:
    n = _read_int("Enter N (positive integer): ")
    while n <= 0:
        print("N must be a positive integer.")
        n = _read_int("Enter N (positive integer): ")

    store = NumberStore(n)

    for i in range(1, n + 1):
        value = _read_int(f"Enter number #{i}: ")
        store.insert(value)

    x = _read_int("Enter X (integer to search for): ")
    print(store.find_index_1based(x))


if __name__ == "__main__":
    main()
