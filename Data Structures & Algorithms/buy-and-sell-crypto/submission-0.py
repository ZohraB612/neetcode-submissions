class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        cheapest = prices[0]
        best =0
        
        for i, n in enumerate(prices):
            cheapest = min(cheapest, n)
            best = max(best, n - cheapest)

        return best
