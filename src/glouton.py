"""Heuristique pour trouver une solution réalisable du GAP."""
import numpy as np
from gap import load, profit, is_feasible


def glouton(inst, ordre):
    """Parcourt les tâches dans `ordre`. Chaque tâche va chez l'agent qui a assez de capacité et qui consomme le moins de ressource."""
    capa=inst.b.copy() # capacité restante de chaque agent qu'on va modifier
    x = np.zeros(inst.T, dtype=int)
    for t in ordre:
        ok = np.where(inst.r[:, t] <= capa)[0] # agents qui peuvent la prendre
        if len(ok)==0:
            return None
        i=ok[np.argmin(inst.r[ok, t])] #on prend l'agent qui consomme le moins de ressource
        x[t]= i
        capa[i]-=inst.r[i, t]
    return x


if __name__ == "__main__":
    for f, sign in [(f"gap{i}", 1) for i in range(1, 13)] + [(f"gap{c}", -1) for c in "abcd"]:
        for inst in load(f"../data/{f}.txt", sign):
            x = glouton(inst, range(inst.T))  # ordre naturel des tâches
            if x is None:
                print(inst.name, "ECHEC")
            else:
                print(inst.name, "profit", profit(inst, x), "réalisable", is_feasible(inst, x))
