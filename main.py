"""Pitch the 1 kg High-Protein Pizza.

Writes one short pitch (1-600 characters, UTF-8, not only whitespace)
for a 1 kg high-protein pizza to /output/entry.txt.

The pitch names the ingredients and amounts that carry a whole kilo
of pizza to a genuinely high protein count, sells the eating, and stays
practical for an ordinary home cook with a home oven.
"""

from pathlib import Path

PITCH = (
    "One kilo of pizza. Zero guilt, all gain. Start with a "
    "two-ingredient dough: 250g self-raising flour kneaded with 400g "
    "Greek yoghurt, already 40g of protein before a topping lands. "
    "Spread tomato passata, then load 300g shredded chicken breast, "
    "150g reduced-fat mozzarella and a handful of spinach. That is "
    "over 130g of protein in a whole kilo, about 33g a slice. Bake "
    "15 minutes at 220C until the crust is golden and the cheese "
    "bubbles. Crispy base, saucy middle, cheesy pull: it eats like a "
    "takeaway and lifts like a gym meal. Tonight, bake the kilo."
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate(text: str) -> None:
    """Enforce the competition gate: 1-600 chars, UTF-8, not blank."""
    if not text.strip():
        raise ValueError("pitch must not be only whitespace")
    if not 1 <= len(text) <= 600:
        raise ValueError(f"pitch is {len(text)} characters, must be 1-600")
    text.encode("utf-8")  # raises if not valid UTF-8


def main() -> None:
    validate(PITCH)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(PITCH, encoding="utf-8")
    print(f"Wrote {len(PITCH)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
