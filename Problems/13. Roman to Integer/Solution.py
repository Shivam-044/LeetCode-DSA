class Solution(object):
    def romanToInt(self, s):
        """
        :type s: str
        :rtype: int
        """
        ro = {'I' : 1, 'V' : 5, 'X' : 10, 'L' : 50, 'C' : 100, 'D' : 500, 'M' : 1000}
        total = 0
        n = len(s)
        for i in range(n):
            if i + 1 < n and ro[s[i]] < ro[s[i+1]]:
                total -= ro[s[i]]
            else :
                total += ro[s[i]]
        return total