import heapq

def dijkstra(graph, start, end, weight_type='distance'):
    """
    Dijkstra's Algorithm to find the shortest path from start to end.
    Time Complexity: O((V + E) log V) where V is vertices, E is edges.
    """
    if start not in graph.graph or end not in graph.graph:
        return None, float('inf')
        
    distances = {node: float('inf') for node in graph.graph}
    distances[start] = 0
    previous_nodes = {node: None for node in graph.graph}
    
    # Priority queue: (cumulative_weight, current_node)
    pq = [(0, start)]
    
    while pq:
        current_weight, current_node = heapq.heappop(pq)
        
        if current_node == end:
            break
            
        if current_weight > distances[current_node]:
            continue
            
        for neighbor in graph.get_neighbors(current_node):
            edge_weight = graph.get_effective_weight(current_node, neighbor, weight_type)
            new_weight = current_weight + edge_weight
            
            if new_weight < distances[neighbor]:
                distances[neighbor] = new_weight
                previous_nodes[neighbor] = current_node
                heapq.heappush(pq, (new_weight, neighbor))
                
    # Reconstruct path
    path = []
    curr = end
    while curr is not None:
        path.append(curr)
        curr = previous_nodes[curr]
    path.reverse()
    
    if len(path) > 0 and path[0] == start:
        return path, distances[end]
    return None, float('inf')


def a_star(graph, start, end, weight_type='distance'):
    """
    A* Algorithm for finding shortest path. Uses heuristic for intelligent routing.
    Time Complexity: O(E) in best case (good heuristic), O((V + E) log V) in worst case.
    """
    if start not in graph.graph or end not in graph.graph:
        return None, float('inf')
        
    g_scores = {node: float('inf') for node in graph.graph}
    g_scores[start] = 0
    
    f_scores = {node: float('inf') for node in graph.graph}
    f_scores[start] = graph.get_heuristic(start, end, weight_type)
    
    previous_nodes = {node: None for node in graph.graph}
    
    # Priority queue: (f_score, current_node)
    pq = [(f_scores[start], start)]
    
    while pq:
        current_f, current_node = heapq.heappop(pq)
        
        if current_node == end:
            break
            
        for neighbor in graph.get_neighbors(current_node):
            edge_weight = graph.get_effective_weight(current_node, neighbor, weight_type)
            tentative_g_score = g_scores[current_node] + edge_weight
            
            if tentative_g_score < g_scores[neighbor]:
                previous_nodes[neighbor] = current_node
                g_scores[neighbor] = tentative_g_score
                f_scores[neighbor] = tentative_g_score + graph.get_heuristic(neighbor, end, weight_type)
                heapq.heappush(pq, (f_scores[neighbor], neighbor))
                
    # Reconstruct path
    path = []
    curr = end
    while curr is not None:
        path.append(curr)
        curr = previous_nodes[curr]
    path.reverse()
    
    if len(path) > 0 and path[0] == start:
        return path, g_scores[end]
    return None, float('inf')


def tsp_greedy(graph, start, delivery_nodes, weight_type='distance'):
    """
    Travelling Salesman Problem (Greedy approach - Nearest Neighbor).
    Finds a route to visit all delivery_nodes starting from 'start', returning to 'start'.
    Time Complexity: O(N * (V+E)logV) where N is number of delivery nodes.
    """
    unvisited = set(delivery_nodes)
    if start in unvisited:
        unvisited.remove(start)
        
    current_node = start
    total_cost = 0
    full_path = [start]
    
    while unvisited:
        best_next = None
        best_cost = float('inf')
        best_path = []
        
        # Find closest unvisited delivery node using A*
        for candidate in unvisited:
            p, cost = a_star(graph, current_node, candidate, weight_type)
            if cost < best_cost:
                best_cost = cost
                best_next = candidate
                best_path = p
                
        if best_next is None:
            break # Unreachable nodes exist
            
        # Append path
        full_path.extend(best_path[1:])
        total_cost += best_cost
        current_node = best_next
        unvisited.remove(best_next)
        
    # Complete the cycle back to start
    return_path, return_cost = a_star(graph, current_node, start, weight_type)
    if return_path is not None:
        if len(return_path) > 1:
            full_path.extend(return_path[1:])
        total_cost += return_cost
        
    return full_path, total_cost
