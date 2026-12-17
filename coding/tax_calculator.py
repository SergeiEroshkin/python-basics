"""Total for three items including 9% sales tax.

Money is handled with Decimal and rounded to cents, avoiding float
artifacts like 0.1 + 0.2 != 0.3 in the printed totals.
"""

from decimal import Decimal, ROUND_HALF_UP

TAX_RATE = Decimal("0.09")
CENT = Decimal("0.01")


def totals(prices):
    subtotal = sum(prices, Decimal("0"))
    tax = (subtotal * TAX_RATE).quantize(CENT, rounding=ROUND_HALF_UP)
    return subtotal, tax, subtotal + tax


def main():
    prices = [
        Decimal(input("Please enter the price of the first item in $: ")),
        Decimal(input("Please enter the price of the second item in $: ")),
        Decimal(input("Please enter the price of the third item in $: ")),
    ]
    subtotal, tax, total = totals(prices)
    print("SUBTOTAL:\t $%s" % subtotal)
    print("SALES TAX:\t $%s" % tax)
    print("TOTAL:\t\t $%s" % total)


if __name__ == "__main__":
    main()
