class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        m_c = 0
        c_c = 0
        for num in nums:
            if num == 1:
                c_c +=1
                if (c_c > m_c):
                    m_c = c_c
            else:
                c_c = 0
        return m_c