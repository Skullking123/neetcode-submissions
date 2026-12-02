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
        
        profit = 0
        buy = 0
        for sell in range(len(prices)):
            # print(buy)
            if prices[sell] >= prices[buy]:
                profit += prices[sell] - prices[buy]
            buy = sell
        
        return profit

