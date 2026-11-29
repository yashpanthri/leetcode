class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        # l,r = 0,1
        # maxProfit = 0
        # while r < len(prices):
        #     if prices[l]>prices[r]:
        #         l = r
        #     else:
        #         maxProfit = max(maxProfit, prices[r] - prices[l])
        #     r+=1
        # return maxProfit
            min_price = float("inf")
            best = 0
            for p in prices:
                min_price = min(min_price, p)      # cheapest day to buy so far
                best = max(best, p - min_price)    # profit if we sell today
            return best