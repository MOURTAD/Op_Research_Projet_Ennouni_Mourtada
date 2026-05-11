def detect_negative_cycle(graph):
    """
    Détecte s'il existe un cycle négatif dans le graphe
    en utilisant Bellman-Ford avec super-source implicite.
    Retourne True si cycle négatif, sinon False.
    """
    n = graph.n
    dist = [0] * n

    for _ in range(n - 1):
        updated = False
        for u in range(n):
            for edge in graph.adj[u]:
                if edge.residual_capacity() > 0:
                    if dist[u] + edge.cost < dist[edge.to]:
                        dist[edge.to] = dist[u] + edge.cost
                        updated = True
        if not updated:
            break

    for u in range(n):
        for edge in graph.adj[u]:
            if edge.residual_capacity() > 0:
                if dist[u] + edge.cost < dist[edge.to]:
                    return True

    return False