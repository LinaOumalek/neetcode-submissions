class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        gmax = 0
        buy = 0

        for i in range(len(prices)):
            if prices[buy]> prices[i]:
                buy = i
            gmax = max(gmax, prices[i] - prices[buy])
        return gmax