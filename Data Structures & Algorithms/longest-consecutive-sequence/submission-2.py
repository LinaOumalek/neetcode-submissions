class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        res = 0
        set1 = set(nums)
        cmax = 0

        for num in nums:
            c = 1
            if num -1 not in set1:
                while num + 1 in set1:
                    c += 1
                    num = num +1
            cmax = max(cmax, c)
        return cmax
