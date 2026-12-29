#!/usr/bin/env python3
"""
Three-Phase Voltage and Current Unbalance Calculator
====================================================

Unbalanced three-phase supply is a common hidden cause of motor heating,
vibration, nuisance tripping and reduced motor life in plants and
facilities. Even a small voltage unbalance can produce a much larger
current unbalance in an induction motor.

This script calculates, using the NEMA definition:

    % unbalance = (maximum deviation from average / average) x 100

for the three line-to-line voltages and, optionally, the three line
currents. It then gives a plain-language assessment:

    - Voltage unbalance <= 1%  : generally acceptable
    - 1% to 2%                 : investigate; motor derating may be needed
    - Above 2%                 : correct the supply before running motors
                                 for long periods (NEMA MG 1 guidance)

Note: This is a field estimation aid based on magnitude readings from a
clamp meter / multimeter. It does not replace a power-quality analyser
measurement of negative-sequence components.

Author: Sumant Kumar (https://github.com/sumant-kumar-eee)
License: MIT
"""


def percent_unbalance(values):
    """Return (average, max deviation, % unbalance) for three readings."""
    if len(values) != 3:
        raise ValueError("Exactly three phase readings are required.")
    if any(v < 0 for v in values):
        raise ValueError("Readings cannot be negative.")
    average = sum(values) / 3.0
    if average == 0:
        raise ValueError("Average reading cannot be zero.")
    max_deviation = max(abs(v - average) for v in values)
    return average, max_deviation, (max_deviation / average) * 100.0


def assess_voltage_unbalance(percent):
    """Plain-language assessment of voltage unbalance percentage."""
    if percent <= 1.0:
        return "Acceptable: within the usual 1% limit for motor operation."
    if percent <= 2.0:
        return ("Caution: above 1%. Investigate the cause and consider "
                "motor derating if it persists.")
    return ("High: above 2%. Correct the supply unbalance before running "
            "motors for long periods; overheating risk is significant.")


def report(label, values, unit):
    average, deviation, percent = percent_unbalance(values)
    print(f"{label}: {values[0]:.2f}, {values[1]:.2f}, {values[2]:.2f} {unit}")
    print(f"  Average            : {average:.2f} {unit}")
    print(f"  Max deviation      : {deviation:.2f} {unit}")
    print(f"  % unbalance (NEMA) : {percent:.2f} %")
    return percent


def main():
    print("Three-Phase Unbalance Calculator")
    print("=" * 40)

    # Example: line-to-line voltages measured at a motor panel (volts)
    voltages = [415.0, 408.0, 402.0]
    # Example: line currents of the same motor (amps)
    currents = [62.0, 68.0, 71.0]

    voltage_percent = report("Line voltages (V12, V23, V31)", voltages, "V")
    print(f"  Assessment         : {assess_voltage_unbalance(voltage_percent)}")
    print()
    report("Line currents (I1, I2, I3)", currents, "A")
    print()
    print("Tip: check single-phase loads distribution, loose terminations,")
    print("tap position and upstream supply if unbalance is high.")


if __name__ == "__main__":
    main()
