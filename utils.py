def print_flows_max_flow(flows):
    print("\n=== FLOTS SUR LES ARÊTES ===")
    for u, v, flow, capacity in flows:
        print(f"{u} -> {v} : {flow}/{capacity}")


def print_flows_min_cost(flows):
    print("\n=== FLOTS SUR LES ARÊTES ===")
    for u, v, flow, capacity, cost in flows:
        print(f"{u} -> {v} : {flow}/{capacity} | coût = {cost}")


def print_min_cut(S, T, cut_edges):
    print("\n=== MIN CUT ===")
    print("S =", S)
    print("T =", T)
    print("Arêtes de la coupe :")
    for u, v, cap in cut_edges:
        print(f"{u} -> {v} (capacité {cap})")