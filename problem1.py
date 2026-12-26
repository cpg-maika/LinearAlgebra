import numpy as py

#Ax = B
# standard basis: P = {[7, 5]}
# skewed basis: B = {[1,2], [3,1]}
# we find C1 and C2
# Bc = P

P = py.array([7, 5])
B = py.array([
    [1,3],
    [2,1]
])

C = py.linalg.solve(B, P)
print(f"Coordinates of P: {C}")