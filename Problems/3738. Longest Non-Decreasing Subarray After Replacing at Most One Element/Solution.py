class Solution(object):
    def longestSubarray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        pref = [1] * n
        suff = [1] * n

        for idx in range(1, n):
            if nums[idx] >= nums[idx - 1]:
                pref[idx] = pref[idx - 1] + 1

        for idx in range(n - 2, -1, -1):
            if nums[idx] <= nums[idx + 1]:
                suff[idx] = suff[idx + 1] + 1

        best = max(pref)
        for idx in range(n):
            l_run = pref[idx - 1] if idx > 0 else 0
            r_run = suff[idx + 1] if idx + 1 < n else 0
            if 0 < idx < n - 1 and nums[idx - 1] > nums[idx + 1]:
                best = max(best, l_run + 1, r_run + 1)
            else:
                best = max(best, l_run + r_run + 1)

        return best