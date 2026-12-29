prices = [120, 45, 300, 85, 150]


def  get_expensive_products(prices):
    expensive_products = []
    for price in prices:
        if price > 100:
            expensive_products.append(price)
    return expensive_products

result = get_expensive_products(prices)

print(result)