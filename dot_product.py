import numpy as np

#user ratings
a = np.array([5, 4, 1])
b = np.array([4, 5, 2])
c = np.array([1, 2, 5])

#compare a and b
#linalg.norm() is used to calculate the magnitude of the vectors
dot_product_ab = np.dot(a,b)
cos_theta_ab = dot_product_ab / (np.linalg.norm(a)*(np.linalg.norm(b)))
angle_ab = np.degrees(np.arccos(cos_theta_ab))

dot_product_ac = np.dot(a,c)
cos_theta_ac = dot_product_ac / (np.linalg.norm(a)*(np.linalg.norm(c)))
angle_ac = np.degrees(np.arccos(cos_theta_ac))

dot_product_bc = np.dot(b,c)
cos_theta_bc = dot_product_bc / (np.linalg.norm(b)*(np.linalg.norm(c)))
angle_bc = np.degrees(np.arccos(cos_theta_bc))

print(f"A and B: {angle_ab} degrees")
print(f"A and C: {angle_ac} degrees")
print(f"B and C: {angle_bc} degrees")