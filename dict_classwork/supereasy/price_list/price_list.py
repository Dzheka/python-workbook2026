def total(prices, basket):
    return sum(prices.get(item, 0) for item in basket)

def cheapest(prices):
    if not prices:
        return None
    return min(prices, key=lambda name: (prices[name], name))