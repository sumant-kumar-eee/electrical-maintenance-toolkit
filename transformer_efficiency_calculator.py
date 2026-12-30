"""
Transformer Efficiency Calculator
=================================
Estimates transformer efficiency at a given load from its iron (core)
loss and full-load copper loss, and finds the load at which efficiency
is maximum.

Formulas:
    Output power (kW)   = load_fraction x rated_kVA x power_factor
    Copper loss (kW)    = load_fraction^2 x full_load_copper_loss_kW
    Total loss (kW)     = iron_loss_kW + copper_loss_kW
    Efficiency (%)      = Output / (Output + Total loss) x 100
    Max-efficiency load = sqrt(iron_loss / full_load_copper_loss)
                          (efficiency is maximum when copper loss
                           equals iron loss)

Note: Estimation aid only. Use nameplate / test-certificate losses
for the actual transformer; efficiency also varies with temperature
and power factor.

Author: Sumant Kumar (https://github.com/sumant-kumar-eee)
License: MIT
"""

import math


def transformer_efficiency(rated_kva, iron_loss_kw, full_load_copper_loss_kw,
                           load_fraction, power_factor=0.9):
    """Return a dict with output, losses and efficiency at a load point."""
    if rated_kva <= 0:
        raise ValueError("rated_kva must be positive")
    if iron_loss_kw < 0 or full_load_copper_loss_kw < 0:
        raise ValueError("losses cannot be negative")
    if load_fraction < 0:
        raise ValueError("load_fraction cannot be negative")
    if not 0 < power_factor <= 1:
        raise ValueError("power_factor must be between 0 and 1")

    output_kw = load_fraction * rated_kva * power_factor
    copper_loss_kw = load_fraction ** 2 * full_load_copper_loss_kw
    total_loss_kw = iron_loss_kw + copper_loss_kw
    input_kw = output_kw + total_loss_kw
    efficiency_percent = (output_kw / input_kw * 100) if input_kw else 0.0

    return {
        "output_kw": output_kw,
        "iron_loss_kw": iron_loss_kw,
        "copper_loss_kw": copper_loss_kw,
        "total_loss_kw": total_loss_kw,
        "input_kw": input_kw,
        "efficiency_percent": efficiency_percent,
    }


def max_efficiency_load_fraction(iron_loss_kw, full_load_copper_loss_kw):
    """Load fraction where copper loss equals iron loss (best efficiency)."""
    if iron_loss_kw < 0 or full_load_copper_loss_kw <= 0:
        raise ValueError("need iron_loss >= 0 and copper loss > 0")
    return math.sqrt(iron_loss_kw / full_load_copper_loss_kw)


if __name__ == "__main__":
    # Example: 500 kVA transformer, iron loss 0.9 kW,
    # full-load copper loss 5.5 kW, running at 75% load, PF 0.9
    rated_kva = 500
    iron_loss = 0.9
    copper_loss_fl = 5.5
    load = 0.75
    pf = 0.9

    result = transformer_efficiency(rated_kva, iron_loss, copper_loss_fl, load, pf)
    best_load = max_efficiency_load_fraction(iron_loss, copper_loss_fl)
    best = transformer_efficiency(rated_kva, iron_loss, copper_loss_fl, best_load, pf)

    print(f"Transformer: {rated_kva} kVA, iron loss {iron_loss} kW, "
          f"full-load copper loss {copper_loss_fl} kW")
    print(f"At {load * 100:.0f}% load, PF {pf}:")
    print(f"  Output power   : {result['output_kw']:.2f} kW")
    print(f"  Copper loss    : {result['copper_loss_kw']:.3f} kW")
    print(f"  Total loss     : {result['total_loss_kw']:.3f} kW")
    print(f"  Efficiency     : {result['efficiency_percent']:.2f}%")
    print(f"Maximum efficiency {best['efficiency_percent']:.2f}% "
          f"at {best_load * 100:.1f}% load")
