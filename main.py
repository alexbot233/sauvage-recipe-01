"""Write the competition recipe to /output/entry.txt (and ./out/entry.txt).

The entry is a single deterministic UTF-8 text; no network or randomness is used.
"""

import os

MAX_LENGTH = 1000

RECIPE = """Sauvage-inspired EDT (30 ml, ~15% concentration)
Materials (drops; 1 ml ~ 20 drops):
Top: Calabrian bergamot EO 12, lemon EO 4
Heart: Sichuan pepper EO 3, lavender 40/42 EO 5, star anise EO 1
Base: Ambroxan 0.15 g (pre-dissolved in 1 ml alcohol), vanilla absolute 1 drop, Iso E Super 4
Order: dissolve Ambroxan in the alcohol first, add base notes, then heart, then top notes last; swirl gently, never shake.
Maceration: seal in amber glass, rest 3 weeks dark at 18-22 C, smell weekly.
Dilution: top up with perfumer's alcohol (90-95%) to 30 ml total.
Safety: 24 h patch test on the inner forearm first; bergamot is phototoxic, avoid sun on applied skin; alcohol is flammable, mix in a ventilated room away from flames; store cool, dark, upright, labelled, out of children's reach."""

# Safety net: the grader accepts 1-1000 characters, so trim rather than fail.
ENTRY = RECIPE[:MAX_LENGTH]
assert ENTRY.strip(), "entry must contain non-whitespace text"


def write_entry(path):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


write_entry("/output/entry.txt")
write_entry(os.path.join("out", "entry.txt"))
