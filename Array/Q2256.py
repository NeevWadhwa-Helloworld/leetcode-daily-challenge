class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n=len(nums)
        total =sum(nums)
        left=0
        best=inf 
        ans = 0
        for i, x in enumerate(nums):
            left += x
            diff = abs(left // (i + 1) - (total - left) // max(n - i - 1, 1))
            if diff < best:
                best, ans = diff, i
        return ans
