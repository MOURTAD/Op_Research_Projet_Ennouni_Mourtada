class Edge:
    def __init__(self, to, capacity, cost=0, rev=0):
        self.to = to
        self.capacity = capacity
        self.cost = cost
        self.flow = 0
        self.rev = rev

    def residual_capacity(self):
        return self.capacity - self.flow

    def __repr__(self):
        return (
            f"Edge(to={self.to}, cap={self.capacity}, "
            f"flow={self.flow}, cost={self.cost}, rev={self.rev})"
        )


class Graph:
    def __init__(self, n):
        self.n = n
        self.adj = [[] for _ in range(n)]

    def add_edge(self, u, v, capacity, cost=0):
        """
        Ajoute une arête directe et une arête inverse dans le graphe résiduel.
        """
        forward = Edge(to=v, capacity=capacity, cost=cost, rev=len(self.adj[v]))
        backward = Edge(to=u, capacity=0, cost=-cost, rev=len(self.adj[u]))

        self.adj[u].append(forward)
        self.adj[v].append(backward)

    def get_edges(self):
        """
        Retourne uniquement les arêtes originales (pas les arêtes inverses de capacité 0 au départ).
        """
        edges = []
        for u in range(self.n):
            for edge in self.adj[u]:
                if edge.capacity > 0:
                    edges.append((u, edge))
        return edges

    def print_graph(self):
        for u in range(self.n):
            print(f"{u}:")
            for edge in self.adj[u]:
                print(f"   -> {edge}")