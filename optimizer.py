from algorithms import dijkstra, a_star, tsp_greedy

class RouteOptimizer:
    """
    Coordinates between the graph algorithms and the map metadata.
    Handles high-level operations like simulating traffic and calculating route metrics.
    """
    def __init__(self, graph):
        self.graph = graph
        
    def optimize_single_route(self, start, end, algorithm='A*', weight_type='distance'):
        """Optimizes route between two nodes using Dijkstra or A*."""
        if algorithm == 'Dijkstra':
            path, cost = dijkstra(self.graph, start, end, weight_type)
        else:
            path, cost = a_star(self.graph, start, end, weight_type)
            
        return path, cost
        
    def optimize_multi_delivery(self, start, deliveries, weight_type='distance'):
        """
        Solves TSP for multiple deliveries.
        Returns the optimal order of deliveries and the full path.
        """
        path, cost = tsp_greedy(self.graph, start, deliveries, weight_type)
        return path, cost
        
    def simulate_traffic(self, u, v, multiplier):
        """Increase traffic on an edge dynamically to simulate congestion."""
        self.graph.set_traffic_multiplier(u, v, multiplier)
        
    def reset_traffic(self):
        """Resets all simulated traffic settings."""
        self.graph.reset_traffic()

    def get_route_metrics(self, path):
        """Calculates distance, time, and estimated monetary cost for a given path."""
        if not path or len(path) < 2:
            return 0.0, 0.0, 0.0
            
        total_distance = 0.0
        total_time = 0.0
        
        for i in range(len(path) - 1):
            u, v = path[i], path[i+1]
            total_distance += self.graph.get_effective_weight(u, v, 'distance')
            total_time += self.graph.get_effective_weight(u, v, 'time')
            
        # Arbitrary cost function: $2 base + $0.5 per km + $0.2 per minute
        total_cost = 2.0 + (0.5 * total_distance) + (0.2 * total_time)
        return total_distance, total_time, total_cost
