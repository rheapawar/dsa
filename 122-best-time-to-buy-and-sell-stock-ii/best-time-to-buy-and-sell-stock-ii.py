class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        """
        key idea buy any time the price on the next day will be higher, 
        """ 
        return sum(max(0, b-a) for a, b in zip(prices, prices[1:])) 
    