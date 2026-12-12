import numpy as np

#A the "recipe" matrix
A = np.array([
    [300, 100],
    [100, 200]
])

#B the "stock" vector
B = np.array([11000, 8000])

#X "the problem" vector | solving the system Ax = B for x
X = np.linalg.solve(A, B)

print(f"Blend A(x): {X[0]}")
print(f"Blend B(y): {X[1]}")


