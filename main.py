from tests import (
    test_max_flow,
    test_min_cost_flow_bellman,
    test_min_cost_flow_dijkstra,
    test_negative_cycle
)


def main():
    while True:
        print("\n========== MENU ==========")
        print("1. Tester Ford-Fulkerson / Max Flow")
        print("2. Tester Min Cost Flow (Bellman-Ford)")
        print("3. Tester Min Cost Flow (Dijkstra + potentiels)")
        print("4. Tester détection de cycle négatif")
        print("5. Quitter")

        choice = input("Votre choix : ")

        if choice == "1":
            test_max_flow()
        elif choice == "2":
            test_min_cost_flow_bellman()
        elif choice == "3":
            test_min_cost_flow_dijkstra()
        elif choice == "4":
            test_negative_cycle()
        elif choice == "5":
            print("Fin du programme.")
            break
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()