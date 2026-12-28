"""Electrical unit conversions commonly used in maintenance work.

Covers the conversions that come up again and again on site:
motor rating (HP <-> kW), the kW / kVA / kVAR power triangle,
and energy units (kWh, MWh and MU - million units, as used in
Indian power-sector reporting, where 1 unit = 1 kWh).

Only the Python standard library is used. Run directly for a
worked example, or import the functions in your own script.
"""

import math

HP_TO_KW = 0.7457  # 1 mechanical horsepower in kilowatts


def hp_to_kw(hp):
    """Convert horsepower to kilowatts."""
    if hp < 0:
        raise ValueError("hp cannot be negative")
    return hp * HP_TO_KW


def kw_to_hp(kw):
    """Convert kilowatts to horsepower."""
    if kw < 0:
        raise ValueError("kw cannot be negative")
    return kw / HP_TO_KW


def kw_to_kva(kw, power_factor):
    """Apparent power (kVA) from active power (kW) and power factor."""
    if not 0 < power_factor <= 1:
        raise ValueError("power_factor must be between 0 (exclusive) and 1")
    return kw / power_factor


def kva_to_kw(kva, power_factor):
    """Active power (kW) from apparent power (kVA) and power factor."""
    if not 0 < power_factor <= 1:
        raise ValueError("power_factor must be between 0 (exclusive) and 1")
    return kva * power_factor


def kvar_from_kw(kw, power_factor):
    """Reactive power (kVAR) drawn by a load of kw at the given PF."""
    if not 0 < power_factor <= 1:
        raise ValueError("power_factor must be between 0 (exclusive) and 1")
    return kw * math.tan(math.acos(power_factor))


def kwh_to_mwh(kwh):
    """Convert kilowatt-hours to megawatt-hours."""
    return kwh / 1000


def kwh_to_mu(kwh):
    """Convert kWh to MU (million units); 1 MU = 1,000,000 kWh."""
    return kwh / 1_000_000


def mu_to_kwh(mu):
    """Convert MU (million units) back to kWh."""
    return mu * 1_000_000


if __name__ == "__main__":
    motor_hp = 10
    load_kw, pf = 100, 0.85
    monthly_kwh = 45000

    print("Electrical Unit Converter - worked example")
    print(f"Motor rating      : {motor_hp} HP = {hp_to_kw(motor_hp):.2f} kW"
          f"  ({kw_to_hp(hp_to_kw(motor_hp)):.1f} HP back-check)")
    print(f"Load              : {load_kw} kW at PF {pf}")
    print(f"  Apparent power  : {kw_to_kva(load_kw, pf):.2f} kVA")
    print(f"  Reactive power  : {kvar_from_kw(load_kw, pf):.2f} kVAR")
    print(f"  Active from kVA : {kva_to_kw(kw_to_kva(load_kw, pf), pf):.2f} kW (back-check)")
    print(f"Monthly energy    : {monthly_kwh} kWh = {kwh_to_mwh(monthly_kwh):.1f} MWh"
          f" = {kwh_to_mu(monthly_kwh):.3f} MU")
