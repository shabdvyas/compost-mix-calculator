#!/usr/bin/env python3
"""Compost Mix Calculator - get the perfect green-to-brown mix for compost.

Enter what you have (greens like kitchen scraps and grass, browns like dry
leaves and cardboard) and get the carbon-to-nitrogen ratio, plus advice on
fixing a pile that is too wet, too dry or too smelly.
"""

# Carbon-to-nitrogen ratio of common compost materials.
MATERIALS = {
    "kitchen scraps": ("green", 20),
    "grass clippings": ("green", 20),
    "fresh manure": ("green", 15),
    "coffee grounds": ("green", 20),
    "dry leaves": ("brown", 60),
    "straw": ("brown", 80),
    "cardboard": ("brown", 350),
    "sawdust": ("brown", 400),
    "wood chips": ("brown", 400),
    "newspaper": ("brown", 175),
}

IDEAL_CN = 30


def calculate_cn(items):
    """Weighted average C:N ratio from a list of (material, kg) pairs."""
    total_weight = sum(weight for _, weight in items)
    if total_weight == 0:
        return None
    weighted = sum(MATERIALS[name][1] * weight for name, weight in items)
    return weighted / total_weight


def advice(ratio):
    if ratio is None:
        return "Add some material first."
    if 25 <= ratio <= 35:
        return ("Perfect! Your pile is in the ideal 25-35 range and should "
                "heat up nicely.")
    if ratio < 25:
        return ("Too much green (too much nitrogen). Add browns like dry "
                "leaves or cardboard to stop smells and slime.")
    return ("Too much brown (too much carbon). Add greens like kitchen "
            "scraps or grass clippings to speed things up.")


def show_materials():
    print("\n--- Compost Materials (C:N ratio) ---")
    for name, (kind, cn) in sorted(MATERIALS.items(), key=lambda x: x[1][1]):
        print(f"  {name}: {kind}, C:N {cn}:1")


def calculator_flow():
    print("\n--- Compost Mix Calculator ---")
    print("Enter materials and weights in kg. Type 'done' when finished.")
    show_materials()
    items = []
    while True:
        name = input("\nMaterial name (or 'done'): ").strip().lower()
        if name == "done":
            break
        if name not in MATERIALS:
            print("Unknown material - pick one from the list above.")
            continue
        try:
            weight = float(input("Weight in kg: ").strip())
        except ValueError:
            print("Weight must be a number.")
            continue
        if weight <= 0:
            print("Weight must be more than zero.")
            continue
        items.append((name, weight))
    if not items:
        print("No materials entered.")
        return
    greens = sum(w for n, w in items if MATERIALS[n][0] == "green")
    browns = sum(w for n, w in items if MATERIALS[n][0] == "brown")
    ratio = calculate_cn(items)
    print(f"\nGreens: {greens:.1f} kg | Browns: {browns:.1f} kg")
    if browns:
        print(f"Green-to-brown ratio: 1:{browns / greens:.1f}" if greens else "All browns")
    print(f"Overall C:N ratio: {ratio:.1f}:1 (ideal is about 30:1)")
    print(advice(ratio))
    print("Tip: keep the pile as damp as a wrung-out sponge and turn it weekly.")


def troubleshoot():
    print("\n--- Compost Troubleshooting ---")
    problems = {
        "smelly": "Too much green or too wet. Add dry browns and turn the pile.",
        "not heating": "Too much brown or too dry. Add greens and water lightly.",
        "too dry": "Sprinkle water while turning until it feels like a damp sponge.",
        "too wet": "Add dry browns, turn the pile and cover it from rain.",
        "flies": "Bury kitchen scraps under browns so flies cannot reach them.",
    }
    for problem, fix in problems.items():
        print(f"  {problem}: {fix}")


def main():
    print("=== Compost Mix Calculator ===")
    print("Build a compost pile that actually works.")
    while True:
        print("\n1. Calculate my compost mix")
        print("2. View materials")
        print("3. Troubleshooting guide")
        print("0. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            calculator_flow()
        elif choice == "2":
            show_materials()
        elif choice == "3":
            troubleshoot()
        elif choice == "0":
            print("Happy composting!")
            break
        else:
            print("Invalid choice - try 1, 2, 3 or 0.")


if __name__ == "__main__":
    main()
