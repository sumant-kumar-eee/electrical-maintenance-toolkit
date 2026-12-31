"""
Lux / Lighting Calculator
=========================
Estimates how many luminaires (light fixtures) an indoor area needs to
reach a target illuminance, using the lumen (utilisation factor) method:

    Required lumens = (Target lux x Area in m^2) / (UF x MF)
    Number of fixtures = Required lumens / Lumens per fixture

where UF = utilisation factor (how much of the light reaches the work
plane, typically 0.4-0.8) and MF = maintenance factor (light loss from
dust and ageing, typically 0.7-0.9).

It also works the other way: given an existing number of fixtures, it
estimates the average lux they will produce.

Typical target levels (for guidance only, follow applicable standards
such as IS 3646 / EN 12464 for final design):
    Corridors / stores      : 100-150 lux
    General office / classroom : 300-500 lux
    Detailed inspection work   : 750-1000 lux

Author: Sumant Kumar
License: MIT
"""

import math


def required_fixtures(area_m2, target_lux, lumens_per_fixture,
                      utilisation_factor=0.6, maintenance_factor=0.8):
    """Return (exact_count, rounded_up_count, required_lumens)."""
    if area_m2 <= 0 or target_lux <= 0 or lumens_per_fixture <= 0:
        raise ValueError("Area, target lux and lumens per fixture must be positive.")
    if not (0 < utilisation_factor <= 1) or not (0 < maintenance_factor <= 1):
        raise ValueError("Utilisation and maintenance factors must be between 0 and 1.")
    required_lumens = (target_lux * area_m2) / (utilisation_factor * maintenance_factor)
    exact = required_lumens / lumens_per_fixture
    return exact, math.ceil(exact), required_lumens


def achieved_lux(area_m2, fixture_count, lumens_per_fixture,
                 utilisation_factor=0.6, maintenance_factor=0.8):
    """Estimate average lux produced by an existing installation."""
    if area_m2 <= 0 or fixture_count < 0 or lumens_per_fixture <= 0:
        raise ValueError("Area and lumens per fixture must be positive; count cannot be negative.")
    if not (0 < utilisation_factor <= 1) or not (0 < maintenance_factor <= 1):
        raise ValueError("Utilisation and maintenance factors must be between 0 and 1.")
    total_lumens = fixture_count * lumens_per_fixture
    return (total_lumens * utilisation_factor * maintenance_factor) / area_m2


def main():
    print("Lux / Lighting Calculator (lumen method)")
    print("-" * 45)

    # Example: a 10 m x 6 m office needing 400 lux, using 4000-lumen LED panels.
    length_m, width_m = 10.0, 6.0
    area = length_m * width_m
    target_lux = 400
    lumens_per_fixture = 4000
    uf, mf = 0.6, 0.8

    exact, count, lumens = required_fixtures(area, target_lux, lumens_per_fixture, uf, mf)
    lux = achieved_lux(area, count, lumens_per_fixture, uf, mf)

    print(f"Room                 : {length_m:g} m x {width_m:g} m = {area:g} m^2")
    print(f"Target illuminance   : {target_lux} lux")
    print(f"Lumens per fixture   : {lumens_per_fixture} lm (UF={uf}, MF={mf})")
    print(f"Required lumens      : {lumens:,.0f} lm")
    print(f"Fixtures needed      : {exact:.2f} -> install {count}")
    print(f"Estimated average lux: {lux:.0f} lux with {count} fixtures")


if __name__ == "__main__":
    main()
