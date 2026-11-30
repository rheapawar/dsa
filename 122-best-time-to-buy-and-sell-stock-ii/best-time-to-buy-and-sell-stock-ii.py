class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        """
        key idea buy any time the price on the next day will be higher, 
        """ 
        profit = 0
        buy = -1
        for i in range(len(prices) - 1):
            if buy != -1 and prices[i] > buy:
                profit += prices[i] - buy
                buy = -1
            if prices[i] < prices[i+1]:
                buy = prices[i]
        if buy != -1:
            profit += prices[-1] - buy
        return profit 
    