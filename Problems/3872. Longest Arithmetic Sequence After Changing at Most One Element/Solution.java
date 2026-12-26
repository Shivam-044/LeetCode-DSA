class Solution {
    public int longestArithmetic(int[] nums) {
        int n = nums.length;
        int[] pre = new int[n];
        int[] suf = new int[n];
        pre[0] = 1;
        suf[n - 1] = 1;

        for (int i = 1; i < n; i++) {
            if (i >= 2 && nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]) {
                pre[i] = pre[i - 1] + 1;
            } else {
                pre[i] = 2;
            }
        }

        for (int i = n - 2; i >= 0; i--) {
            if (i + 2 < n && nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]) {
                suf[i] = suf[i + 1] + 1;
            } else {
                suf[i] = 2;
            }
        }

        int best = Math.max(suf[1] + 1, pre[n - 2] + 1);
        for (int i = 1; i < n - 1; i++) {
            best = Math.max(best, Math.max(pre[i - 1] + 1, suf[i + 1] + 1));
            int gap = nums[i + 1] - nums[i - 1];
            if (gap % 2 == 0) {
                int step = gap / 2;
                int merged = 3;
                if (i >= 2 && nums[i - 1] - nums[i - 2] == step) {
                    merged += pre[i - 1] - 1;
                }
                if (i + 2 < n && nums[i + 2] - nums[i + 1] == step) {
                    merged += suf[i + 1] - 1;
                }
                best = Math.max(best, merged);
            }
        }
        return best;
    }
}
