# Given stock prices, find the maximum profit from one buy and one sell. You must buy before selling.

def maxProfit(prices):
    min_price = prices[0]
    max_profit = 0
    
    for p in prices:
        min_price = min(min_price, p)
        profit = p - min_price
        max_profit = max(max_profit, profit)
        
    return max_profit

prices = [7, 1, 5, 3, 6, 4]
print(maxProfit(prices))
