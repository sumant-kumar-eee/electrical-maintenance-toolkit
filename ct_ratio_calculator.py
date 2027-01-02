"""
CT (Current Transformer) Ratio Calculator
------------------------------------------
Helps select a standard CT ratio for a given load current and checks
the secondary current, meter multiplier and CT burden.

A CT steps a large primary current down to a standard secondary
current (usually 5 A or 1 A) so that meters and protection relays
can measure it safely. Choosing the wrong ratio gives poor accuracy
at low load or saturates the CT at high load.

Formulas:
    Load current (3-phase)  I = kW x 1000 / (sqrt(3) x V x PF)
    CT ratio                = Primary A / Secondary A   (e.g. 400/5 = 80)
    Secondary current       = Primary current / CT ratio
    Meter multiplier        = CT ratio (x PT ratio, if a PT is used)
    Burden (VA)             = I_secondary^2 x total secondary resistance
    Max lead length         = allowed lead resistance / (2 x ohm per metre)

Standard primary ratings (A): 5, 10, 15, 20, 25, 30, 40, 50, 60, 75,
100, 125, 150, 200, 250, 300, 400, 500, 600, 750, 800, 1000, 1250,
1500, 2000, 2500, 3000, 4000, 5000.

Rule of thumb used here: pick the next standard primary rating at or
above 125% of the full-load current, so the CT runs near 60-80% of
its rating at normal load and still has headroom for overload.

Author: Sumant Kumar (https://github.com/sumant-kumar-eee)
License: MIT
"""

import math

STANDARD_PRIMARY_A = [
    5, 10, 15, 20, 25, 30, 40, 50, 60, 75, 100, 125, 150, 200, 250,
    300, 400, 500, 600, 750, 800, 1000, 1250, 1500, 2000, 2500, 3000,
    4000, 5000,
]

# Copper resistivity at 20 C, ohm*mm^2/m
COPPER_RHO = 0.0175


def three_phase_current_a(load_kw, voltage_v=415, power_factor=0.85):
    """Full-load line current for a 3-phase load."""
    if load_kw <= 0 or voltage_v <= 0 or not (0 < power_factor <= 1):
        raise ValueError("load, voltage and PF (0-1) must be positive")
    return load_kw * 1000 / (math.sqrt(3) * voltage_v * power_factor)


def select_ct_primary(load_current_a, headroom=1.25):
    """Next standard CT primary rating at/above load_current x headroom."""
    if load_current_a <= 0:
        raise ValueError("load current must be positive")
    required = load_current_a * headroom
    for rating in STANDARD_PRIMARY_A:
        if rating >= required:
            return rating
    raise ValueError("load current above the largest standard CT rating")


def secondary_current_a(primary_current_a, ct_primary_a, ct_secondary_a=5):
    """Secondary current the meter/relay will see."""
    if ct_primary_a <= 0 or ct_secondary_a <= 0:
        raise ValueError("CT ratings must be positive")
    return primary_current_a * ct_secondary_a / ct_primary_a


def burden_va(secondary_current, total_resistance_ohm):
    """Burden imposed on the CT secondary, in VA."""
    if total_resistance_ohm < 0:
        raise ValueError("resistance cannot be negative")
    return secondary_current ** 2 * total_resistance_ohm


def max_lead_length_m(ct_burden_va, ct_secondary_a, wire_mm2,
                      meter_burden_va=1.0):
    """
    Longest one-way copper lead length (m) that keeps total burden
    within the CT rating, after allowing for the meter burden.
    """
    if ct_burden_va <= meter_burden_va:
        raise ValueError("CT burden rating must exceed meter burden")
    if wire_mm2 <= 0 or ct_secondary_a <= 0:
        raise ValueError("wire size and secondary rating must be positive")
    allowed_lead_va = ct_burden_va - meter_burden_va
    allowed_resistance = allowed_lead_va / ct_secondary_a ** 2
    ohm_per_metre = COPPER_RHO / wire_mm2
    # Loop resistance = 2 x length x ohm/metre (go and return)
    return allowed_resistance / (2 * ohm_per_metre)


def ct_report(load_kw, voltage_v=415, power_factor=0.85,
              ct_secondary_a=5, ct_burden_va=15, wire_mm2=2.5):
    """Full CT selection summary for a 3-phase load."""
    load_a = three_phase_current_a(load_kw, voltage_v, power_factor)
    ct_primary = select_ct_primary(load_a)
    ratio = ct_primary / ct_secondary_a
    sec_a = secondary_current_a(load_a, ct_primary, ct_secondary_a)
    loading_pct = load_a / ct_primary * 100
    lead_m = max_lead_length_m(ct_burden_va, ct_secondary_a, wire_mm2)
    return {
        "load_current_a": load_a,
        "ct_primary_a": ct_primary,
        "ct_secondary_a": ct_secondary_a,
        "ct_ratio": ratio,
        "secondary_current_a": sec_a,
        "ct_loading_pct": loading_pct,
        "meter_multiplier": ratio,
        "max_lead_length_m": lead_m,
    }


if __name__ == "__main__":
    # Example: 200 kW, 415 V, PF 0.85 industrial load
    r = ct_report(load_kw=200, voltage_v=415, power_factor=0.85)
    print("CT Ratio Calculator - example: 200 kW, 415 V, PF 0.85")
    print(f"  Full-load current      : {r['load_current_a']:.1f} A")
    print(f"  Selected CT            : {r['ct_primary_a']}/{r['ct_secondary_a']} A"
          f"  (ratio {r['ct_ratio']:.0f}:1)")
    print(f"  CT loading at full load: {r['ct_loading_pct']:.1f} %")
    print(f"  Secondary current      : {r['secondary_current_a']:.2f} A")
    print(f"  Meter multiplier       : x{r['meter_multiplier']:.0f}")
    print(f"  Max 2.5 mm2 lead length: {r['max_lead_length_m']:.1f} m"
          " (15 VA CT, 1 VA meter)")

    # Quick self-checks
    assert abs(three_phase_current_a(200, 415, 0.85) - 327.3) < 0.5
    assert select_ct_primary(327.3) == 500
    assert abs(secondary_current_a(327.3, 500, 5) - 3.27) < 0.01
    assert abs(burden_va(5, 0.6) - 15.0) < 1e-9
    print("\nAll self-checks passed.")
