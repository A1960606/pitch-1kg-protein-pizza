import os

PITCH = (
    "One kilo of pizza, a full 115g of protein, zero compromise. "
    "A 400g high-protein dough — bread flour kneaded with Greek yogurt and whey — "
    "blistered in your hottest home oven until the crust crackles. "
    "Then 120g rich tomato sugo, 200g mozzarella, 150g garlic-herb chicken, "
    "80g turkey pepperoni and 50g parmesan snow: exactly 1,000g, every gram counted. "
    "Each quarter eats like a proper Friday-night pizza — crisp, saucy, stretchy — "
    "yet lands nearly 30g of protein. Bake it tonight: one tray, 12 minutes, "
    "shop-bought ingredients, no special kit, leftovers that reheat like a dream."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
