"""Portfolio reconstruction of aggregate scenarios, not original model training.

Uses standard-library Decimal. Original GHG units remain unverified.
"""
from decimal import Decimal

D = Decimal
BASELINE = tuple(map(D, ("23.11", "37.22", "18.46")))
OPTIMIZED = tuple(map(D, ("0.05", "20.75", "45.75")))
PRICE = tuple(map(D, ("40.2", "26.9", "5.774")))
SLOPE = tuple(map(D, ("7.4861930", "0.2453663", "0.1444515")))
INTERCEPT = tuple(map(D, ("122.7869764", "42.9790299", "17.7292448")))


def monthly_cost(intake):
    return sum(amount * price * 30 for amount, price in zip(intake, PRICE))


def estimated_ghg(intake):
    return sum(slope * amount + intercept
               for slope, amount, intercept in zip(SLOPE, intake, INTERCEPT))


def main():
    old_cost, new_cost = monthly_cost(BASELINE), monthly_cost(OPTIMIZED)
    old_ghg, new_ghg = estimated_ghg(BASELINE), estimated_ghg(OPTIMIZED)
    print("Monthly meat cost (KRW)")
    print(f"Baseline: {old_cost:,.2f}")
    print(f"Optimized: {new_cost:,.2f}")
    print(f"Savings: {old_cost - new_cost:,.2f}")
    print("Estimated GHG (original units; unverified)")
    print(f"Baseline: {old_ghg:.4f}")
    print(f"Optimized: {new_ghg:.4f}")
    print(f"Relative change: {(new_ghg / old_ghg - 1) * 100:.2f}%")


if __name__ == "__main__":
    main()
