import numpy as np
import math

# here's to learning the basics of how to script calculations

# simple spring mass dampener system
# simple second order diff eq form: m x** + cx* + kx = F(t)
# (intertial force) + (damping force) + (spring force) = (external force)

class SPD:
    def __init__(self,m,c,k):
        self.m = m # mass
        self.c = c # damping coefficient
        self.k = k # spring stiffness

    def accel(self,x,v,F):
        return (F - self.c*v - self.k*x) / (self.m)
    # rearranges the equation to solve for x**

    def nf(self):
        return math.sqrt(self.k / self.m)

    def zeta(self):
        return self.c/(2*math.sqrt(self.k*self.m))

    def energy(self,ke,pe):
        self.ke = ke
        self.pe = pe

    def ke(self):
        return (0.5*self.m*(self.v**2))

    def pe(self):
        return (0.5*self.k*(self.x**2))

sys1 = SPD(2,1,10)
sys2 = SPD(5,3,20)

print(sys1)
print(sys2)
