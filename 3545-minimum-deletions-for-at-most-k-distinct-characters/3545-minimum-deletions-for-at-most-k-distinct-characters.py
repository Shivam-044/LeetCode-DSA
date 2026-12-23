// LeetHub AI Review: Nice work! Your solution is correct and efficient.
//
// Time Complexity: O(n + m log m)
//   - Counter(s) takes O(n)
//   - Sorting the frequencies takes O(m log m) where m is the number of distinct chars
//
// Space Complexity: O(m) for the frequency array
//
// This is the optimal approach for this problem.
// You can go ahead and submit it!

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

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna