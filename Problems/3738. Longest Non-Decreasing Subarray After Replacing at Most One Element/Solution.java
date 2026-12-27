class Solution {
    public int longestSubarray(int[] nums) {
        int  n = nums.length;
        int[] pref = new int[n], suff = new int[n];
        for(int i = 0; i < n; i++) pref[i] = (i > 0 && nums[i] >= nums[i - 1]) ? pref[i - 1] + 1:1;
        for(int i = n -1; i >= 0; i--) suff[i] = (i + 1 < n && nums[i] <= nums[i + 1]) ? suff[i + 1] + 1:1;
        int res = 1;
        for(int i = 0; i < n; i++){
            int l = (i > 0) ? pref[i - 1] : 0, r = (i + 1 < n) ? suff[i + 1] : 0;
            res = Math.max(res,(i > 0 && i + 1 < n && nums[i -1] <= nums[i + 1]) ? l + r + 1 :Math.max(l, r) + 1);
        }
        return res;
    }
}