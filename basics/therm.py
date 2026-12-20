import numpy as np
import math

# analyzing state one to two:
# del_E : Q in = delta(U)
# del_m : (no mass transfer)
# del_S : delta(S) + Q/T_s = 0

constant_cv = 0.718 #kJ/kg*K
constant_R = 0.287 #kJ/kg*K

# a. mass of air
# IGL applies, therefore PV = mRT

class ig_1:
    def __init__(self,P_1,T_1,V_1):
        self.P_1 = P_1
        self.T_1 = T_1
        self.V_1 = V_1

    def mass_1(self):
        return (self.P_1*self.V_1)/(constant_R*self.T_1)

# b. Pressure at State 2
# IGL applies, m1 = m2 & V_1=V_2
# therefore P_2 = (m_2 * R * T_2) / (V_2)

class ig_2:
    def __init__(self,state1,T_2):
        self.state1 = state1
        self.T_2 = T_2

    def mass_2(self):
        return self.state1.mass_1()

    def P_2(self):
        return (self.mass_2()*constant_R*self.T_2)/(self.state1.V_1)

    def Q_in(self):
        return self.mass_2()*constant_cv*(self.T_2 - self.state1.T_1)

# c. Q in
# sub as form m*c_v*(T_2*T_1)

state1 = ig_1(200,300,0.5)
state2 = ig_2(state1,450)

a = state1.mass_1()
b = state2.P_2()
q = state2.Q_in()

print(f"Mass of Air {a:.2f} kg")
print(f"P2 of Air {b:.2f} MPa")
print(f"Heat Transfer Input {q:.2f} kW")