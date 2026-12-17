import os

TEXT = (
    "Velvet Espresso Room Scent\n"
    "Use 500 ml water, 3 tbsp whole coffee beans, lightly cracked, 1 vanilla "
    "pod, split and scraped, 1 tbsp dark brown sugar, 1 tsp cocoa powder, "
    "1 tsp basmati rice, 2 orange-peel strips (5 cm, no pith), 1 cinnamon "
    "stick (5 cm) and a pinch of fine salt.\n"
    "Dry-toast the rice in a small pan for 2 minutes until nutty, add the "
    "rest, and warm on the lowest heat until tiny bubbles rise, never a "
    "rolling boil. Simmer 20 minutes, adding 100 ml hot water if it drops "
    "by a third. Pour into a heatproof bowl for the room; reheat once for "
    "10 minutes later that day.\n"
    "Plush, not sweet: dark coffee softened by creamy vanilla, cocoa and "
    "toasted rice adding a patisserie warmth, cinnamon behind, orange "
    "lifting the edges. Room scent only; never apply to skin."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
