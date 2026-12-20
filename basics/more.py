import numpy as np
import math

class Rod:
    def __init__(self,P,L,A,E,S_y):
        self.P = P
        self.L = L
        self.A = A
        self.E = E
        self.S_y = S_y

    def stress(self):
        return self.P/self.A

    def strain(self):
        return (self.stress()/self.E)

    def deformation(self):
        return (self.strain()*self.L)

    def fos(self):
        return self.S_y / abs(self.stress())

    def is_safe(self):
        if self.fos() >= 2.0:
            return True
        else:
            return False

steel = Rod(10000,500,100,200000,250)
a = steel.stress()
b = steel.strain()
c = steel.deformation()
h = steel.fos()
j = steel.is_safe()

aluminum = Rod(10000,500,100,70000,276)
d = aluminum.stress()
e = aluminum.strain()
f = aluminum.deformation()
i = aluminum.fos()
k = aluminum.is_safe()

print(f"Steel Rod, Stress: {a:.2f} MPa")
print(f"Steel Rod, Strain: {b:.6f}")
print(f"Steel Rod, Deformation: {c:.4f} mm")
print(f"Steel Rod, FOS: {h:.2f}")
print(f"Steel Rod, Safe?: {j}")

print(f"Al Rod, Stress: {d:.2f} MPa")
print(f"Al Rod, Strain: {e:.6f}")
print(f"Al Rod, Deformation: {f:.4f} mm")
print(f"Al Rod, FOS: {i:.2f}")
print(f"Al Rod, Safe?: {k}")

steel.P = 13000
aluminum.P = 13000

print(steel.fos())
print(steel.is_safe())

print(aluminum.fos())
print(aluminum.is_safe())