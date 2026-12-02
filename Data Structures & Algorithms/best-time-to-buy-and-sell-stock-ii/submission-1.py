class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # prices[i] = price of a stock on ith day
        # can either buy and/or sell on any one day
        # can buy and then sell on the same day (this gets you 0 profit tho???)
        # can at most have one share at any time
        # find and return the max profit you can achieve

        # [7,1,5,3,6,4]
        # maxProfit = 7

        # for any given day we could:
            # buy and then sell at a higher price later
            # not buy and just traverse down the rest of the prices
        
        profit = [-1] * len(prices)
        def dfs(buy):
            # base case
            if buy == len(prices):
                return 0
            
            if profit[buy] != -1:
                return profit[buy]
            
            # choose to not buy 
            notBuy = dfs(buy + 1)

            # choose to buy and then sell later
            toBuy = 0
            for sell in range(buy, len(prices)):
                # we should ignore prices where we lose or gain no money
                if prices[sell] <= prices[buy]:
                    continue    
                toBuy = max(toBuy, prices[sell] - prices[buy] + dfs(sell))
            

            maxProfit = max(toBuy, notBuy)
            profit[buy] = maxProfit
            return profit[buy]
        
        return dfs(0)

