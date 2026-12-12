class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # return the highest transaction case
        # brute force: check each value -> find and compare the max profit

        # greedy, we iterate through the index at O(n), and find the largest diff

        max_profit = 0
        l, r = 0, 1

        while r < len(prices):
            if prices[l] < prices[r]:
                profit = prices[r]-prices[l]
                max_profit = max(max_profit, profit)
            else:
                l = r    
            r += 1

        return max_profit

        # O(n) Time
        # O(1) Space