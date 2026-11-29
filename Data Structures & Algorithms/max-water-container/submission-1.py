class Solution:
    def maxArea(self, heights: List[int]) -> int:
        tmax = 0
        l, r = 0, len(heights) -1

        while l < r:
            cmax = min(heights[l], heights[r]) * (r-l)
            tmax = max(tmax, cmax)
            if heights[l] <= heights[r]:
                l += 1
            else:
                r -= 1
        return tmax
