from typing import List, Set
from collections import defaultdict

class IndirectConnectionPeople:
    def __init__(self, graph: List[List[List[str]]]) -> None:
        """This function initializes the graph with the given direct connections."""
        self.graph = defaultdict(list)
        for pair in graph:
            self.graph[' '.join(pair[0])].append(' '.join(pair[1]))
            self.graph[' '.join(pair[1])].append(' '.join(pair[0]))
            

    def _find_path_recursive(self, start : str, end : str, visited : Set[str], max_distance : int, depth : int, exact_distance : bool =False) -> bool:
        """Recursively searches for a path between two nodes in the graph within a specified distance, 
        with parameters for start/end nodes, visited nodes, max/exact distance, and current depth. 
        If exact_distance is True, the path must be exactly max_distance long.
        Returns True if a valid path exists within the given constraints, False otherwise."""
        
        if start == end: # base case, found a path.
            if exact_distance and depth == max_distance: # when exact_distance is True, check if the depth is equal to max_distance.
                return True
            elif not exact_distance: # when exact_distance is False, it means we can have a path with less than or equal to max_distance.
                return True
            return False
        if depth > max_distance: # depth is greater than max_distance.
            return False
        
        visited.add(start)
        for neighbor in self.graph[start]: # recursive case, goes through all direct connections, and checks for their neighbors.
            if neighbor not in visited: # if neighbor is already visited, we know it's not a valid path.
                if self._find_path_recursive(neighbor, end, visited, max_distance, depth + 1, exact_distance):
                    return True
        visited.remove(start)  # backtrack if no valid path found.
        return False

    def indirect_connections(self, pairs : List[str], max_distance : int, exact_distance : bool =False) -> List[List[object]]:
        """This function goes through all requested pairs of people and checks if there is an indirect connection between them using the recursive function.
        If exact_distance is True, the path must be exactly max_distance long."""
        results = []
        for pair in pairs:
            start, end = sorted(pair)  # alphabetical order to avoid duplicates.
            is_connected = self._find_path_recursive(start, end, set(), max_distance, 0 ,exact_distance)
            results.append([start, end, is_connected]) # append the result to the results list.
        results.sort() 
        return results
    