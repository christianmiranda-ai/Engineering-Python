import math
# Given:
# EM wave traveling through air encounters dielectric material at normal incidence
# but what remains is transmitted into the material

# Find:
# a. wave velocity in both materials
# b. wavelength in both materials
# c. wave impedance of both materials
# d. electric field reflection coefficient
# e. % of incident power reflected
# f. % of incident power transmitted

c_0 = 3*(10)**8 # m/s, speed of light
eta_0 = 377 # r/s, vacuum impedance
f = 10*(10**9) # GHz, wave frequency

class material:
    epsilon_r_glass = 4.0
    mu_r_glass = 1.0
    epsilon_r_air = 1.0
    mu_r_air = 1.0

    def __init__(self):
        return

    def velocity1(self): #glass
        return (c_0)/ math.sqrt((self.mu_r_glass*self.epsilon_r_glass))

    def velocity2(self): #air
            return (c_0)/ math.sqrt((self.mu_r_air*self.epsilon_r_air))

    def impedance1(self): #glass
        return (eta_0*math.sqrt(self.mu_r_glass / self.epsilon_r_glass))

    def impedance2(self): #air
            return (eta_0*math.sqrt(self.mu_r_air / self.epsilon_r_air))

mat=material()

class wave_interface:

    def __init__(self,mat):
        self.mat = mat
        return

    def wavelength_1(self): # transmitted wave, glass
        return (self.mat.velocity1()/f)

    def wavelength_2(self): # reflected wave, air
        return (self.mat.velocity2()/f)

    def reflection_coefficient(self): # combined
        return ((self.mat.impedance1() - self.mat.impedance2()) / (self.mat.impedance2() + self.mat.impedance1()))

    def reflected_power(self): # combined
        return (abs(self.reflection_coefficient()))**2

    def transmitted_power(self): #combined
         return (1 - self.reflected_power())

a = wave_interface(mat).transmitted_power()
print(f"Transmitted Power: {a*100:.2f}%")