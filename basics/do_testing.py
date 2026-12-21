# going through and noting the diff between GPT and my code

import numpy as np
from scipy.optimize import minimize # forgot to add pkg


class Material:  # same as i had it

    def __init__(self, E, rho, S_y): #same
        self.E = E
        self.rho = rho
        self.S_y = S_y


class Geometry: #same as i had it

    def __init__(self, L, b, h):
        self.L = L
        self.b = b
        self.h = h

    def area(self):
        return self.b * self.h

    def inertia(self):
        return self.b * self.h**3 / 12

    def volume(self):
        return self.area() * self.L



class Beam:  # where i f'd up...

    def __init__(self, material, geometry, P): # i thought to 
        self.material = material
        self.geometry = geometry
        self.P = P

    def mass(self):
        # Convert
        return self.material.rho * self.geometry.volume() * 1e-9

    def stress(self):
        return (
            self.P * self.geometry.L * (self.geometry.h / 2)
            / self.geometry.inertia()
        )

    def deflection(self):
        return (
            self.P * self.geometry.L**3
            / (3 * self.material.E * self.geometry.inertia())
        )

    def factor_of_safety(self):
        return self.material.S_y / self.stress()


class DesignOptimization:

    def __init__(self, material, L, P):
        self.material = material
        self.L = L
        self.P = P

        # Design requirements
        self.FoS_min = 2
        self.delta_max = 2

        # Design variable bounds
        self.bounds = [(10, 100), (10, 100)]

    def create_beam(self, x):
        b, h = x
        geo = Geometry(self.L, b, h)
        return Beam(self.material, geo, self.P)

    def objective(self, x):
        beam = self.create_beam(x)
        return beam.mass()

    def constraints(self, x):
        beam = self.create_beam(x)

        sigma_allow = self.material.S_y / self.FoS_min

        g1 = beam.stress() - sigma_allow
        g2 = beam.deflection() - self.delta_max

        return np.array([g1, g2])

    def is_feasible(self, x):
        lower = np.array([10, 10])
        upper = np.array([100, 100])

        return bool(
            np.all(self.constraints(x) <= 1e-6)
            and np.all(x >= lower)
            and np.all(x <= upper)
        )

    def optimize(self, x0):

        result = minimize(
            fun=self.objective,
            x0=x0,
            method="SLSQP",
            bounds=self.bounds,
            constraints=[
                {
                    "type": "ineq",
                    "fun": lambda x: -self.constraints(x)
                }
            ],
            options={"ftol": 1e-10, "maxiter": 500}
        )

        return result


# ==========================================
# MAIN PROGRAM
# ==========================================

# Fixed parameters
aluminum = Material(70000, 2700, 276)

problem = DesignOptimization(aluminum, 500, 1000)

# Initial design vector
x0 = np.array([40.0, 40.0])

# Initial design
initial = problem.create_beam(x0)

print("INITIAL DESIGN")
print("Mass:", initial.mass(), "kg")
print("Stress:", initial.stress(), "MPa")
print("Deflection:", initial.deflection(), "mm")
print("Feasible:", problem.is_feasible(x0))

# Perform optimization
result = problem.optimize(x0)

# Optimal design vector
x_opt = result.x

optimal = problem.create_beam(x_opt)

print("\nOPTIMIZED DESIGN")
print("Converged:", result.success)
print("Solver message:", result.message)
print("Width:", x_opt[0], "mm")
print("Height:", x_opt[1], "mm")
print("Mass:", optimal.mass(), "kg")
print("Stress:", optimal.stress(), "MPa")
print("Deflection:", optimal.deflection(), "mm")
print("Factor of safety:", optimal.factor_of_safety())
print("Constraints:", problem.constraints(x_opt))
print("Feasible:", problem.is_feasible(x_opt))

reduction = (
    (initial.mass() - optimal.mass())
    / initial.mass() * 100
)

print("Mass reduction:", reduction, "%")