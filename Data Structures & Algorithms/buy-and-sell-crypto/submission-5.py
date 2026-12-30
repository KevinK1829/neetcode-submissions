class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        l, r = 0, 1
        currProfit = 0
        max_profit = 0

        while r < len(prices):
            if prices[l] < prices[r]:
                currProfit = prices[r] - prices[l]
                max_profit = max(currProfit, max_profit)
                r += 1
            else:
                l = r
                r += 1
                currProfit = 0
                max_profit = max(currProfit, max_profit)
        return max_profit
        