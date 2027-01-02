# Electrical Maintenance Toolkit

Practical Python calculators and notes for electrical engineers, by **Sumant Kumar** — Electrical Engineer working in electrical maintenance and facility operations.

This repository collects small, easy-to-read tools for the calculations that come up again and again in day-to-day electrical maintenance work. Each script is standalone, uses only the Python standard library, and can be run directly from the command line.

## Tools Included

### 1. Power Factor Correction Calculator — `power_factor_correction.py`

Calculates the capacitor bank size (in kVAR) required to improve power factor from an existing value to a target value for a given load (kW).

`Required kVAR = kW x (tan(acos(PF_existing)) - tan(acos(PF_target)))`

### 2. Cable Sizing Basics — `cable_sizing.py`

Estimates the required copper cable size for a given load current, run length, and allowable voltage drop, checking both current-carrying capacity and voltage drop.

> Note: Basic estimation aid only. Final cable selection must follow applicable standards (IS/IEC), installation method, ambient temperature, grouping, and short-circuit requirements.

### 3. Transformer Load Calculation — `transformer_load.py`

Calculates transformer loading percentage, full-load current on HV and LV sides, and spare capacity available for additional load.

### 4. 3-Phase Motor Current Calculator — `motor_current_calculator.py`

Calculates motor full load current from rated power (kW or HP), voltage, power factor, and efficiency, plus estimated DOL and star-delta starting currents.

`I = P / (sqrt(3) x V x PF x efficiency)`

### 5. Diesel Generator (DG) Sizing Calculator — `dg_sizing_calculator.py`

Estimates the required DG set rating (kVA) for a connected load, considering power factor, demand factor, motor starting allowance, and future expansion margin. Suggests the next standard DG rating, full-load current, and approximate fuel consumption.

`Required kVA = (Connected kW x Demand factor / PF) x 1.25 x 1.20`

### 6. Earthing Resistance Calculator — `earthing_resistance_calculator.py`

Estimates the earth resistance of rod/pipe and plate electrodes from soil resistivity and electrode dimensions, and calculates how many electrodes in parallel are needed to achieve a target earth resistance (for example below 1 ohm for substations and lightning protection, below 5 ohms for general installations). Includes a reference table of typical soil resistivity values.

`Rod electrode: R = (rho / (2 x pi x L)) x ln(4L / d)`

### 7. Energy Consumption and Maximum-Demand Calculator — `energy_consumption_calculator.py`

Estimates energy consumption (kWh) and estimated electricity cost for a load over a period, and calculates maximum demand in kW/kVA and load factor from connected load, demand factor, and power factor.

`Energy (kWh) = Load (kW) x Hours per day x Days`

`Maximum demand (kVA) = Connected kW x Demand factor / Power factor`

### 8. Voltage Drop Calculator — `voltage_drop_calculator.py`

Calculates voltage drop (volts and percent) for single-phase and three-phase copper or aluminium cable runs from load current, one-way length, conductor size, power factor and conductor temperature, and estimates the conductor size needed to stay within a chosen drop limit (for example 3% for lighting, 5% for other circuits).

`Three-phase: VD = sqrt(3) x I x L x (R cos phi + X sin phi)`

### 9. Electrical Unit Converter — `electrical_unit_converter.py`

Conversions used again and again in maintenance work: motor rating HP <-> kW, the kW / kVA / kVAR power triangle at a given power factor, and energy units kWh <-> MWh <-> MU (million units, where 1 unit = 1 kWh).

`kVA = kW / PF` and `kVAR = kW x tan(acos(PF))`

### 10. Three-Phase Unbalance Calculator — `three_phase_unbalance_calculator.py`

Calculates voltage and current unbalance percentage (NEMA definition: maximum deviation from average divided by average) from three line-to-line voltage and line current readings, with a plain-language assessment for motor operation. Unbalanced supply is a common hidden cause of motor heating and reduced life.

`% unbalance = (maximum deviation from average / average) x 100`

### 11. Transformer Efficiency Calculator — `transformer_efficiency_calculator.py`

Estimates transformer efficiency at any load from iron (core) loss and full-load copper loss, and finds the load fraction where efficiency is maximum (when copper loss equals iron loss). Useful for checking whether a transformer is running too lightly or too heavily loaded.

`Efficiency (%) = Output / (Output + Iron loss + Copper loss) x 100`

### 12. Lux / Lighting Calculator — `lux_lighting_calculator.py`

Estimates how many light fixtures an indoor area needs to reach a target illuminance (lux) using the lumen method with utilisation and maintenance factors, and estimates the average lux an existing installation will produce. Example: a 60 m² office at 400 lux with 4000-lumen LED panels needs 13 fixtures (about 416 lux).

`Required lumens = (Target lux x Area) / (UF x MF)`

### 13. UPS / Battery Sizing Calculator — `ups_battery_sizing_calculator.py`

Estimates the battery capacity (Ah) a UPS or inverter needs to carry a load for a desired backup time, suggests the next standard battery size, estimates backup time from an existing battery bank, and gives a typical C/10 charging current. Accounts for inverter efficiency and depth of discharge (50% default for lead-acid). Example: an 800 W load for 2 hours on a 24 V bank needs about 157 Ah, so a 180 Ah battery (about 2.29 hours backup).

`Required Ah = (Load W x Backup hours) / (Battery voltage x Efficiency x Depth of discharge)`

### 14. CT Ratio Calculator — `ct_ratio_calculator.py`

Selects a standard current-transformer (CT) ratio for a 3-phase load: full-load current, next standard primary rating (125% headroom rule), secondary current, CT loading percentage, meter multiplier, and the maximum secondary lead length that keeps burden within the CT rating. Example: a 200 kW, 415 V, PF 0.85 load (327.3 A) needs a 500/5 A CT running at 65.5% loading, giving 3.27 A secondary and a x100 meter multiplier.

`Secondary current = Primary current x CT secondary / CT primary`

## How to Run

Requires Python 3. No external packages are needed.

```bash
python power_factor_correction.py
python cable_sizing.py
python transformer_load.py
python motor_current_calculator.py
python dg_sizing_calculator.py
python earthing_resistance_calculator.py
python energy_consumption_calculator.py
python voltage_drop_calculator.py
python electrical_unit_converter.py
python three_phase_unbalance_calculator.py
python transformer_efficiency_calculator.py
python lux_lighting_calculator.py
python ups_battery_sizing_calculator.py

python ct_ratio_calculator.py
```

## Why This Toolkit?

In facility and plant maintenance, engineers repeatedly perform the same calculations — capacitor bank sizing, cable selection, transformer loading, motor current, DG sizing for backup power, and earthing design for safety. Automating them in simple, transparent scripts reduces manual errors and saves time, while keeping the formulas visible for learning.

## Roadmap

- Motor starter selection notes

## About the Author

**Sumant Kumar** — Electrical Engineer, Bihar, India. Interests: electrical maintenance, facility operations, power systems, solar energy, and Arduino-based projects. See also my [Solar Power Plant Monitoring](https://github.com/sumant-kumar-eee/solar-power-plant-monitoring) and [Arduino Underground Cable Fault Locator](https://github.com/sumant-kumar-eee/arduino-underground-cable-fault-locator).

- GitHub: https://github.com/sumant-kumar-eee
- LinkedIn: https://www.linkedin.com/in/sumant-kumar-8698633a0/

## License

Open source under the [MIT License](LICENSE). Contributions and suggestions are welcome — please open an issue or a pull request.
