# Simple program: read N numbers, then read X, output -1 or 1-based index of X

N = int(input("Enter N (positive integer): "))

nums = []
for i in range(N):
    nums.append(int(input(f"Enter number #{i+1}: ")))

X = int(input("Enter X (integer): "))

if X in nums:
    print(nums.index(X) + 1)  # 1-based index of first occurrence
else:
    print(-1)
