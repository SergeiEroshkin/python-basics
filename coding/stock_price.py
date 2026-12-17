"""Maximum profit from one buy-then-sell transaction.

Single pass tracking the lowest price so far: O(n) time, O(1) space.
Returns 0 when no profitable trade exists.
"""


def max_profit(prices):
    lowest_price = None
    best = 0
    for price in prices:
        if lowest_price is None or price < lowest_price:
            lowest_price = price
        best = max(best, price - lowest_price)
    return best


if __name__ == "__main__":
    print(max_profit([50, 60, 200, 40, 180, 90, 10]))
