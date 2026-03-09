import numpy as np
from sklearn.metrics import precision_score, recall_score


# Ask for number of points
N = int(input("Enter a positive integer N: "))
    
# Initialize numpy arrays of length N (data initialization using numpy)
x = np.zeros(N, dtype=int)  # ground truth
y = np.zeros(N, dtype=int)  # predicted
    
# Read N points (data insertion using numpy)
for i in range(N):
    x_val = int(input(f"Enter x (ground truth) for point {i+1} (0 or 1): "))
    y_val = int(input(f"Enter y (predicted) for point {i+1} (0 or 1): "))
    x[i] = x_val
    y[i] = y_val
    
# Compute precision and recall using scikit-learn
# zero_division=0 handles cases where there are no positive predictions or no positive ground truth
precision = precision_score(x, y, zero_division=0)
recall = recall_score(x, y, zero_division=0)
    
# Output results
print(f"Precision: {precision:.2f}")
print(f"Recall: {recall:.2f}")
