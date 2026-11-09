import numpy as np

#Given Equations

# a + 2*(a + c) - 5 =0
# 3*b + (b - c) + 8 = 0
# 10*c + 5*(c-b) - 5*(a - c) = 0

#Set up matrix for system of equations
A = np.array([3, 0, 2]
             [0, 4, -1]
             [-5, -5, 20], dtype= float)

#Set up matrix for constants
B = np.array([5, -8, 0], dtype = float)

currents = np.linalg.solve(A, B)

print(currents)