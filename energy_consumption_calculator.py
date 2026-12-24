"""Energy consumption and maximum-demand estimator.

Estimates energy use (kWh), electricity cost, maximum demand (kW/kVA)
and load factor for a facility load. Standard library only.

Examples:
    python energy_consumption_calculator.py
    python energy_consumption_calculator.py --load-kw 10 --hours-per-day 8 \
        --days 26 --tariff-per-kwh 8 --connected-kw 50 \
        --demand-factor 0.8 --power-factor 0.9
"""

import argparse


def energy_kwh(load_kw, hours_per_day, days):
    """Return energy consumed in kWh."""
    if load_kw < 0 or hours_per_day < 0 or days < 0:
        raise ValueError("load, hours and days must not be negative")
    if hours_per_day > 24:
        raise ValueError("hours_per_day cannot exceed 24")
    return load_kw * hours_per_day * days


def maximum_demand(connected_kw, demand_factor, power_factor):
    """Return (maximum demand in kW, maximum demand in kVA)."""
    if connected_kw < 0:
        raise ValueError("connected_kw must not be negative")
    if not 0 < demand_factor <= 1:
        raise ValueError("demand_factor must be between 0 and 1")
    if not 0 < power_factor <= 1:
        raise ValueError("power_factor must be between 0 and 1")
    demand_kw = connected_kw * demand_factor
    return demand_kw, demand_kw / power_factor


def load_factor(average_kw, maximum_demand_kw):
    """Return load factor as a percentage."""
    if maximum_demand_kw <= 0:
        raise ValueError("maximum_demand_kw must be positive")
    if average_kw < 0:
        raise ValueError("average_kw must not be negative")
    return average_kw / maximum_demand_kw * 100


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--load-kw", type=float, default=10)
    parser.add_argument("--hours-per-day", type=float, default=8)
    parser.add_argument("--days", type=float, default=26)
    parser.add_argument("--tariff-per-kwh", type=float, default=8)
    parser.add_argument("--connected-kw", type=float, default=50)
    parser.add_argument("--demand-factor", type=float, default=0.8)
    parser.add_argument("--power-factor", type=float, default=0.9)
    args = parser.parse_args()

    kwh = energy_kwh(args.load_kw, args.hours_per_day, args.days)
    demand_kw, demand_kva = maximum_demand(
        args.connected_kw, args.demand_factor, args.power_factor
    )
    average_kw = kwh / (args.hours_per_day * args.days) if args.hours_per_day and args.days else 0

    print(f"Energy consumed: {kwh:,.2f} kWh")
    print(f"Estimated energy cost: Rs {kwh * args.tariff_per_kwh:,.2f}")
    print(f"Maximum demand: {demand_kw:,.2f} kW ({demand_kva:,.2f} kVA)")
    print(f"Average load while running: {average_kw:,.2f} kW")
    print(f"Load factor vs maximum demand: {load_factor(average_kw, demand_kw):,.2f}%")


if __name__ == "__main__":
    main()
