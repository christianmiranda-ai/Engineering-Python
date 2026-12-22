#HMT 5th

import math
import sympy as sp

# Problem 1.4: ice

# givens: m, T_f, W, L, k
# governing equations: 
#
# eq (1): T_1 > T_f
# assumptions: no work terms, no  mass transfer, no PE/KE change, heat transfer via conduction, Eo & Eg cancel
# solve: eq. for time needed to melt ice

# work backwards from fourier law...
# schematic denotes energy terms, start with energy balance

# formalized...
# delta E st = Ei + Eg - Eo
# delta E st = Ei + Eg
# (delta U) = Ei

#aka... (note qx = kJ/kg)
# delta E sys: Qi - Qo + Wi - Wo + Emi - Emo = delta U + delta PE + delta KE
# delta E sys: Qi = delta U
# (q''x) = ( -k (T2 - T1)/(L) )) = delta U
# integral from t1 to t2 (q''x) [W/m^2] dA -> Q dot [kW] = q''x * A
# therefore integral again -> Qi = Q dot * (delta t) [kJ]
# delta E sys: (q''x * A * delta t) = delta U

# ---

class calc:
    def __init__(self):
        self.M = sp.symbols("M")
        self.W = sp.symbols("W")
        self.k = sp.symbols("K")
        self.T1 = sp.symbols("T1")
        self.T2 = sp.symbols("T2")
        self.L = sp.symbols("L")
        self.thick = sp.symbols("thick")
        self.areaIn = sp.symbols("areaIn")
        self.delT = sp.symbols("delT")
        self.deltaU = sp.symbols("delta_U")

    def areaOut(self):
        return (
            6*self.W**2
        )

    def qDoublePrime(self):
        return (
            (-(self.k*(self.T2 - self.T1))/(self.L))
        )

    def solve(self):
         balanceEq = sp.Eq(self.areaOut()*self.qDoublePrime()*self.delT, self.deltaU)
         return sp.solve(balanceEq, self.delT)

a = calc()

result = a.solve()
sp.pprint(result)

# you can substitute what delta U is at the end but ya... correct