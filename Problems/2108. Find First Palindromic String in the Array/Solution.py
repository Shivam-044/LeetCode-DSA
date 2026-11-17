class Solution(object):
    def firstPalindrome(self, words):
        """
        :type words: List[str]
        :rtype: str
        """
        for word in words:
            l, r = 0, len(word)-1
            is_pal = True
            while(l < r):
                if word[l] != word[r]:
                    is_pal = False
                    break
                l += 1
                r -= 1
            if is_pal:
                return word
        return ""