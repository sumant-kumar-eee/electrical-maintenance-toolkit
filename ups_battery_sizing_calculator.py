"""
UPS / Battery Sizing Calculator
================================

Estimate the battery capacity (Ah) needed for a UPS or inverter to carry a
given load for a desired backup time, and estimate the backup time an
existing battery bank will give.

Formulas
--------
    Required Ah = (Load W x Backup hours) / (Battery voltage x Inverter
                   efficiency x Depth of discharge)

    Backup hours = (Battery Ah x Voltage x Efficiency x DoD) / Load W

Depth of discharge (DoD): lead-acid batteries should not be fully drained;
0.5 (50%) is a common design value for longer life, 0.8 is an upper limit.
Lithium batteries typically allow 0.8-0.9.

This is an estimation aid only. Final selection must follow the battery
manufacturer's discharge tables, temperature, ageing factor and the UPS
manufacturer's recommended battery configuration.

Author: Sumant Kumar (https://github.com/sumant-kumar-eee)
License: MIT
"""

# Common standard battery capacities (Ah) for suggesting the next size up.
STANDARD_AH = [7, 9, 12, 18, 26, 42, 65, 75, 100, 120, 130, 150, 180, 200]


def required_battery_ah(load_w, backup_hours, battery_voltage,
                        inverter_efficiency=0.85, depth_of_discharge=0.5):
    """Battery capacity in Ah needed for the load and backup time."""
    if load_w <= 0 or backup_hours <= 0 or battery_voltage <= 0:
        raise ValueError("Load, backup time and voltage must be positive.")
    if not 0 < inverter_efficiency <= 1:
        raise ValueError("Inverter efficiency must be between 0 and 1.")
    if not 0 < depth_of_discharge <= 1:
        raise ValueError("Depth of discharge must be between 0 and 1.")
    energy_wh = load_w * backup_hours
    return energy_wh / (battery_voltage * inverter_efficiency
                        * depth_of_discharge)


def backup_hours(load_w, battery_ah, battery_voltage,
                 inverter_efficiency=0.85, depth_of_discharge=0.5):
    """Estimated backup time in hours from an existing battery bank."""
    if load_w <= 0 or battery_ah <= 0 or battery_voltage <= 0:
        raise ValueError("Load, battery Ah and voltage must be positive.")
    if not 0 < inverter_efficiency <= 1:
        raise ValueError("Inverter efficiency must be between 0 and 1.")
    if not 0 < depth_of_discharge <= 1:
        raise ValueError("Depth of discharge must be between 0 and 1.")
    usable_wh = (battery_ah * battery_voltage * inverter_efficiency
                 * depth_of_discharge)
    return usable_wh / load_w


def next_standard_ah(required_ah):
    """Smallest common standard battery size that covers the requirement."""
    for size in STANDARD_AH:
        if size >= required_ah:
            return size
    return None  # Larger than the table: use batteries in parallel.


def charging_current_a(battery_ah, charge_rate=0.1):
    """Typical charging current at C/10 (charge_rate=0.1) in amperes."""
    if battery_ah <= 0 or charge_rate <= 0:
        raise ValueError("Battery Ah and charge rate must be positive.")
    return battery_ah * charge_rate


def main():
    print("UPS / Battery Sizing Calculator")
    print("===============================")

    # Example: 800 W load, 2 hours backup, 24 V battery bank.
    load_w = 800
    hours = 2
    voltage = 24

    ah = required_battery_ah(load_w, hours, voltage)
    standard = next_standard_ah(ah)
    print(f"Load: {load_w} W, backup wanted: {hours} h, battery: {voltage} V")
    print(f"Required battery capacity: {ah:.1f} Ah")
    if standard:
        print(f"Suggested standard size: {standard} Ah "
              f"(charging current about {charging_current_a(standard):.1f} A "
              f"at C/10)")
        actual = backup_hours(load_w, standard, voltage)
        print(f"Estimated backup with {standard} Ah: {actual:.2f} h")
    else:
        print("Requirement exceeds standard sizes; use batteries in parallel.")


if __name__ == "__main__":
    main()
