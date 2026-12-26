"""Voltage-drop calculator for single-phase and three-phase cable runs.

Estimates the voltage drop (volts and percent) for a copper or aluminium
cable from load current, one-way run length, conductor size, power factor
and conductor temperature. It also estimates the conductor size needed to
keep the drop within a chosen percentage limit.

Standard library only.

Examples:
    python voltage_drop_calculator.py
    python voltage_drop_calculator.py --phases 3 --voltage 415 --current 50 \
        --length-m 100 --size-mm2 25 --power-factor 0.85
    python voltage_drop_calculator.py --phases 1 --voltage 230 --current 16 \
        --length-m 40 --size-mm2 2.5 --material aluminium

Note: estimation aid only. Final cable selection must also check
current-carrying capacity, installation method, grouping, ambient
temperature, short-circuit withstand and the applicable IS/IEC standard.
Common design guidance keeps voltage drop within about 3% for lighting
circuits and 5% for other circuits from the supply point, but the limit
that applies depends on the installation and standard being followed.
"""

import argparse
import math

# Resistivity at 20 degC in ohm*mm^2/m, and temperature coefficient per degC.
MATERIALS = {
    "copper": {"resistivity_20c": 0.0175, "alpha": 0.00393},
    "aluminium": {"resistivity_20c": 0.0282, "alpha": 0.00403},
}


def resistivity(material, temperature_c):
    """Return conductor resistivity (ohm*mm^2/m) at the given temperature."""
    if material not in MATERIALS:
        raise ValueError("material must be 'copper' or 'aluminium'")
    props = MATERIALS[material]
    return props["resistivity_20c"] * (1 + props["alpha"] * (temperature_c - 20))


def voltage_drop(phases, current_a, length_m, size_mm2, material="copper",
                 power_factor=0.85, temperature_c=70,
                 reactance_ohm_per_km=0.0):
    """Return voltage drop in volts for a one-way cable run of length_m.

    Three-phase: VD = sqrt(3) * I * L * (R cos phi + X sin phi)
    Single-phase: VD = 2 * I * L * (R cos phi + X sin phi)
    where R and X are per-conductor values for the run length.
    """
    if phases not in (1, 3):
        raise ValueError("phases must be 1 or 3")
    if current_a < 0 or length_m < 0:
        raise ValueError("current and length must not be negative")
    if size_mm2 <= 0:
        raise ValueError("size_mm2 must be positive")
    if not 0 < power_factor <= 1:
        raise ValueError("power_factor must be between 0 and 1")
    if reactance_ohm_per_km < 0:
        raise ValueError("reactance_ohm_per_km must not be negative")

    resistance = resistivity(material, temperature_c) * length_m / size_mm2
    reactance = reactance_ohm_per_km * length_m / 1000
    sin_phi = math.sqrt(1 - power_factor ** 2)
    factor = math.sqrt(3) if phases == 3 else 2
    return factor * current_a * (resistance * power_factor
                                 + reactance * sin_phi)


def required_size_mm2(phases, voltage_v, current_a, length_m,
                      max_drop_percent, material="copper",
                      power_factor=0.85, temperature_c=70):
    """Estimate conductor size (mm^2) for a voltage-drop limit.

    Resistive estimate only (reactance ignored), so treat the result as a
    starting point and then pick the next standard cable size.
    """
    if voltage_v <= 0:
        raise ValueError("voltage_v must be positive")
    if max_drop_percent <= 0:
        raise ValueError("max_drop_percent must be positive")
    allowed_drop_v = voltage_v * max_drop_percent / 100
    factor = math.sqrt(3) if phases == 3 else 2
    rho = resistivity(material, temperature_c)
    return (factor * current_a * length_m * rho * power_factor
            / allowed_drop_v)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phases", type=int, choices=(1, 3), default=3)
    parser.add_argument("--voltage", type=float, default=415,
                        help="supply voltage in volts (line-line for 3-phase)")
    parser.add_argument("--current", type=float, default=50,
                        help="load current in amperes")
    parser.add_argument("--length-m", type=float, default=100,
                        help="one-way cable run length in metres")
    parser.add_argument("--size-mm2", type=float, default=25,
                        help="conductor cross-section in mm^2")
    parser.add_argument("--material", choices=sorted(MATERIALS),
                        default="copper")
    parser.add_argument("--power-factor", type=float, default=0.85)
    parser.add_argument("--temperature-c", type=float, default=70,
                        help="conductor operating temperature in degC")
    parser.add_argument("--reactance-ohm-per-km", type=float, default=0.0,
                        help="optional cable reactance per km")
    parser.add_argument("--max-drop-percent", type=float, default=5,
                        help="voltage-drop limit used for the size estimate")
    args = parser.parse_args()

    if args.voltage <= 0:
        raise ValueError("voltage must be positive")

    drop_v = voltage_drop(
        phases=args.phases,
        current_a=args.current,
        length_m=args.length_m,
        size_mm2=args.size_mm2,
        material=args.material,
        power_factor=args.power_factor,
        temperature_c=args.temperature_c,
        reactance_ohm_per_km=args.reactance_ohm_per_km,
    )
    drop_percent = drop_v / args.voltage * 100
    size_needed = required_size_mm2(
        phases=args.phases,
        voltage_v=args.voltage,
        current_a=args.current,
        length_m=args.length_m,
        max_drop_percent=args.max_drop_percent,
        material=args.material,
        power_factor=args.power_factor,
        temperature_c=args.temperature_c,
    )

    print(f"Supply: {args.phases}-phase, {args.voltage:g} V, "
          f"{args.current:g} A, PF {args.power_factor:g}")
    print(f"Cable: {args.size_mm2:g} mm^2 {args.material}, "
          f"{args.length_m:g} m one-way, {args.temperature_c:g} degC")
    print(f"Voltage drop: {drop_v:.2f} V ({drop_percent:.2f}%)")
    print(f"Voltage at load: {args.voltage - drop_v:.2f} V")
    print(f"Within {args.max_drop_percent:g}% limit: "
          f"{'yes' if drop_percent <= args.max_drop_percent else 'no'}")
    print(f"Estimated size for {args.max_drop_percent:g}% limit: "
          f"{size_needed:.2f} mm^2 (pick the next standard size, then "
          f"also check current-carrying capacity)")


if __name__ == "__main__":
    main()
