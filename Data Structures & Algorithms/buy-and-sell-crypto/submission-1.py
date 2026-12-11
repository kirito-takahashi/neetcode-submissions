class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_gap = 0
        for i in range(len(prices) - 1):
            gap = max(prices[i + 1:]) - prices[i]

            if gap > 0 and gap > max_gap:
                max_gap = gap    
            
        return max_gap