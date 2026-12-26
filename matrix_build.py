import numpy as np

#our 90-degree rotation matrix
R = np.array([
    [0, -1],
    [1, 0]
])

#our triangle vertices are the columns of matrix P
# P = [P1, P2, P3]
P = np.array([
    [1, 3, 2], #x coordinates
    [1, 1, 2]  #y coordinates
])

# @ symbol is python's matrix multiplication operator

P_transformed = R @ P
print(f"Original triangle vertices:\n{P}")
print(f"Transformed triangle vertices:\n{P_transformed}")