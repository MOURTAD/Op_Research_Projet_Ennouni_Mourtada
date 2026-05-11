from collections import deque


def bfs_find_path(graph, source, sink):
    """
    BFS dans le graphe résiduel pour trouver un chemin augmentant.
    Retourne parent si un chemin existe, sinon None.
    parent[v] = (u, edge_index)
    """
    parent = [None] * graph.n
    visited = [False] * graph.n
    queue = deque([source])
    visited[source] = True

    while queue:
        u = queue.popleft()

        for i, edge in enumerate(graph.adj[u]):
            if not visited[edge.to] and edge.residual_capacity() > 0:
                visited[edge.to] = True
                parent[edge.to] = (u, i)

                if edge.to == sink:
                    return parent

                queue.append(edge.to)

    return None


def ford_fulkerson(graph, source, sink):
    """
    Version Edmonds-Karp de Ford-Fulkerson (avec BFS).
    Retourne la valeur du flot maximum.
    """
    max_flow = 0

    while True:
        parent = bfs_find_path(graph, source, sink)
        if parent is None:
            break

        path_flow = float("inf")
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

            v = u

        max_flow += path_flow

    return max_flow


def find_min_cut(graph, source):
    """
    Après calcul du flot max, trouve une min cut.
    Retourne :
    - S : sommets atteignables depuis source dans le graphe résiduel
    - T : les autres
    - cut_edges : arêtes allant de S vers T
    """
    visited = [False] * graph.n
    queue = deque([source])
    visited[source] = True

    while queue:
        u = queue.popleft()
        for edge in graph.adj[u]:
            if not visited[edge.to] and edge.residual_capacity() > 0:
                visited[edge.to] = True
                queue.append(edge.to)

    S = [i for i in range(graph.n) if visited[i]]
    T = [i for i in range(graph.n) if not visited[i]]

    cut_edges = []
    for u in S:
        for edge in graph.adj[u]:
            if edge.to in T and edge.capacity > 0:
                cut_edges.append((u, edge.to, edge.capacity))

    return S, T, cut_edges


def get_flows(graph):
    """
    Retourne les flots sur les arêtes originales.
    """
    flows = []
    for u in range(graph.n):
        for edge in graph.adj[u]:
            if edge.capacity > 0:
                flows.append((u, edge.to, edge.flow, edge.capacity))
    return flows