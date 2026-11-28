"""Solve a small linear program with the OR-Tools model_builder API and GLOP.

Maximize x + y subject to:
    -x + 2y <= 8
    2x + y <= 14
    2x - y <= 10
    0 <= x, y <= 10

Syntax documentation:
    https://or-tools.github.io/docs/pdoc/ortools/linear_solver/python/model_builder.html
"""

from ortools.linear_solver.python import model_builder as mb

model = mb.Model()

x = model.new_num_var(0, 10, "x")
y = model.new_num_var(0, 10, "y")

model.add(-x + 2 * y <= 8)
model.add(2 * x + y <= 14)
model.add(2 * x - y <= 10)

model.maximize(x + y)

solver = mb.Solver("GLOP")
status = solver.solve(model)

if status == mb.SolveStatus.OPTIMAL:
    print("Optimal Found")

print("x:", solver.value(x))
print("y:", solver.value(y))
