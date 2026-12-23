# Electrical Maintenance Toolkit

Practical Python calculators and notes for electrical engineers, by **Sumant Kumar** — Electrical Engineer working in electrical maintenance and facility operations.

This repository collects small, easy-to-read tools for the calculations that come up again and again in day-to-day electrical maintenance work. Each script is standalone, uses only the Python standard library, and can be run directly from the command line.

## Tools Included

### 1. Power Factor Correction Calculator — `power_factor_correction.py`

Calculates the capacitor bank size (in kVAR) required to improve power factor from an existing value to a target value for a given load (kW). Poor power factor increases current, losses, and electricity penalties; this tool helps size the correction capacitors.

Formula used:

`Required kVAR = kW x (tan(acos(PF_existing)) - tan(acos(PF_target)))`

### 2. Cable Sizing Basics — `cable_sizing.py`

Estimates the required copper cable size for a given load current, run length, and allowable voltage drop. It checks both current-carrying capacity (using a simplified ampacity table) and voltage drop, and suggests the next standard cable size.

> Note: This is a basic estimation aid for learning and preliminary checks. Final cable selection must follow the applicable standards (for example IS/IEC), installation method, ambient temperature, grouping, and short-circuit requirements.

### 3. Transformer Load Calculation — `transformer_load.py`

Calculates transformer loading percentage, full-load current on HV and LV sides, and the spare capacity available for additional load. Useful for checking whether a distribution transformer is overloaded or can accept a new load.

### 4. 3-Phase Motor Current Calculator — `motor_current_calculator.py`

Calculates the full load current (FLC) of a three-phase induction motor from its rated power (kW or HP), supply voltage, power factor, and efficiency. It also estimates direct-on-line (DOL) and star-delta starting currents. FLC is essential for selecting cables, starters, overload relays, and protective devices.

Formula used:

`I = P / (sqrt(3) x V x PF x efficiency)`

## How to Run

Requires Python 3. No external packages are needed.

```bash
python power_factor_correction.py
python cable_sizing.py
python transformer_load.py
python motor_current_calculator.py
```

Each script prompts for inputs, or you can import its functions into your own code:

```python
from power_factor_correction import required_kvar
print(required_kvar(load_kw=100, pf_existing=0.75, pf_target=0.98))
```

## Why This Toolkit?

In facility and plant maintenance, engineers repeatedly perform the same calculations — capacitor bank sizing, cable selection checks, transformer loading, and motor full load current. Automating them in simple, transparent scripts reduces manual errors and saves time, while keeping the formulas visible for learning.

## Roadmap

- Earthing resistance notes and calculation
- Energy consumption and maximum-demand estimation
- Unit conversions commonly used in electrical maintenance

## About the Author

**Sumant Kumar** — Electrical Engineer, Bihar, India. Interests: electrical maintenance, facility operations, power systems, and Arduino-based projects. See also my [Arduino Underground Cable Fault Locator](https://github.com/sumant-kumar-eee/arduino-underground-cable-fault-locator).

- GitHub: https://github.com/sumant-kumar-eee
- LinkedIn: https://www.linkedin.com/in/sumant-kumar-8698633a0/

## License

Open source under the [MIT License](LICENSE). Contributions and suggestions are welcome — please open an issue or a pull request.
