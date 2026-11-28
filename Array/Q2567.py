class Solution:
    def minimizeSum(self, nums: List[int]) -> int:
        nums.sort()
        size = len(nums)
        nums1 = nums.copy()
        nums1[0] = nums1[2]
        nums1[1] = nums1[2]
        high1 = nums1[size - 1] - nums1[0]
        nums2 = nums.copy()
        nums2[size - 1] = nums2[size - 3]
        nums2[size - 2] = nums2[size - 3]
        high2 = nums2[size - 1] - nums2[0]
        nums3 = nums.copy()
        nums3[0] = nums3[1]
        nums3[size - 1] = nums3[size - 2]
        high3 = nums3[size - 1] - nums3[0]

        return min(high1, high2, high3)
