"""Voisinages du GAP : shift et swap. Seuls les voisins réalisables sont générés."""
import numpy as np
from gap import Instance, load, profit, load_per_agent, is_feasible
from glouton import glouton


def voisins_shift(inst, x):
    """Shift : la tâche t passe de l'agent x[t] à un autre agent j.
    Taille maximale : T*(M-1). Rend des couples (t, j)."""
    charge = load_per_agent(inst, x)
    for t in range(inst.T):
        for j in range(inst.M):
            # le nouvel agent j doit avoir la place pour t (l'ancien agent ne peut que gagner de la place)
            if j != x[t] and charge[j] + inst.r[j, t] <= inst.b[j]:
                yield (t, j)


def voisins_swap(inst, x):
    """Swap : les tâches t et u échangent leurs agents (x[t] != x[u]).
    Taille maximale : T*(T-1)/2. Rend des couples (t, u)."""
    charge = load_per_agent(inst, x)
    for t in range(inst.T):
        for u in range(t + 1, inst.T):
            i, j = x[t], x[u]
            if i == j:
                continue
            # i reçoit u et perd t ; j reçoit t et perd u
            if (charge[i] - inst.r[i, t] + inst.r[i, u] <= inst.b[i]
                    and charge[j] - inst.r[j, u] + inst.r[j, t] <= inst.b[j]):
                yield (t, u)


def appliquer_shift(x, mv):
    y = x.copy()
    y[mv[0]] = mv[1]
    return y


def appliquer_swap(x, mv):
    y = x.copy()
    y[mv[0]], y[mv[1]] = x[mv[1]], x[mv[0]]
    return y


def exemple():
    """Petite instance (3 agents, 4 tâches) pour illustrer les voisinages dans le rapport."""
    c = np.array([[6, 4, 5, 3], [5, 7, 2, 4], [3, 2, 6, 5]])
    r = np.array([[2, 3, 4, 2], [3, 2, 2, 4], [4, 4, 3, 3]])
    b = np.array([5, 5, 6])
    inst = Instance("exemple", 3, 4, c, r, b, +1)
    x = np.array([0, 1, 2, 0])
    print("x =", x, "profit", profit(inst, x), "charges", load_per_agent(inst, x), "capacités", b)
    print("\nvoisins shift (taille max", inst.T * (inst.M - 1), ")")
    for mv in voisins_shift(inst, x):
        y = appliquer_shift(x, mv)
        print(" tâche", mv[0], "-> agent", mv[1], ":", y, "profit", profit(inst, y))
    print("\nvoisins swap (taille max", inst.T * (inst.T - 1) // 2, ")")
    for mv in voisins_swap(inst, x):
        y = appliquer_swap(x, mv)
        print(" échange tâches", mv, ":", y, "profit", profit(inst, y))


def etude_tailles():
    """Pour chaque fichier : taille max théorique et nombre moyen de voisins réalisables
    autour de la solution du glouton."""
    print(f"{'fichier':8}{'M':>3}{'T':>5}{'shift max':>11}{'shift réal.':>12}{'swap max':>10}{'swap réal.':>11}")
    for f, sign in [(f"gap{i}", 1) for i in range(1, 13)] + [(f"gap{c}", -1) for c in "abcd"]:
        for inst in load(f"../data/{f}.txt", sign)[:1]:      # une instance par fichier (même taille)
            x = glouton(inst, range(inst.T))
            ns = sum(1 for _ in voisins_shift(inst, x))
            nw = sum(1 for _ in voisins_swap(inst, x))
            print(f"{f:8}{inst.M:3}{inst.T:5}{inst.T*(inst.M-1):11}{ns:12}{inst.T*(inst.T-1)//2:10}{nw:11}")


if __name__ == "__main__":
    exemple()
    print()
    etude_tailles()
