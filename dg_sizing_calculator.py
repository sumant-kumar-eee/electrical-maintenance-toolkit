"""
Diesel Generator (DG) Sizing Calculator
Author: Sumant Kumar (https://github.com/sumant-kumar-eee)
License: MIT

Estimates the required DG set rating (kVA) for a given connected
load, considering power factor, demand factor, motor starting
allowance, and future expansion margin. Also suggests the next
standard DG rating and estimates full-load current and approximate
fuel consumption.

Sizing approach:
    Running kVA = Connected kW x Demand factor / Power factor
    Required kVA = Running kVA x (1 + starting allowance)
                                 x (1 + future margin)
"""

import math

# Common standard DG ratings in kVA
STANDARD_DG_RATINGS = [5, 7.5, 10, 15, 20, 25, 30, 40, 50, 62.5, 75,
                       82.5, 100, 125, 160, 200, 250, 320, 400, 500,
                       625, 750, 1000, 1250, 1500, 2000]


def required_dg_kva(connected_kw, power_factor=0.8, demand_factor=0.8,
                    starting_allowance=0.25, future_margin=0.20):
    """Return required DG rating in kVA for the given load."""
    if not (0 < power_factor <= 1 and 0 < demand_factor <= 1):
        raise ValueError("Power factor and demand factor must be in (0, 1].")
    running_kva = connected_kw * demand_factor / power_factor
    return running_kva * (1 + starting_allowance) * (1 + future_margin)


def suggest_standard_rating(required_kva):
    """Return the next standard DG rating at or above the requirement."""
    for rating in STANDARD_DG_RATINGS:
        if rating >= required_kva:
            return rating
    return None


def full_load_current(rating_kva, voltage_v=415):
    """Three-phase full-load current (A) of the DG set."""
    return rating_kva * 1000 / (math.sqrt(3) * voltage_v)


def estimated_fuel_litres_per_hour(rating_kva, load_percent=75):
    """Approximate diesel consumption (litres/hour).

    Rule of thumb: about 0.25 litres per kWh generated.
    """
    load_kw = rating_kva * 0.8 * load_percent / 100
    return load_kw * 0.25


def main():
    print("=== Diesel Generator (DG) Sizing Calculator ===")
    connected_kw = float(input("Total connected load (kW): "))
    pf = float(input("Load power factor [0.8]: ") or 0.8)
    demand = float(input("Demand factor [0.8]: ") or 0.8)

    required = required_dg_kva(connected_kw, pf, demand)
    suggested = suggest_standard_rating(required)

    print(f"\nRequired DG capacity: {required:.1f} kVA")
    if suggested:
        print(f"Suggested standard DG rating: {suggested} kVA")
        print(f"Full-load current at 415 V: "
              f"{full_load_current(suggested):.1f} A")
        print(f"Approx. fuel consumption at 75% load: "
              f"{estimated_fuel_litres_per_hour(suggested):.1f} litres/hour")
    else:
        print("Load exceeds the standard ratings table; "
              "consider multiple DG sets in parallel.")
    print("Note: Final DG selection should also consider altitude, "
          "temperature derating, step loading, and harmonics.")


if __name__ == "__main__":
    main()
