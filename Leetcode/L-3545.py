from collections import Counter

class Solution:
    def minDeletion(self, s, k):
        freq = Counter(s)
        arr = sorted(freq.values())

        if len(arr) <= k:
            return 0

        count = len(arr) - k

        return sum(arr[:count])
        
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        