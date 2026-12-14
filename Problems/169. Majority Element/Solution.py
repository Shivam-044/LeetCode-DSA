class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        # e = nums[0]
        c = 0
        for num in nums:
            if c == 0:
                e = num
            if(num == e):
                c += 1
            else:
                c -= 1
        return e