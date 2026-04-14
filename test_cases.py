from graph import DeliveryGraph
from optimizer import RouteOptimizer
from ui import build_sample_graph

def run_tests():
    print("=== Pan-India Route Optimizer Test Cases ===\n")
    
    # 1. Setup Graph
    graph = build_sample_graph()
    optimizer = RouteOptimizer(graph)
    print(f"[1] Graph Built Successfully with {len(graph.graph)} Hubs.")
    
    # 2. Test Dijkstra (Delhi -> Bengaluru)
    print("\n[2] Testing Dijkstra Algorithm (Delhi -> Bengaluru)...")
    path_dij, cost_dij = optimizer.optimize_single_route('Delhi', 'Bengaluru', algorithm='Dijkstra', weight_type='distance')
    print(f"Optimal Path: {' -> '.join(path_dij)}")
    print(f"Total Distance: {cost_dij:.2f}")

    # 3. Test A* (Delhi -> Bengaluru)
    print("\n[3] Testing A* Algorithm (Delhi -> Bengaluru)...")
    path_a, cost_a = optimizer.optimize_single_route('Delhi', 'Bengaluru', algorithm='A*', weight_type='distance')
    print(f"Optimal Path: {' -> '.join(path_a)}")
    print(f"Total Distance: {cost_a:.2f}")
    assert path_dij == path_a, "Dijkstra and A* should find identically optimal paths on this static graph."
    
    # 4. Test Traffic Influence
    print("\n[4] Testing Traffic Alteration (increasing weight on Delhi - Mumbai)...")
    optimizer.simulate_traffic('Delhi', 'Mumbai', multiplier=5.0)
    path_a_traffic, cost_a_traffic = optimizer.optimize_single_route('Delhi', 'Bengaluru', algorithm='A*', weight_type='distance')
    print(f"New Path (avoiding congestion): {' -> '.join(path_a_traffic)}")
    print(f"Total Distance: {cost_a_traffic:.2f}")
    optimizer.reset_traffic()

    # 5. Test TSP
    print("\n[5] Testing Travelling Salesman Problem (TSP) routing...")
    deliveries = ['Jaipur', 'Mumbai', 'Chennai']
    print(f"Start Node: Delhi, Deliveries Required: {deliveries}")
    path_tsp, cost_tsp = optimizer.optimize_multi_delivery('Delhi', deliveries, weight_type='distance')
    print(f"TSP Route Found: {' -> '.join(path_tsp)}")
    print(f"Total Circuit Distance: {cost_tsp:.2f}")

if __name__ == "__main__":
    run_tests()
