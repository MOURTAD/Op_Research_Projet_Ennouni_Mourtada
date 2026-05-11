from graph import Graph
from max_flow import ford_fulkerson, find_min_cut, get_flows as get_max_flows
from min_cost_flow import (
    min_cost_flow_bellman_ford,
    min_cost_flow_dijkstra,
    get_flows as get_min_cost_flows
)
from negative_cycle import detect_negative_cycle
from utils import print_flows_max_flow, print_flows_min_cost, print_min_cut


def test_max_flow():
    print("\n==============================")
    print("TEST FORD-FULKERSON / MAX FLOW")
    print("==============================")

    g = Graph(6)

    g.add_edge(0, 1, 16)
    g.add_edge(0, 2, 13)
    g.add_edge(1, 2, 10)
    g.add_edge(2, 1, 4)
    g.add_edge(1, 3, 12)
    g.add_edge(3, 2, 9)
    g.add_edge(2, 4, 14)
    g.add_edge(4, 3, 7)
    g.add_edge(3, 5, 20)
    g.add_edge(4, 5, 4)

    max_flow = ford_fulkerson(g, 0, 5)
    print("Valeur du flot maximum =", max_flow)

    flows = get_max_flows(g)
    print_flows_max_flow(flows)

    S, T, cut_edges = find_min_cut(g, 0)
    print_min_cut(S, T, cut_edges)


def test_min_cost_flow_bellman():
    print("\n===========================================")
    print("TEST MIN COST FLOW - BELLMAN FORD")
    print("===========================================")

    g = Graph(4)

    g.add_edge(0, 1, 3, 1)
    g.add_edge(0, 2, 2, 2)
    g.add_edge(1, 2, 2, 1)
    g.add_edge(1, 3, 2, 3)
    g.add_edge(2, 3, 4, 1)

    required_flow = 4
    flow_sent, total_cost = min_cost_flow_bellman_ford(g, 0, 3, required_flow)

    print("Flot envoyé =", flow_sent)
    print("Coût total minimal =", total_cost)

    flows = get_min_cost_flows(g)
    print_flows_min_cost(flows)


def test_min_cost_flow_dijkstra():
    print("\n===========================================")
    print("TEST MIN COST FLOW - DIJKSTRA + POTENTIELS")
    print("===========================================")

    g = Graph(4)

    g.add_edge(0, 1, 3, 1)
    g.add_edge(0, 2, 2, 2)
    g.add_edge(1, 2, 2, 1)
    g.add_edge(1, 3, 2, 3)
    g.add_edge(2, 3, 4, 1)

    required_flow = 4
    flow_sent, total_cost = min_cost_flow_dijkstra(g, 0, 3, required_flow)

    print("Flot envoyé =", flow_sent)
    print("Coût total minimal =", total_cost)

    flows = get_min_cost_flows(g)
    print_flows_min_cost(flows)


def test_negative_cycle():
    print("\n===========================================")
    print("TEST DETECTION DE CYCLE NEGATIF")
    print("===========================================")

    g = Graph(3)

    g.add_edge(0, 1, 5, 1)
    g.add_edge(1, 2, 5, -3)
    g.add_edge(2, 0, 5, 1)

    has_negative_cycle = detect_negative_cycle(g)
    print("Cycle négatif détecté ?" , has_negative_cycle)


if __name__ == "__main__":
    test_max_flow()
    test_min_cost_flow_bellman()
    test_min_cost_flow_dijkstra()
    test_negative_cycle()