"""Tableau de résultats du glouton sur les 84 instances -> rapport/tab_glouton.tex"""
import time
from gap import load, profit, is_feasible
from glouton import glouton

# Optimums (ou meilleurs majorants) du sujet. gap1..gap12 : dans l'ordre des 5 instances.
OPT_GAP = {
    1: [336, 327, 339, 341, 326],      2: [434, 436, 420, 419, 428],
    3: [580, 564, 573, 570, 564],      4: [656, 644, 673, 647, 664],
    5: [563, 558, 564, 568, 559],      6: [761, 759, 758, 752, 747],
    7: [942, 949, 968, 945, 951],      8: [1133, 1134, 1141, 1117, 1127],
    9: [709, 717, 712, 723, 706],      10: [958, 963, 960, 947, 947],
    11: [1139, 1178, 1195, 1171, 1171], 12: [1451, 1449, 1433, 1447, 1446],
}
# gapa..gapd : l'ordre du fichier n'est pas celui de la table 2, on associe par (M, T).
OPT_ABCD = {
    "a": {(5, 100): 1698, (10, 100): 1360, (20, 100): 1158, (5, 200): 3235, (10, 200): 2623, (20, 200): 2339},
    "b": {(5, 100): 1843, (10, 100): 1407, (20, 100): 1166, (5, 200): 3552, (10, 200): 2827, (20, 200): 2339},
    "c": {(5, 100): 1931, (10, 100): 1402, (20, 100): 1243, (5, 200): 3456, (10, 200): 2806, (20, 200): 2391},
    "d": {(5, 100): 6353, (10, 100): 6347, (20, 100): 6185, (5, 200): 12742, (10, 200): 12430, (20, 200): 12241},
}
REPETITIONS = 200  # le glouton est très rapide : on moyenne le temps sur plusieurs exécutions


def mesurer(inst):
    t0 = time.perf_counter()
    for _ in range(REPETITIONS):
        x = glouton(inst, range(inst.T))
    return x, (time.perf_counter() - t0) / REPETITIONS


def main():
    lignes = []
    fichiers = [(f"gap{i}", 1, i) for i in range(1, 13)] + [(f"gap{c}", -1, c) for c in "abcd"]
    for f, sign, k in fichiers:
        for p, inst in enumerate(load(f"../data/{f}.txt", sign)):
            opt = OPT_GAP[k][p] if sign == 1 else OPT_ABCD[k][(inst.M, inst.T)]
            x, tps = mesurer(inst)
            assert x is not None and is_feasible(inst, x)
            val = profit(inst, x)
            ecart = 100 * abs(opt - val) / opt              # écart relatif à l'optimum, en %
            lignes.append((inst.name, inst.M, inst.T, val, opt, tps, ecart))

    # tableau complet (84 lignes), non inclus dans le rapport
    with open("../rapport/tab_glouton_complet.tex", "w") as out:
        out.write("\\begin{longtable}{lrrrrrr}\n\\toprule\n")
        out.write("Instance & $M$ & $T$ & Valeur & Optimum & Temps (ms) & Écart (\\%) \\\\\n\\midrule\n\\endhead\n")
        for nom, M, T, val, opt, tps, ec in lignes:
            out.write(f"{nom} & {M} & {T} & {val} & {opt} & {tps*1000:.3f} & {ec:.1f} \\\\\n")
        out.write("\\bottomrule\n\\end{longtable}\n")

    # tableau du rapport : 1re instance de chaque fichier + écart moyen sur tout le fichier
    with open("../rapport/tab_glouton.tex", "w") as out:
        out.write("\\begin{tabular}{lrrrrrrr}\n\\toprule\n")
        out.write("Instance & $M$ & $T$ & Valeur & Optimum & Temps (ms) & Écart (\\%) & Écart moy. fichier (\\%) \\\\\n\\midrule\n")
        for f, _, _ in fichiers:
            du_fichier = [l for l in lignes if l[0].rsplit("-", 1)[0] == f]
            nom, M, T, val, opt, tps, ec = du_fichier[0]
            moy = sum(l[6] for l in du_fichier) / len(du_fichier)
            out.write(f"{nom} & {M} & {T} & {val} & {opt} & {tps*1000:.3f} & {ec:.1f} & {moy:.1f} \\\\\n")
        out.write("\\bottomrule\n\\end{tabular}\n")

    for k, nom in [(0, "gap1-12 (max)"), (1, "gapa-d (min)")]:
        sel = [l for l in lignes if (l[0].startswith("gap") and l[0][3:4].isdigit()) == (k == 0)]
        print(nom, len(sel), "instances, écart moyen", round(sum(l[6] for l in sel) / len(sel), 1), "%, temps max", round(max(l[5] for l in sel) * 1000, 3), "ms")
    print("écart moyen global", round(sum(l[6] for l in lignes) / len(lignes), 1), "%")


if __name__ == "__main__":
    main()
