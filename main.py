"""Save the Burnt Rice: A Three-Step Kitchen Rescue — make.fun entry.

Exactly three short numbered steps in English to rescue the edible top
layer of scorched rice: cut the burnt smell, keep charred bits out, and
keep the texture separate rather than mushy.
"""

import os

ENTRY = (
    "1. Turn off the heat, don't stir, lay a slice of white bread on top, "
    "cover, and rest 10 minutes to absorb the burnt smell.\n"
    "2. Spoon only the pale, unburnt top layer into a clean bowl, stopping "
    "well above the crust so no charred bits come along.\n"
    "3. Spread it thin on a plate, fluff with a fork, and let steam escape "
    "for 2 minutes—no added water—so grains stay separate, not mushy."
)


def check_entry(entry):
    """Verify every stated rule before writing the entry out.

    Judge criteria: exactly three short numbered steps that cut the
    burnt smell, exclude charred bits, and keep grains separate.
    """
    REQUIRED_STEPS = 3
    MAX_WORDS_PER_STEP = 30
    lines = entry.strip().split("\n")
    assert len(lines) == REQUIRED_STEPS, (
        f"entry must be exactly {REQUIRED_STEPS} steps, got {len(lines)}"
    )
    for index, line in enumerate(lines, start=1):
        assert line.startswith(f"{index}. "), f"step {index} must be numbered"
        assert len(line.split()) <= MAX_WORDS_PER_STEP, f"step {index} must stay short"
    lowered = entry.lower()
    assert "don't stir" in lowered, "must warn against stirring char in"
    assert "burnt smell" in lowered, "must address cutting the burnt smell"
    assert "top layer" in lowered, "must rescue the edible top layer"
    assert "charred bits" in lowered, "must keep charred bits out"
    assert "not mushy" in lowered, "must keep texture from going mushy"
    assert "no added water" in lowered, "no extra water protects texture"
    return entry


def main():
    entry = check_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
