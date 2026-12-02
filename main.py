import os

PITCH = (
    "One kilo of pizza, 115g of protein, and it eats like a cheat day. "
    "Build it: 400g of dough — bread flour kneaded with Greek yogurt and whey, "
    "for a crust that blisters and crackles — under 120g of rich tomato sugo, "
    "200g of mozzarella pulled into strings, 150g of garlic-herb chicken, "
    "80g of crisped turkey-pepperoni cups and 50g of parmesan snow. "
    "That is exactly 1,000g, and nearly 30g of protein in every quarter. "
    "One tray, 12 minutes in your hottest home oven, all shop-bought: "
    "tonight's dinner, and tomorrow's legendary leftovers."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
