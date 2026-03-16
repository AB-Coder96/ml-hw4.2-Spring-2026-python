import numpy as np
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

print("kNN Classifier with Hyperparameter Search")

# Read training set size
N = int(input("Enter the number of training pairs N: "))

# Initialize training arrays using NumPy
train_x = np.zeros((N, 1))
train_y = np.zeros(N, dtype=int)

print("Enter the training pairs (x, y):")
for i in range(N):
    x = float(input(f"Training pair {i+1} - x: "))
    y = int(input(f"Training pair {i+1} - y: "))
    train_x[i] = x
    train_y[i] = y

# Read test set size
M = int(input("Enter the number of test pairs M: "))

# Initialize test arrays
test_x = np.zeros((M, 1))
test_y = np.zeros(M, dtype=int)

print("Enter the test pairs (x, y):")
for i in range(M):
    x = float(input(f"Test pair {i+1} - x: "))
    y = int(input(f"Test pair {i+1} - y: "))
    test_x[i] = x
    test_y[i] = y

best_k = 1
best_accuracy = 0

# Try k from 1 to 10
for k in range(1, 11):
    if k > N:
        break

    model = KNeighborsClassifier(n_neighbors=k)
    model.fit(train_x, train_y)

    predictions = model.predict(test_x)
    accuracy = accuracy_score(test_y, predictions)

    if accuracy > best_accuracy:
        best_accuracy = accuracy
        best_k = k

print("\nBest k:", best_k)
print("Test accuracy:", best_accuracy)