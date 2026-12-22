#HMT 5th

import math
import sympy as sp

# Problem 1.3: conducting rod

# givens: D, R_e, I, T_surf, T_surr, E_dotOut, h
# governing equations: fouriers law, energy balance (rate form)
# assumptions: 

# notebook:

# dE_sys/dt = dE_in - dE_out
# dE/dt: Q dot in - Q dot out + W dot in - W dot out + sum m dot in * (h + v^2/2 + gz) - sum m dot out (...)
# cancel -> q dot in, work out (work in exists in terms of electric work), ke/pe ~ 0, m dot in = m dot out,

# dE/dt : (Q dotOut) + (W dotIn) = m_dot*(h_out - h_in)
# dE/dt : (q_dotCv + q_dotRad) + (V*I) = (h_out - h_in)
# dE/dt : ( (hA(T_surf - T_surr)) + (e*A*stef)*(T_surf**4 - T_surr**4) ) + (VI) = (h_out - h_in)

# where i ended... lol
# - - - - - - - - - - - - - - 
# - - - - - - - - - - - - - -
# - - - - - - - - - - - - - -
# - - - - - - - - - - - - - -
# - - - - - - - - - - - - - -
# where GPT begins...

import sympy as sp

D, L, rho, c = sp.symbols("D L rho c", positive=True)

I, R_e = sp.symbols("I R_e")

h, e, sigma = sp.symbols("h epsilon sigma")

T, T_inf, T_sur = sp.symbols("T T_inf T_sur")

dTdt = sp.Symbol("dTdt")

# Geometry
A = sp.pi * D * L
V = sp.pi * D**2 * L / 4

# Governing equations
W_in = I**2 * R_e * L

q_conv = h * A * (T - T_inf)

q_rad = e * sigma * A * (T**4 - T_sur**4)

E_storage = rho * V * c * dTdt

# Conservation of energy
balance = sp.Eq(
    E_storage,
    W_in - q_conv - q_rad
)

# Solve symbolically
solution = sp.solve(balance, dTdt)[0]

sp.pprint(sp.factor(solution))