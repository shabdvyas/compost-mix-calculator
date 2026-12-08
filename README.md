# Compost Mix Calculator

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Working-brightgreen)

Get the perfect green-to-brown mix for your compost pile, with a carbon-to-nitrogen ratio check.

## Features

- Calculates your pile's C:N ratio from real material values (10 common materials)
- Green-to-brown ratio and plain-English advice on fixing an unbalanced pile
- Ideal range is 25-35:1; the calculator tells you exactly what to add
- Troubleshooting guide for smelly, dry, wet or fly-prone compost

## How to Run

```bash
python3 compost_mix_calculator.py
```

Requires Python 3.8+ and no extra packages (standard library only).

## Example Output

```
=== Compost Mix Calculator ===

1. Calculate my compost mix
2. View materials
3. Troubleshooting guide
0. Exit
Choose an option: 1

--- Compost Mix Calculator ---
Material name (or 'done'): kitchen scraps
Weight in kg: 5
Material name (or 'done'): dry leaves
Weight in kg: 10
Material name (or 'done'): done

Greens: 5.0 kg | Browns: 10.0 kg
Green-to-brown ratio: 1:2.0
Overall C:N ratio: 46.7:1 (ideal is about 30:1)
Too much brown (too much carbon). Add greens like kitchen scraps or grass clippings to speed things up.
```

## Author

Shabd Vyas
