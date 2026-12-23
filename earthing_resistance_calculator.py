"""
Earthing (Grounding) Resistance Calculator
Author: Sumant Kumar (https://github.com/sumant-kumar-eee)
License: MIT

Estimates the earth resistance of rod/pipe and plate electrodes
from soil resistivity and electrode dimensions, and calculates how
many electrodes in parallel are needed to achieve a target earth
resistance. Good earthing is essential for safety, fault clearance,
and lightning protection in electrical installations.

Formulas (IS 3043 / standard practice):
    Rod or pipe electrode:
        R = (rho / (2 x pi x L)) x ln(4L / d)
        rho = soil resistivity (ohm-metre), L = rod length (m),
        d = rod diameter (m)
    Plate electrode:
        R = rho / (4 x r)  approx., where r = sqrt(A / pi)
        A = plate area (both sides counted in practice)

Typical target values: below 1 ohm for substations and lightning
protection, below 5 ohms for general electrical installations.
"""

import math

# Typical soil resistivity values (ohm-metre) for reference
SOIL_RESISTIVITY = {
    "wet clay / marshy soil": 10,
    "moist garden soil": 50,
    "average loamy soil": 100,
    "dry sandy soil": 300,
    "rocky soil": 1000,
}


def rod_electrode_resistance(soil_resistivity, length_m, diameter_m):
    """Earth resistance (ohms) of a single vertical rod/pipe electrode."""
    if length_m <= 0 or diameter_m <= 0:
        raise ValueError("Length and diameter must be positive.")
    return (soil_resistivity / (2 * math.pi * length_m)) * \
        math.log(4 * length_m / diameter_m)


def plate_electrode_resistance(soil_resistivity, plate_area_m2):
    """Earth resistance (ohms) of a plate electrode (approx.)."""
    if plate_area_m2 <= 0:
        raise ValueError("Plate area must be positive.")
    equivalent_radius = math.sqrt(plate_area_m2 / math.pi)
    return soil_resistivity / (4 * equivalent_radius)


def parallel_resistance(single_resistance, number_of_electrodes,
                        utilisation_factor=0.85):
    """Combined resistance of electrodes connected in parallel.

    The utilisation factor (typically 0.8-0.9 when spacing is about
    twice the rod length) accounts for mutual interference between
    neighbouring electrodes.
    """
    if number_of_electrodes < 1:
        raise ValueError("At least one electrode is required.")
    return single_resistance / (number_of_electrodes * utilisation_factor)


def electrodes_needed(single_resistance, target_resistance,
                      utilisation_factor=0.85):
    """Number of parallel electrodes needed to reach the target."""
    if target_resistance <= 0:
        raise ValueError("Target resistance must be positive.")
    count = single_resistance / (target_resistance * utilisation_factor)
    return max(1, math.ceil(count))


def main():
    print("=== Earthing Resistance Calculator ===")
    print("Typical soil resistivity values (ohm-metre):")
    for soil, value in SOIL_RESISTIVITY.items():
        print(f"  {soil}: {value}")

    rho = float(input("\nSoil resistivity (ohm-metre) [100]: ") or 100)
    length = float(input("Rod length (m) [3]: ") or 3)
    diameter_mm = float(input("Rod diameter (mm) [40]: ") or 40)
    target = float(input("Target earth resistance (ohms) [1]: ") or 1)

    single = rod_electrode_resistance(rho, length, diameter_mm / 1000)
    count = electrodes_needed(single, target)
    combined = parallel_resistance(single, count)

    print(f"\nSingle rod resistance: {single:.2f} ohms")
    print(f"Electrodes needed for <= {target} ohm: {count}")
    print(f"Combined resistance with {count} electrodes: "
          f"{combined:.2f} ohms")
    print("Note: Space electrodes at least twice the rod length apart, "
          "and always verify with an earth tester after installation.")


if __name__ == "__main__":
    main()
