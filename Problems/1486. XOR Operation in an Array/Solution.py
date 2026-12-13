class Solution(object):
    def xorOperation(self, n, start):
        """
        :type n: int
        :type start: int
        :rtype: int
        """
        def xor_to(x):
            if x < 0:
                return 0
            mod = x % 4
            if mod == 0:
                return x
            if mod == 1:
                return 1
            if mod == 2:
                return x + 1
            return 0

        s = start >> 1
        e = start & n & 1
        res = xor_to(s - 1) ^ xor_to(s + n - 1)
        return (res << 1) | e
