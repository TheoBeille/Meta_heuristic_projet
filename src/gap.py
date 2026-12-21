
import time
import numpy as np


class Instance:
    def __init__(self, name, M, T, c, r, b, sign):
        self.name, self.M, self.T = name, M, T
        self.c, self.r, self.b = c, r, b      # c, r : (M, T) ; b : (M,)
        self.sign = sign


def load(path, sign):
    """Lit un fichier et renvoie les instances"""
    tok = open(path).read().split() 
    it = iter(tok)
    P = int(next(it)) #nombre d'instances 
    out=[]
    for p in range(P):
        M, T = int(next(it)), int(next(it))
        c = np.array([[int(next(it)) for _ in range(T)] for _ in range(M)])
        r = np.array([[int(next(it)) for _ in range(T)] for _ in range(M)])
        b = np.array([int(next(it)) for _ in range(M)])
        out.append(Instance(f"{path.split('/')[-1][:-4]}-{p+1}", M, T, c, r, b, sign))
    return out


def profit(inst, x):
    """objectif de min ou max avec la solution x"""
    return int(inst.c[x, np.arange(inst.T)].sum())


def load_per_agent(inst, x):
    """Ressource consommée par chaque agent."""
    return np.bincount(x, weights=inst.r[x, np.arange(inst.T)], minlength=inst.M)


def is_feasible(inst, x):
    return bool((load_per_agent(inst, x)<=inst.b).all())

