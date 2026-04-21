li = [8, 9, 2, 5, 4, 7, 1]


# max = 0
# min = li[0]
#
# for i in range(1,len(li)):
#     if li[i] - min >max:
#         max = li[i] - min
#     if li[i]<min:
#         min = li[i]
# print(max,min)


def maxProfit(prices):
    if not prices:
        return 0

    min_price = float('inf')
    max_profit = 0

    for price in prices:
        min_price = min(min_price, price)
        max_profit = max(max_profit, price - min_price)

    return max_profit
print(maxProfit(li))
