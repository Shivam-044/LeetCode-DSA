class Solution(object):
    def maximumProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums.sort()
        n = len(nums)
        opt_1 = nums[n-1] * nums[n-2] * nums[n-3]
        opt_2 = nums[0] * nums[1] * nums[n-1]
        return max(opt_1,opt_2)