class Solution {
public:
    int longestSubarray(vector<int>& nums) {
        int n = nums.size();
        if (n <= 2) return n;
        vector<int> pref(n, 1), suff(n, 1);
        int longestRun = 1;
        for (int i = 1; i < n; ++i) {
            if (nums[i - 1] <= nums[i]) {
                pref[i] = pref[i - 1] + 1;
                longestRun = max(longestRun, pref[i]);
            }
        }
        for (int i = n - 2; i >= 0; --i) {
            if (nums[i] <= nums[i + 1]) {
                suff[i] = suff[i + 1] + 1;
            }
        }
        int maxLen = min(n, longestRun + 1);
        for (int i = 1; i < n - 1; ++i) {
            if (nums[i - 1] <= nums[i + 1]) {
                maxLen = max(maxLen, pref[i - 1] + 1 + suff[i + 1]);
            }
        }
        return maxLen;
    }
};
