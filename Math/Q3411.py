class Solution:
    def maxLength(self, nums: List[int]) -> int:
        n = len(nums)
        longest = 2

        for left in range(n):
            curr_prod = curr_gcd = curr_lcm = nums[left]
            for right in range(left + 1, n):
                val = nums[right]
                curr_prod *= val
                curr_gcd = math.gcd(curr_gcd, val)
                curr_lcm = math.lcm(curr_lcm, val)

                target = curr_gcd * curr_lcm
                if curr_prod > target:
                    break
                if curr_prod == target:
                    longest = max(longest, right - left + 1)

        return longest
