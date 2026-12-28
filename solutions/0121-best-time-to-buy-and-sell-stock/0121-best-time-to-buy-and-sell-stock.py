class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        max_profit = 0
        curr_smallest = prices[0]
        for price in prices:
            if price < curr_smallest:
                curr_smallest = price
            else:
                max_profit = max(max_profit, price - curr_smallest)
        
        return max_profit