import numpy as np
## updated
class KNNRegressor:
    """A simple k-Nearest Neighbors regressor for 1D features."""
    
    def __init__(self):
        self.X = None  # training features (numpy array)
        self.y = None  # training targets (numpy array)
    
    def fit(self, X, y):
        """Store the training data."""
        self.X = np.array(X, dtype=float)
        self.y = np.array(y, dtype=float)
    
    def predict(self, X_query, k):
        """
        Predict the target value for a single query point X_query
        using k-nearest neighbors regression (unweighted average).
        """
        if k > len(self.X):
            raise ValueError("k cannot be greater than the number of training points.")
        
        # Compute absolute differences
        distances = np.abs(self.X - X_query)
        # Get indices of the k smallest distances
        nearest_indices = np.argsort(distances)[:k]
        # Average the corresponding target values
        return np.mean(self.y[nearest_indices])


def main():
    # Read N (positive integer)
    while True:
        try:
            N = int(input("Enter N (positive integer): "))
            if N > 0:
                break
            else:
                print("N must be positive. Try again.")
        except ValueError:
            print("Invalid input. Please enter an integer.")
    
    # Read k (positive integer)
    while True:
        try:
            k = int(input("Enter k (positive integer): "))
            if k > 0:
                break
            else:
                print("k must be positive. Try again.")
        except ValueError:
            print("Invalid input. Please enter an integer.")
    
    # If k > N, we can output error later, but we'll store points anyway
    # for consistency with the requirement.
    
    # Read N points
    points_x = []
    points_y = []
    print(f"Please enter {N} points (x and y, one pair at a time):")
    for i in range(N):
        while True:
            try:
                x = float(input(f"Enter x for point {i+1}: "))
                y = float(input(f"Enter y for point {i+1}: "))
                points_x.append(x)
                points_y.append(y)
                break
            except ValueError:
                print("Invalid number. Please enter real numbers.")
    
    # Read query X
    while True:
        try:
            X_query = float(input("Enter X for prediction: "))
            break
        except ValueError:
            print("Invalid number. Please enter a real number.")
    
    # Check k <= N
    if k > N:
        print("Error: k cannot be greater than N.")
        return
    
    # Create regressor and predict
    regressor = KNNRegressor()
    regressor.fit(points_x, points_y)
    result = regressor.predict(X_query, k)
    
    # Output the result
    print(f"The predicted Y (k-NN regression, k={k}) is: {result}")


if __name__ == "__main__":
    main()