import numpy as np
from sklearn.neighbors import KNeighborsRegressor


def read_positive_int(prompt: str) -> int:
    while True:
        try:
            value = int(input(prompt).strip())
            if value <= 0:
                print("Please enter a positive integer (> 0).")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a positive integer.")


def read_float(prompt: str) -> float:
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("Invalid input. Please enter a real number (e.g., 3.5, -2, 0.01).")


def main() -> None:
    # Read N and k
    N = read_positive_int("Enter N (number of training points, positive integer): ")
    k = read_positive_int("Enter k (number of neighbors, positive integer): ")

    # Initialize arrays using NumPy
    X_train = np.empty((N, 1), dtype=float)  # shape (N, 1) for scikit-learn
    y_train = np.empty(N, dtype=float)

    # Read N (x, y) points one by one (x then y)
    print("\nEnter the training points one by one.")
    for i in range(N):
        x_val = read_float(f"Point {i + 1} - x: ")
        y_val = read_float(f"Point {i + 1} - y: ")
        X_train[i, 0] = x_val
        y_train[i] = y_val

    # Variance of labels in the training dataset (population variance, ddof=0)
    label_variance = float(np.var(y_train, ddof=0))
    print(f"\nVariance of training labels (y): {label_variance}")

    # Read query X
    X_query = read_float("\nEnter X (query point): ")

    # Validate k
    if k > N:
        print(f"Error: k = {k} cannot be greater than N = {N}.")
        return

    # k-NN Regression using scikit-learn
    model = KNeighborsRegressor(n_neighbors=k, weights="uniform")
    model.fit(X_train, y_train)

    y_pred = float(model.predict(np.array([[X_query]], dtype=float))[0])
    print(f"Predicted Y using k-NN Regression (k={k}) at X={X_query}: {y_pred}")


if __name__ == "__main__":
    main()