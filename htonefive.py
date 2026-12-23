#HMT 5th
import math
import sympy as sp

# Problem 1.5:

# givens: k, T2, e, T_sur, T_inf, h, L 
# governing equations: 

# assumptions: three modes of heat transfer, 
# solve: T_inner

# lazy method all one class, but mostly symbolic & non-sp
class all:
    def __init__(self,k,e,h,T_out,L,T_sur,T_inf):
        self.k = k # 1.2
        self.e = e # 0.8
        self.h = h # 20
        self.T_out = T_out #100 deg C
        self.T_in = sp.symbols("T_in")
        self.L = L # 0.15
        self.A = sp.symbols("A")
        self.T_sur = T_sur
        self.T_inf = T_inf
        self.stef = (5.670374419*(10**-8))

    def area(self):
         return ()

    def qCond(self): # Q dot
            return -self.k*self.A*(self.T_out - self.T_in)/self.L
    
    def qConv(self): # Q dot
         return (
            self.h*self.A*(self.T_out - self.T_inf)
         )

    def qRad(self): # Q dot
         return (
            self.e*self.stef*self.A*((self.T_out**4)-(self.T_sur**4))
         )

    def solveAll(self): # had a lot of trouble here, i was trying to embed this process into qCond but its easier this way
         qBalance = sp.Eq((self.qCond()),(self.qConv()+self.qRad()))
         return sp.solve(qBalance,self.T_in)

a = all(1.2,0.8,20,373.15,0.15,298.15,298.15)
b = a.solveAll()
sp.pprint(b) # correct [K]