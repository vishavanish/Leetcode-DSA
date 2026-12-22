from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        char_frequencies = Counter(s)
      
        sorted_frequencies = sorted(char_frequencies.values())
      
        min_deletions = sum(sorted_frequencies[:-k] if k > 0 else sorted_frequencies)
      
        return min_deletions