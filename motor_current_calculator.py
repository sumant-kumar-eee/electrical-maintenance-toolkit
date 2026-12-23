"""
3-Phase Motor Full Load Current Calculator
Author: Sumant Kumar (https://github.com/sumant-kumar-eee)
License: MIT

Calculates the full load current (FLC) of a three-phase induction
motor from its rated power, supply voltage, power factor, and
efficiency. FLC is needed for selecting cables, starters, overload
relays, and protective devices in motor circuits.

Formula:
    I = P / (sqrt(3) * V * PF * efficiency)
where P is shaft power in watts, V is line voltage, PF is power
factor, and efficiency is expressed as a decimal.

Also estimates starting current for direct-on-line (DOL) starting
(typically 6-7 times FLC) and star-delta starting (about one third
of the DOL starting current).
"""

import math

HP_TO_WATTS = 746


def full_load_current(power_kw, voltage_v=415, power_factor=0.85,
                      efficiency=0.90):
    """Return three-phase motor full load current in amps."""
    if not (0 < power_factor <= 1 and 0 < efficiency <= 1):
        raise ValueError("Power factor and efficiency must be in (0, 1].")
    power_w = power_kw * 1000
    return power_w / (math.sqrt(3) * voltage_v * power_factor * efficiency)


def hp_to_kw(horsepower):
    """Convert horsepower to kilowatts."""
    return horsepower * HP_TO_WATTS / 1000


def starting_currents(flc, dol_multiple=6.5):
    """Return (DOL, star-delta) estimated starting currents in amps."""
    dol = flc * dol_multiple
    return dol, dol / 3


def main():
    print("=== 3-Phase Motor Full Load Current Calculator ===")
    unit = input("Enter motor rating in kW or HP? [kW]: ").strip().lower()
    rating = float(input("Motor rating: "))
    power_kw = hp_to_kw(rating) if unit == "hp" else rating
    voltage_v = float(input("Supply voltage (V) [415]: ") or 415)
    pf = float(input("Power factor [0.85]: ") or 0.85)
    efficiency = float(input("Efficiency as decimal [0.90]: ") or 0.90)

    flc = full_load_current(power_kw, voltage_v, pf, efficiency)
    dol, star_delta = starting_currents(flc)

    print(f"\nMotor power: {power_kw:.2f} kW")
    print(f"Full load current: {flc:.2f} A")
    print(f"Estimated DOL starting current: {dol:.2f} A")
    print(f"Estimated star-delta starting current: {star_delta:.2f} A")
    print("Note: Always confirm against the motor nameplate current "
          "before selecting protection.")


if __name__ == "__main__":
    main()
