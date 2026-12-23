"""
Cable Sizing Basics Calculator
Author: Sumant Kumar (https://github.com/sumant-kumar-eee)
License: MIT

Estimates a suitable copper cable size (sq.mm) for a given load
current, run length, supply voltage, and allowable voltage drop.

Note: This is a basic estimation aid for learning and preliminary
checks. Final cable selection must follow applicable standards
(IS/IEC), installation method, ambient temperature, grouping,
and short-circuit requirements.
"""

import math

# Simplified current-carrying capacity (amps) for copper PVC cables.
# Key: cable size in sq.mm, Value: approximate ampacity in amps.
COPPER_AMPACITY = {
    1.5: 15, 2.5: 21, 4: 28, 6: 36, 10: 50, 16: 66,
    25: 83, 35: 103, 50: 125, 70: 160, 95: 195, 120: 225,
}

COPPER_RESISTIVITY = 0.0175  # ohm-sq.mm per metre at 20 C


def voltage_drop(load_current, length_m, cable_size_sqmm, phases=3):
    """Return voltage drop (V) for the given cable run."""
    resistance_per_m = COPPER_RESISTIVITY / cable_size_sqmm
    if phases == 3:
        return math.sqrt(3) * load_current * resistance_per_m * length_m
    return 2 * load_current * resistance_per_m * length_m


def suggest_cable_size(load_current, length_m, supply_voltage=415,
                       max_drop_percent=3.0, phases=3):
    """Return the smallest standard size meeting ampacity + voltage drop."""
    max_drop_v = supply_voltage * max_drop_percent / 100.0
    for size in sorted(COPPER_AMPACITY):
        if COPPER_AMPACITY[size] < load_current:
            continue
        drop = voltage_drop(load_current, length_m, size, phases)
        if drop <= max_drop_v:
            return size, drop
    return None, None


def main():
    print("=== Cable Sizing Basics Calculator ===")
    load_current = float(input("Load current (A): "))
    length_m = float(input("Cable run length (m): "))
    supply_voltage = float(input("Supply voltage (V) [415]: ") or 415)
    max_drop = float(input("Max voltage drop (%) [3]: ") or 3)

    size, drop = suggest_cable_size(load_current, length_m,
                                    supply_voltage, max_drop)
    if size is None:
        print("No single standard size in the table satisfies the inputs.")
        print("Consider parallel runs or a larger cable.")
    else:
        print(f"Suggested copper cable size: {size} sq.mm")
        print(f"Estimated voltage drop: {drop:.2f} V "
              f"({drop / supply_voltage * 100:.2f}%)")


if __name__ == "__main__":
    main()
