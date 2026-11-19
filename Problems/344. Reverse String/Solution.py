class Solution(object):
    def reverseString(self, s):
        """
        :type s: List[str]
        :rtype: None Do not return anything, modify s in-place instead.
        """
        # s[:] = s[::-1]  Direct Solution Can be this too, without return 
        l, r = 0, len(s)-1
        while(l<r):
            s[l], s[r] = s[r], s[l]
            l+=1
            r-=1
        # return s