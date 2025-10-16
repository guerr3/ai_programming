import numpy as np
from scipy.sparse import csc_matrix
import osqp

def solve_optimization_problem(P, q, A, l, u):
    # P en A moeten als sparse matrices worden doorgegeven
    sparse_A = csc_matrix(A)
    sparse_P = csc_matrix(P)

    # OSQP initialisatie
    prob = osqp.OSQP()
    prob.setup(sparse_P, q, sparse_A, l, u)

    # Oplossing
    result = prob.solve()

    return result.x

a = 13
b = 11
c = 21/2
P = np.array([[a, c], [c, b]])


q = np.array([-1300, -1050])
l = np.array([0, 0, 0, 0]) 
u = np.array([100, 100, np.inf, np.inf])

A = np.array([[3, 1.5],[2,3],[1,0],[0,1]])


optimal_solution = solve_optimization_problem(P, q, A, l, u)
print("Optimale oplossing is", int(optimal_solution[0]),"taarten en", int(optimal_solution[1]),"pistolets produceren")