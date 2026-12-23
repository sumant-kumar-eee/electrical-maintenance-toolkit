"""
Transformer Load Calculator
Author: Sumant Kumar (https://github.com/sumant-kumar-eee)
License: MIT

Calculates transformer loading percentage, full-load currents on
HV and LV sides, and spare capacity available for additional load.

Formulas (three-phase):
    Full-load current (A) = kVA * 1000 / (sqrt(3) * Voltage)
    Loading (%) = Load kVA / Rated kVA * 100
"""

import math


def full_load_current(rated_kva, voltage_v):
    """Return three-phase full-load current in amps."""
    return rated_kva * 1000 / (math.sqrt(3) * voltage_v)


def loading_percent(rated_kva, load_kva):
    """Return transformer loading as a percentage of rating."""
    return load_kva / rated_kva * 100


def load_kva_from_kw(load_kw, power_factor):
    """Convert kW load to kVA at the given power factor."""
    return load_kw / power_factor


def main():
    print("=== Transformer Load Calculator ===")
    rated_kva = float(input("Transformer rating (kVA): "))
    hv_voltage = float(input("HV voltage (V) [11000]: ") or 11000)
    lv_voltage = float(input("LV voltage (V) [415]: ") or 415)
    load_kw = float(input("Connected load (kW): "))
    pf = float(input("Load power factor (e.g. 0.85): "))

    load_kva = load_kva_from_kw(load_kw, pf)
    loading = loading_percent(rated_kva, load_kva)
    spare_kva = rated_kva - load_kva

    print(f"\nLoad: {load_kva:.2f} kVA")
    print(f"Transformer loading: {loading:.1f}%")
    print(f"HV full-load current: {full_load_current(rated_kva, hv_voltage):.2f} A")
    print(f"LV full-load current: {full_load_current(rated_kva, lv_voltage):.2f} A")
    if spare_kva >= 0:
        print(f"Spare capacity: {spare_kva:.2f} kVA")
    else:
        print(f"WARNING: Transformer overloaded by {abs(spare_kva):.2f} kVA")


if __name__ == "__main__":
    main()
