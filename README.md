# Operations Research

Learning material for **Fundamentals of Operations Research**: worked examples and
exercises in modeling and solving optimization problems with Python.

## Contents

| Folder | Topic | Tools |
|---|---|---|
| `LP/` | Linear Programming | Pyomo, PuLP, OR-Tools, SCIP |
| `MILP/` | Mixed-Integer Linear Programming | Pyomo, OR-Tools, SCIP |
| `NLP/` | Nonlinear Programming | Pyomo, SCIP |
| `MINLP/` | Mixed-Integer Nonlinear Programming | Pyomo (MindtPy), SCIP |
| `CP/` | Constraint Programming | OR-Tools CP-SAT |
| `GA_and_PSO/` | Genetic Algorithms and Particle Swarm Optimization | geneticalgorithm, pyswarm |
| `Examples_last_section/` | Applied examples (area, revenue, routing, linear OPF) | Pyomo, OR-Tools |

All examples live under `src/operations_research/`.

## Getting started

Requires Python 3.12+ and [uv](https://docs.astral.sh/uv/).

```sh
uv sync
uv run python src/operations_research/LP/ex_LP_pyomo.py
```

Some examples need extra packages (e.g. `pyomo`, `pulp`, `pyscipopt`, `pandas`,
`openpyxl`, `geneticalgorithm`, `pyswarm`) and external solvers such as GLPK, IPOPT or
SCIP. Scripts that read `.xlsx` inputs should be run from their own folder.
