import heapq


def bellman_ford_shortest_path(graph, source, sink):
    """
    Plus court chemin en coût dans le graphe résiduel.
    Accepte les coûts négatifs.
    Retourne :
    - dist
    - parent
    """
    n = graph.n
    dist = [float("inf")] * n
    parent = [None] * n
    dist[source] = 0

    for _ in range(n - 1):
        updated = False
        for u in range(n):
            if dist[u] == float("inf"):
                continue

            for i, edge in enumerate(graph.adj[u]):
                if edge.residual_capacity() > 0 and dist[u] + edge.cost < dist[edge.to]:
                    dist[edge.to] = dist[u] + edge.cost
                    parent[edge.to] = (u, i)
                    updated = True

        if not updated:
            break

    if dist[sink] == float("inf"):
        return None, None

    return dist, parent


def min_cost_flow_bellman_ford(graph, source, sink, required_flow):
    """
    Min cost flow par chemins augmentants successifs avec Bellman-Ford.
    Retourne :
    - flow_sent
    - total_cost
    """
    flow_sent = 0
    total_cost = 0

    while flow_sent < required_flow:
        dist, parent = bellman_ford_shortest_path(graph, source, sink)
        if parent is None:
            break

        path_flow = required_flow - flow_sent
        v = sink

        while v != source:
            u, edge_idx = parent[v]
            edge = graph.adj[u][edge_idx]
            path_flow = min(path_flow, edge.residual_capacity())
            v = u

        v = sink
        while v != source:
            u, edge_idx = parent[v]
            edge = graph.adj[u][edge_idx]
            reverse_edge = graph.adj[edge.to][edge.rev]

            edge.flow += path_flow
            reverse_edge.flow -= path_flow
            total_cost += path_flow * edge.cost

            v = u

        flow_sent += path_flow

    return flow_sent, total_cost


def dijkstra_with_potentials(graph, source, sink, potential):
    """
    Dijkstra sur les coûts réduits :
    reduced_cost(u,v) = cost(u,v) + potential[u] - potential[v]
    """
    n = graph.n
    dist = [float("inf")] * n
    parent = [None] * n
    dist[source] = 0

    pq = [(0, source)]

    while pq:
        current_dist, u = heapq.heappop(pq)

        if current_dist > dist[u]:
            continue

        for i, edge in enumerate(graph.adj[u]):
            if edge.residual_capacity() <= 0:
                continue

            reduced_cost = edge.cost + potential[u] - potential[edge.to]
            new_dist = dist[u] + reduced_cost

            if new_dist < dist[edge.to]:
                dist[edge.to] = new_dist
                parent[edge.to] = (u, i)
                heapq.heappush(pq, (new_dist, edge.to))

    if dist[sink] == float("inf"):
        return None, None

    return dist, parent


def min_cost_flow_dijkstra(graph, source, sink, required_flow):
    """
    Min cost flow avec Dijkstra + potentiels.
    Suppose qu'il n'y a pas de cycle négatif.
    Retourne :
    - flow_sent
    - total_cost
    """
    n = graph.n
    potential = [0] * n
    flow_sent = 0
    total_cost = 0

    while flow_sent < required_flow:
        dist, parent = dijkstra_with_potentials(graph, source, sink, potential)
        if parent is None:
            break

        for v in range(n):
            if dist[v] < float("inf"):
                potential[v] += dist[v]

        path_flow = required_flow - flow_sent
        v = sink

        while v != source:
            u, edge_idx = parent[v]
            edge = graph.adj[u][edge_idx]
            path_flow = min(path_flow, edge.residual_capacity())
            v = u

        v = sink
        while v != source:
            u, edge_idx = parent[v]
            edge = graph.adj[u][edge_idx]
            reverse_edge = graph.adj[edge.to][edge.rev]

            edge.flow += path_flow
            reverse_edge.flow -= path_flow
            total_cost += path_flow * edge.cost

            v = u

        flow_sent += path_flow

    return flow_sent, total_cost


def get_flows(graph):
    flows = []
    for u in range(graph.n):
        for edge in graph.adj[u]:
            if edge.capacity > 0:
                flows.append((u, edge.to, edge.flow, edge.capacity, edge.cost))
    return flows