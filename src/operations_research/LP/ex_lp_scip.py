"""Solve a small linear program with PySCIPOpt (SCIP).

Maximize x + y subject to:
    -x + 2y <= 8
    2x + y <= 14
    2x - y <= 10
    0 <= x, y <= 10

Syntax documentation: https://pyscipopt.readthedocs.io/en/latest/
"""

from pyscipopt import Model

model = Model("exemplo")

x = model.addVar(name='x', lb=0, ub=10)
y = model.addVar(name='y', lb=0, ub=10)

model.setObjective(x + y, sense="maximize")

model.addCons(-x + 2 * y <= 8, name="cons_1")
model.addCons(2 * x + y <= 14, name="cons_2")
model.addCons(2 * x - y <= 10, name="cons_3")

model.optimize()

best_solution = model.getBestSol()

print(f"Best solution: x = {model.getSolVal(best_solution, x)}, y = {model.getSolVal(best_solution, y)}")
print(f"Objective value: {model.getObjVal()}")

for decision_var in [x, y]:
    print(f"Variable {decision_var.name} has value {model.getVal(decision_var)}")
