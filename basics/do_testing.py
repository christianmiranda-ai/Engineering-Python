import math
import numpy as np

# the following is an attempt to see how well i can apply some of the design optimization techniques to core classes

# objective: design a rectangular Al cantilever beam that minimizes mass while [...]
# satisfying bending stress and tip deflection requirements

class material: # material properties only
    def __init__(self,E,rho,S_y):
        self.E = E
        self.rho = rho
        self.S_y = S_y
        self.m

class geometry: # relating to the cross-section
    def __init__(self,L,b,h,P):
        self.L = L
        self.b = b
        self.h = h
        self.P = P

    E_i = material.E

    def area(self):
        return (self.b*self.h)

    def I(self):
        return (self.b*(self.h**3))/(12)

    def V(self):
        return self.area()*self.L

    def sigma_max(self):
        return self.P*self.L*(self.h/2)/self.I()

    def deflection(self):
        return self.P*(self.L**3)/(3*self.E_i*self.I())

b_i = geometry.b()
h_i = geometry.h()
rho_i = geometry.rho()
L_i = geometry.L()
P_i = geometry.P()
s_i = geometry.sigma_max()
d_i = geometry.deflection()


class desOpt: #design optimization stuff
    def __init__(self):
        return 

    def dv(self,b_i,h_i):
        return np.array([[b_i],[h_i]])

    def obj(self):
        return rho_i*b_i*h_i*L_i

    def ineq1(self): # g1 constraint for sigma_max
        if s_i - 138 <= 0:
            return True
        else: False

    def ineq2(self): # g2 constraint for deflection
        if d_i - 2 <= 0:
            return True
        else: False