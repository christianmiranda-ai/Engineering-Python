import math
import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

# Problem 2-1:

# givens: n, mat, failure mode, UTS range, freq range
# governing equations: 

# assumptions:
# solve: plot histogram

A = np.arange(56.5,72.5,1)
B = np.array([2,18,23,31,83,109,138,151,139,130,82,49,28,11,4,2])
C = np.vstack([A,B])

plt.bar(A, B , width=1.0, edgecolor='black')
plt.xlabel('Range Midpoint UTS (MPa)')
plt.ylabel('Frequency')
plt.title('Histogram')
plt.show()

#the textbook shows the following... so ill do it to practice

class matrices:
    def __init__(self,A,B):
        self.A = A
        self.B = B
    
    def xf(self):
        self.total = 0
        for i in range(len(self.A)):
            self.xf_i = self.A[i] * self.B[i]
            self.total += self.xf_i
        return self.total

    def x2f(self):
        self.total2 = 0
        for i in range(len(self.A)):
            self.x2f_i = (self.A[i]**2) * self.B[i]
            self.total2 += self.x2f_i
        return self.total2

    def avgRange(self):
        return np.average(self.A, weights=self.B)

D = matrices(A,B)
D1 = D.xf()
D2 = D.x2f()
D3 = D.avgRange()

print(D1)
print(D2)