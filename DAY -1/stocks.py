class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = float('inf')   # start with infinity
        max_profit = 0             # start with 0 (no profit)

        for price in prices:
            if price < min_price:
                min_price = price   # update minimum price
            else:
                max_profit = max(max_profit, price - min_price)

        return max_profit
