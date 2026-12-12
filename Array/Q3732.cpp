class Solution {
public:
    long long maxProduct(vector<int>& nums) {
        constexpr long long MAX_VAL = 100'000;
        long long largest = 0, secondLargest = 0;
        for (long long num : nums) {
            long long absVal = std::abs(num);
            if (absVal > secondLargest) {
                secondLargest = absVal;
                if (secondLargest > largest) {
                    std::swap(largest, secondLargest);
                }
            }
        }
        return largest * secondLargest * MAX_VAL;
    }
};
