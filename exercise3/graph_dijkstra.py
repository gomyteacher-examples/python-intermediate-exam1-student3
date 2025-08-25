"""
Exercise 3: Graph Algorithm with Advanced Python Features
Implementation of Dijkstra's shortest path algorithm using advanced Python features.
"""

import heapq
from collections import defaultdict
from typing import Dict, List, Tuple, Optional, Any, Union
import math


class Graph:
    """
    Graph class implementing Dijkstra's shortest path algorithm with advanced Python features.
    
    This class supports weighted directed graphs and provides methods for finding
    shortest paths between vertices using Dijkstra's algorithm.
    """
    
    def __init__(self):
        """Initialize an empty graph."""
        self._adjacency_list: Dict[str, List[Tuple[str, float]]] = defaultdict(list)
        self._vertices: set = set()
    
    @property
    def vertices(self) -> set:
        """Get all vertices in the graph."""
        return self._vertices.copy()
    
    @property
    def edge_count(self) -> int:
        """Get the total number of edges in the graph."""
        return sum(len(neighbors) for neighbors in self._adjacency_list.values())
    
    @vertices.setter
    def vertices(self, value: set):
        """Set vertices with validation."""
        if not isinstance(value, set):
            raise TypeError("Vertices must be a set")
        self._vertices = value
    
    def add_edge(self, source: str, destination: str, weight: float) -> 'Graph':
        """
        Add a weighted edge to the graph with method chaining support.
        
        Args:
            source (str): Source vertex
            destination (str): Destination vertex  
            weight (float): Edge weight
            
        Returns:
            Graph: Self for method chaining
            
        Raises:
            ValueError: If weight is negative
            TypeError: If vertices are not strings
        """
        if not isinstance(source, str) or not isinstance(destination, str):
            raise TypeError("Vertices must be strings")
        
        if weight < 0:
            raise ValueError("Edge weights cannot be negative for Dijkstra's algorithm")

        # Handle self-loops
        self._adjacency_list[source].append((destination, weight))
        self._vertices.add(source)
        self._vertices.add(destination)
        
        return self  # Enable method chaining
    
    @classmethod
    def from_adjacency_list(cls, adj_list: Dict[str, List[Tuple[str, float]]]) -> 'Graph':
        """
        Create a graph from an adjacency list representation.
        
        Args:
            adj_list (Dict[str, List[Tuple[str, float]]]): Adjacency list representation
            
        Returns:
            Graph: New graph instance
            
        Example:
            >>> g = Graph.from_adjacency_list({
            ...     'A': [('B', 4), ('C', 2)],
            ...     'B': [('C', 1), ('D', 5)]
            ... })
        """
        graph = cls()
        for source, neighbors in adj_list.items():
            for destination, weight in neighbors:
                graph.add_edge(source, destination, weight)
        return graph
    
    def dijkstra(self, start: str, end: str) -> Tuple[float, List[str]]:
        """
        Find shortest path between two vertices using Dijkstra's algorithm.
        
        Args:
            start (str): Starting vertex
            end (str): Ending vertex
            
        Returns:
            Tuple[float, List[str]]: (shortest_distance, path)
            Returns (float('inf'), []) if no path exists
            
        Raises:
            ValueError: If start or end vertex not in graph
            
        Time Complexity: O((V + E) log V) where V is vertices and E is edges
        Space Complexity: O(V)
        """
        if start not in self._vertices:
            raise ValueError(f"Start vertex '{start}' not found in graph")
        if end not in self._vertices:
            raise ValueError(f"End vertex '{end}' not found in graph")
        
        # Initialize distances and previous vertices for path reconstruction
        distances = {vertex: float('inf') for vertex in self._vertices}
        previous = {vertex: None for vertex in self._vertices}
        distances[start] = 0
        
        # Priority queue: (distance, vertex)
        priority_queue = [(0, start)]
        visited = set()
        
        while priority_queue:
            current_distance, current_vertex = heapq.heappop(priority_queue)
            
            # Skip if we've already processed this vertex
            if current_vertex in visited:
                continue
            
            visited.add(current_vertex)
            
            # Early termination if we reached the destination
            if current_vertex == end:
                break
            
            # Check neighbors
            for neighbor, weight in self._adjacency_list[current_vertex]:
                if neighbor not in visited:
                    new_distance = current_distance + weight
                    
                    if new_distance < distances[neighbor]:
                        distances[neighbor] = new_distance
                        previous[neighbor] = current_vertex
                        heapq.heappush(priority_queue, (new_distance, neighbor))
        
        # Reconstruct path
        path = self._reconstruct_path(previous, start, end)
        
        return distances[end], path
    
    def _reconstruct_path(self, previous: Dict[str, Optional[str]], 
                         start: str, end: str) -> List[str]:
        """
        Reconstruct the shortest path from start to end vertex.
        
        Args:
            previous (Dict[str, Optional[str]]): Previous vertex mapping
            start (str): Starting vertex
            end (str): Ending vertex
            
        Returns:
            List[str]: Path from start to end, empty list if no path
        """
        path = []
        current = end
        
        # Trace back from end to start
        while current is not None:
            path.append(current)
            current = previous[current]
        
        # Reverse to get path from start to end
        path.reverse()
        
        # Check if path is valid (first vertex should be start)
        if path and path[0] == start:
            return path
        else:
            return []  # No path exists
    
    def __str__(self) -> str:
        """String representation showing graph statistics."""
        vertex_count = len(self._vertices)
        edge_count = self.edge_count
        
        return (f"Graph(vertices={vertex_count}, edges={edge_count}, "
               f"avg_degree={edge_count/vertex_count if vertex_count > 0 else 0:.2f})")
    
    def __repr__(self) -> str:
        """Developer representation of the graph."""
        return f"Graph(adjacency_list={dict(self._adjacency_list)})"


def run_tests():
    """Unit tests to verify the algorithm works correctly."""
    
    # Test 1: Basic functionality
    print("=== Test 1: Basic Graph Operations ===")
    g = Graph.from_adjacency_list({
        'A': [('B', 4), ('C', 2)],
        'B': [('C', 1), ('D', 5)],
        'C': [('D', 8), ('E', 10)],
        'D': [('E', 2)]
    })
    
    print(f"Graph: {g}")
    distance, path = g.dijkstra('A', 'E')
    print(f"Shortest distance from A to E: {distance}")
    print(f"Path: {' -> '.join(path)}")
    
    # Expected: distance = 11, path = ['A', 'C', 'D', 'E'] (not ['A', 'B', 'C', 'D', 'E'])
    assert distance == 11, f"Expected distance 11, got {distance}"
    assert path == ['A', 'C', 'D', 'E'], f"Expected path ['A', 'C', 'D', 'E'], got {path}"
    
    # Test 2: Method chaining
    print("\n=== Test 2: Method Chaining ===")
    g2 = Graph().add_edge('X', 'Y', 3).add_edge('Y', 'Z', 2).add_edge('X', 'Z', 10)
    distance, path = g2.dijkstra('X', 'Z')
    print(f"Distance X to Z: {distance}, Path: {path}")
    assert distance == 5, f"Expected distance 5, got {distance}"
    
    # Test 3: Disconnected graph
    print("\n=== Test 3: Disconnected Graph ===")
    g3 = Graph.from_adjacency_list({
        'A': [('B', 1)],
        'C': [('D', 1)]
    })
    distance, path = g3.dijkstra('A', 'D')
    print(f"Distance A to D (disconnected): {distance}, Path: {path}")
    assert distance == float('inf'), "Should be infinity for disconnected vertices"
    assert path == [], "Path should be empty for disconnected vertices"
    
    # Test 4: Error handling
    print("\n=== Test 4: Error Handling ===")
    try:
        g.dijkstra('A', 'Z')  # Z doesn't exist
        assert False, "Should raise ValueError"
    except ValueError as e:
        print(f"Correctly caught error: {e}")
    
    print("\nAll tests passed! ✓")


if __name__ == "__main__":
    # Demonstrate the main example from the problem
    print("=== Main Example ===")
    g = Graph.from_adjacency_list({
        'A': [('B', 4), ('C', 2)],
        'B': [('C', 1), ('D', 5)],
        'C': [('D', 8), ('E', 10)],
        'D': [('E', 2)]
    })

    distance, path = g.dijkstra('A', 'E')
    print(f"Shortest distance: {distance}, Path: {' -> '.join(path)}")
    
    # Run comprehensive tests
    print("\n" + "="*50)
    run_tests()
