class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        lmax = 0
        seen1 = set()
        l = 0

        for r in range(len(s)):
            while s[r] in seen1:
                seen1.remove(s[l])
                l += 1
            seen1.add(s[r])
            lmax = max(lmax, r-l+1)
        return lmax
