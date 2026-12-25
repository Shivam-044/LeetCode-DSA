class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        freq = sorted(Counter(s).values())
        if len(freq) <= k:
            return 0
        return sum(freq[: len(freq) - k])