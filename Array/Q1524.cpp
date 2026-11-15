class Solution {
public:
    int numOfSubarrays(vector<int>& arr) {
        long count = 0;
        int sum = 0;
        int odd_count = 0;
        int even_count = 1;
        int MOD = 1e9 + 7;

        for (int x : arr) {
            sum += x;
            if (sum % 2 != 0) {
                count = (count + even_count) % MOD;
                odd_count++;
            } else {
                count = (count + odd_count) % MOD;
                even_count++;
            }
        }
        return count;
    }
};
