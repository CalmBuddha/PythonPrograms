
# ================================================================
# Problem: Best time to buy and sell stock
# https://neetcode.io/problems/buy-and-sell-crypto/question?list=neetcode150
# ================================================================

# ================================================================
# Using two pointers.
# Time complexity: (n)
# ================================================================

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        max_p = 0  # maximum profit
        buy = 0    # buy at low price
        sell = 1   # sell at high price

        while sell < len(prices):
            max_p = max(max_p, prices[sell] - prices[buy])

            # Current sell price lower than previous buy price
            # Then buy at cheaper price
            if prices[sell] < prices[buy]:
                buy = sell
            sell += 1
        
        return max_p

# ================================================================
# Using dynamic programming.
# Time complexity: (n)
# ================================================================

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        maxP = 0
        minBuy = prices[0]

        for sell in prices:
            maxP = max(maxP, sell - minBuy)
            minBuy = min(minBuy, sell)
        return maxP


        

