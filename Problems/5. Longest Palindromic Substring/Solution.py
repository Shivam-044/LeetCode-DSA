class Solution(object):
    def longestPalindrome(self, s):
        """
        :type s: str
        :rtype: str
        """
        if not s or len(s) < 1:
            return ""
        
        start, end = 0, 0
        
        # Helper function to expand outwards from a given center
        def expand_around_center(left, right):
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
            # Return the length of the palindrome found
            return right - left - 1

        for i in range(len(s)):
            # Case 1: Odd-length palindromes (e.g., "aba", center is s[i])
            len1 = expand_around_center(i, i)
            
            # Case 2: Even-length palindromes (e.g., "abba", center is between s[i] and s[i+1])
            len2 = expand_around_center(i, i + 1)
            
            # Take the longer of the two expansions
            max_len = max(len1, len2)
            
            # If we found a palindrome longer than our previous best, update pointers
            if max_len > (end - start):
                # Calculate the new start and end bounds based on the center i
                start = i - (max_len - 1) // 2
                end = i + max_len // 2
                
        return s[start:end + 1]

        