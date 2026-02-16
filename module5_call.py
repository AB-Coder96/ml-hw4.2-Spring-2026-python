# module5_call.py

from module5_mod import NumberStore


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
