class Solution(object):
    def maxProfit(self, prices):
        if not prices:
            return 0 
        n = len(prices)
        buy = prices[0]
        sell = prices[0]

        maxprofit = -1 
        for i, v in enumerate(prices):
            if v < buy:
                buy = v
                sell = v
            if v > sell:
                sell = v
            profit = sell - buy  
            maxprofit = max(profit, maxprofit)
        print(maxprofit)     


sol = Solution()
sol.maxProfit([7,1,5,3,6,4])