class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        if strs == None or len(strs) == 0:
            return ""

        for i in range (len(strs[0])):
            ch = strs[0][i]
            for s in strs[1:]:
                if i == len(s) or s[i] != ch:
                    return strs[0][:i]
        return strs[0]