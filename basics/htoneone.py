#HMT 5th

import math

# Problem 1.1: industrial furnace problem

# givens: t, k, T2, T1, A
# governing equations: fouriers law
# assumptions: 1D HT, ss 

class geom:
    def __init__(self,w,h):
        self.w = w
        self.h = h

    def area(self):
        return (
            self.w*self.h
        )

class fourier:
    def __init__(self,T2,T1,k,L):
        self.T2 = T2
        self.T1 = T1
        self.k = k
        self.L = L

    def calc(self): # q''x = k*frac{(deltaT)(L)}
        # recall: qx = q''x * A
        return (
            (s1*self.k*(self.T2 - self.T1)/self.L)
        )

a = geom(1.2,0.5)
s1 = a.area()

b = fourier(1150,1400,1.7,0.15)
s2 = b.calc()

print(s2)