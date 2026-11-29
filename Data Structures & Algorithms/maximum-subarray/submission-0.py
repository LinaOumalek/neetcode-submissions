class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        tmax = nums[0]
        cmax = nums[0]

        for num in nums[1:]:
            if cmax < 0:
                cmax = num
            else:
                cmax += num
            tmax = max(tmax, cmax)
        return tmax
