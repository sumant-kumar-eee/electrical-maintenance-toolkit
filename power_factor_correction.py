"""
Power Factor Correction Calculator
Author: Sumant Kumar (https://github.com/sumant-kumar-eee)
License: MIT

Calculates the capacitor bank size (kVAR) required to improve the
power factor of a load from an existing value to a target value.

Formula:
    Required kVAR = kW * (tan(acos(PF_existing)) - tan(acos(PF_target)))
"""

import math


def required_kvar(load_kw, pf_existing, pf_target):
    """Return capacitor kVAR needed to raise PF from existing to target."""
    if not (0 < pf_existing <= 1 and 0 < pf_target <= 1):
        raise ValueError("Power factor must be between 0 and 1.")
    if pf_target <= pf_existing:
        return 0.0
    angle_existing = math.acos(pf_existing)
    angle_target = math.acos(pf_target)
    return load_kw * (math.tan(angle_existing) - math.tan(angle_target))


def apparent_power_kva(load_kw, power_factor):
    """Return apparent power (kVA) for a given kW and power factor."""
    return load_kw / power_factor


def main():
    print("=== Power Factor Correction Calculator ===")
    load_kw = float(input("Load (kW): "))
    pf_existing = float(input("Existing power factor (e.g. 0.75): "))
    pf_target = float(input("Target power factor (e.g. 0.98): "))

    kvar = required_kvar(load_kw, pf_existing, pf_target)
    kva_before = apparent_power_kva(load_kw, pf_existing)
    kva_after = apparent_power_kva(load_kw, pf_target)

    print(f"\nRequired capacitor bank: {kvar:.2f} kVAR")
    print(f"Apparent power before correction: {kva_before:.2f} kVA")
    print(f"Apparent power after correction:  {kva_after:.2f} kVA")
    print(f"Capacity released: {kva_before - kva_after:.2f} kVA")


if __name__ == "__main__":
    main()
