class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mini = prices[0]
        profit =0
        for i in range (1,len(prices)) :
            if prices[i]>mini :
                tempprofit = prices[i] - mini 
                if tempprofit > profit : 
                    profit = tempprofit 
            else :
                mini = prices[i]
        return profit
                




        