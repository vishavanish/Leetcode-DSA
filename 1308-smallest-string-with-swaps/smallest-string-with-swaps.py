from collections import defaultdict
from typing import List

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        def find_root(node: int) -> int:
            if parent[node] != node:
                parent[node] = find_root(parent[node])
            return parent[node]
      
        n = len(s)
        # Initialize parent array where each node is its own parent
        parent = list(range(n))
      
        # Union operation: connect all indices that can be swapped
        for index_a, index_b in pairs:
            # Union by connecting roots of both indices
            parent[find_root(index_a)] = find_root(index_b)
      
        component_chars = defaultdict(list)
        for index, char in enumerate(s):
            root = find_root(index)
            component_chars[root].append(char)
      
        for root in component_chars.keys():
            component_chars[root].sort(reverse=True)
      
        # Build result by taking smallest available character from each component
        result = []
        for index in range(n):
            root = find_root(index)
            result.append(component_chars[root].pop())
      
        return "".join(result)
