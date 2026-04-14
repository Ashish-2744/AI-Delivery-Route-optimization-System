import math

class DeliveryGraph:
    """
    Graph representation for the Delivery Optimizer System.
    Uses an Adjacency List structure storing distance, time, and traffic metadata.
    """
    def __init__(self):
        # Format: {node: {neighbor: {'distance': float, 'time': float, 'traffic_multiplier': float}}}
        self.graph = {}
        # Format: {node: (x, y)}
        self.coordinates = {}
    
    def add_node(self, node, x, y):
        """Adds a location node with spatial coordinates."""
        if node not in self.graph:
            self.graph[node] = {}
        self.coordinates[node] = (x, y)
        
    def add_edge(self, u, v, distance, time):
        """Adds a bi-directional road/path between two nodes."""
        if u not in self.graph:
            self.graph[u] = {}
        if v not in self.graph:
            self.graph[v] = {}
            
        self.graph[u][v] = {'distance': float(distance), 'time': float(time), 'traffic_multiplier': 1.0}
        self.graph[v][u] = {'distance': float(distance), 'time': float(time), 'traffic_multiplier': 1.0}
        
    def set_traffic_multiplier(self, u, v, multiplier):
        """Updates traffic conditions for a specific edge (simulated congestion)."""
        if u in self.graph and v in self.graph[u]:
            self.graph[u][v]['traffic_multiplier'] = float(multiplier)
        if v in self.graph and u in self.graph[v]:
            self.graph[v][u]['traffic_multiplier'] = float(multiplier)

    def reset_traffic(self):
        """Resets all traffic conditions to normal (1.0)."""
        for u in self.graph:
            for v in self.graph[u]:
                self.graph[u][v]['traffic_multiplier'] = 1.0

    def get_effective_weight(self, u, v, weight_type='distance'):
        """
        Calculates effective weight considering traffic multiplier.
        If traffic is heavy, effective distance/time increases dynamically.
        """
        edge = self.graph[u][v]
        return edge[weight_type] * edge['traffic_multiplier']
        
    def get_heuristic(self, u, v, weight_type='distance'):
        """
        Euclidean distance heuristic for A* algorithm based on node coordinates.
        This provides an intelligent estimate of remaining distance.
        """
        if u not in self.coordinates or v not in self.coordinates:
            return 0
        x1, y1 = self.coordinates[u]
        x2, y2 = self.coordinates[v]
        euclidean = math.sqrt((x1 - x2)**2 + (y1 - y2)**2)
        
        # If calculating time, approximate time using average speed (distance / time ratio)
        if weight_type == 'time':
            # rough estimate: 1 unit of distance = 1 unit of time for simplicity in heuristic
            return euclidean * 0.5 
            
        return euclidean

    def get_neighbors(self, node):
        """Returns all neighbors of a given node."""
        return self.graph.get(node, {})
