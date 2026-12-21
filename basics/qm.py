import math

class Particle:
    def __init__(self,mass):
        self.mass = mass

class Electron(Particle):
    def __init__(self):
        super().__init__(9.109*(10**-31))

class Proton(Particle):
    def __init__(self):
        super().__init__(1.673*(10**-27))

electron = Electron()
proton = Proton()

class PotentialWell:
    def __init__(self,particle,L):
        self.particle = particle
        self.L = L

    def energy(self,n): #allowed energy levels equation
        h = (6.62607*(10**-34)) # planck's constant, J*s
        return (n**2)*(h**2)/8*Particle


well1 = PotentialWell(electron, 1e-9)
well2 = PotentialWell(proton, 1e-9)
a = well1.energy(1)
b = well2.energy(1)

    
print(electron.mass)
print(proton.mass)