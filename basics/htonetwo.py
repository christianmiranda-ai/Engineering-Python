#HMT 5th

import math

# Problem 1.2: industrial furnace problem

# givens: T_surr, dia_o, T_surf, e, h
# governing equations: fouriers law
# assumptions:

class geometry:
    def __init__(self,L):
        self.dia_o = (70/1000) #m conv
        self.L = L

    def area(self):
        return (math.pi*((self.dia_o)*self.L))

class thermals:
    def __init__(self): #let T_surr = T_inf
        self.T_surr = (25+273.15) #K conv
        self.T_surf = (200+273.15) #K conv
        self.e = 0.8 #unitless
        self.h = 15 #W/m^2*K
        self.stef = 5.67*(10**-8) # W/m^2*K^4

class fourier: # q = q_conv + q_rad
    def __init__(self, area, therm):
        self.area = area
        self.therm = therm

    def rad(self): #radiation 
        return (
            self.therm.e * self.area * self.therm.stef *((self.therm.T_surf**4)-(self.therm.T_surr**4))
        )

    def conv(self): #convection
        return (
            self.therm.h * self.area * ((self.therm.T_surf)-(self.therm.T_surr))
        )

a = geometry(1)
b = a.area()

c = thermals()

ht = fourier(b,c)

d = ht.conv()
f = ht.rad()
g = d + f

# printing convection per unit length
print(d)
# printing radiation per unit length
print (g)