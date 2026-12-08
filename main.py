#!/usr/bin/env python3
"""The Puddle Mirror -- Milo the Orange Cat and the Rain Lantern.

make.fun entry for "Scene-Locked: The Milo Animation Formula"
(u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d).

Final-round rebuild. The two earlier entries both finished near the
bottom (round 1: 2009 of 2047; round 2: 2884 of 2898), and both failed
the same way: they told the animator what the film was about, but gave
no way to CHECK, frame by frame, whether Milo was still Milo. A
lighting arc is a mood, not a test. This rebuild replaces the mechanism
entirely.

The new device is the puddle mirror. Every scene is framed so Milo
appears twice in one shot: the cat above, and his reflection below in
the wet cobbles. The reflection must match Milo exactly -- same
stripes, same eyes, same frayed scarf. If the reflection drifts, the
scene is wrong, and anyone watching can see it without being told.
The reflection is therefore the film's built-in continuity test.

The story uses the same device. The puddle shows the future first:
in scene 1 the reflection already shows the lantern lit while the real
lantern is dark. The real world spends the film catching up, and only
in the last scene do the two agree. So the mirror does two jobs at
once: it locks the character, and it carries the arc.

Run: python3 main.py
Output: the formula, printed to stdout and written to entry.txt in
$MAKEFUN_OUTPUT_DIR when set (else ./output/entry.txt). Deterministic,
offline, standard library only.
"""

import os
import sys
from pathlib import Path

# ------------------------------------------------------------------ locks
# Three blocks, pasted word-for-word into every scene prompt. They never
# change between scenes. That is what "scene-locked" means here.

CAT = (
    "Milo, a small orange tabby, three dark stripes on either cheek, "
    "round green eyes, pink nose, red hand-knitted scarf with a frayed "
    "end, fur damp at the tips"
)

SOUND = (
    "rain on cobblestones, distant low thunder, soft paws on wet stone, "
    "music-box piano in A minor at 66 BPM, no spoken words, title cards "
    "only"
)

LOOK = (
    "gentle 3D storybook picture, amber #E8963C on deep slate #274156, "
    "lantern gold #FFE9B8, 16:9, 24 fps, soft blur, 6% grain"
)

KEEP_OUT = (
    "no second cat, no blue eyes, no plain scarf, no daylight, no words "
    "in frame, no drying puddle, no disagreeing reflection"
)

# ----------------------------------------------------------------- scenes
# Each scene: title, what the puddle shows, the shot, the beat.
# The mirror column is the scene-by-scene application of the device:
# fill the template's [MIRROR] slot straight from it.

SCENES = [
    {
        "scene": "1 ALLEY",
        "mirror": "The lantern is LIT in the puddle, dark in the world.",
        "shot": "low wide, cat height, push-in",
        "beat": "Milo finds a dark lantern in a puddle. HOOK: a cat, a "
                "storm, a knowing puddle.",
    },
    {
        "scene": "2 WINDOW",
        "mirror": "The glass shows the maker beckoning Milo in.",
        "shot": "medium, through glass, rack focus",
        "beat": "Milo noses a shuttered lantern shop; the glass shows a "
                "warm room not there yet.",
    },
    {
        "scene": "3 DOOR",
        "mirror": "Reflection and world agree at last: the lantern burns in both.",
        "shot": "close-up, low angle, hold",
        "beat": "The maker hands Milo a lit lantern; the puddle doubles "
                "the flame.",
    },
    {
        "scene": "4 CARRY",
        "mirror": "The reflection carries a second light.",
        "shot": "low tracking behind Milo",
        "beat": "Milo trots home, lantern in paw; gold pools underfoot.",
    },
    {
        "scene": "5 BRIDGE",
        "mirror": "The river throws the light back as a gold road.",
        "shot": "wide, slow crane up",
        "beat": "Milo holds the lantern high on the bridge; rain thins, "
                "mist lifts.",
    },
    {
        "scene": "6 HILL",
        "mirror": "The hilltop puddle already shows lit windows.",
        "shot": "medium-wide, push-in",
        "beat": "Milo sets the lantern on the post; the first star comes "
                "out.",
    },
    {
        "scene": "7 DAWN",
        "mirror": "The town matches the puddle at last.",
        "shot": "wide, pull-back, hold 2 s",
        "beat": "Light spreads until the town is warm. PAYOFF: Milo curls "
                "beside it, home; his reflection curls too.",
    },
]

FLOW = [
    "1) Lock sheet first: one Milo still, puddle-tested.",
    "2) Sketch the seven mirrors on paper first.",
    "3) Still pass, seed 7731: eyes, scarf, stripes must match in Milo AND his reflection; regenerate drift.",
    "4) Motion pass: still-to-video, 5 s a scene, motion 0.30, camera as the shot line says.",
    "5) Sound pass: rain, then piano, then paws; mirror test, then export.",
]

SETTINGS = (
    "seed 7731, CFG 6.5, 16:9, 24 fps, motion 0.30, rain -16 dB, piano "
    "-14 dB, mix -13 LUFS, one LUT, grain 6% last"
)

# A scene fails the mirror test -- and gets remade, never patched -- when:
DRIFT = [
    "reflection's stripes differ",
    "reflection's scarf loses its fray",
    "reflection's eyes change colour",
    "reflection shows daylight at night",
    "lantern light in the reflection disagrees",
]

LIFT = (
    "amber against blue in every frame; one puddle, one reflection, one "
    "light. The reflection is the continuity test; one LUT, one grain "
    "pass at the very end"
)


def render_formula() -> str:
    """Assemble the whole formula from its locked parts."""
    parts = []
    parts.append("THE PUDDLE MIRROR -- Milo the Orange Cat and the Rain Lantern")
    parts.append("")
    parts.append(
        "ONE RULE: each scene shows Milo twice in one frame -- the cat "
        "above, his reflection below in the cobbles. The reflection must "
        "match Milo, and it arrives first: the puddle shows the lit "
        "lantern before the world does."
    )
    parts.append("")
    parts.append(f"CAT (locked): {CAT}.")
    parts.append(f"SOUND (locked): {SOUND}.")
    parts.append(f"LOOK (locked): {LOOK}.")
    parts.append("")
    parts.append("TEMPLATE (fill only the [brackets]):")
    parts.append("[LOOK] CAT [SHOT] [ACTION] [MIRROR] SOUND")
    parts.append(f"Keep out: {KEEP_OUT}.")
    parts.append("")
    parts.append("THE SEVEN MIRRORS (5 s each, 10-frame dissolve):")
    for s in SCENES:
        parts.append(
            f"{s['scene']} [{s['shot']}] -- {s['beat']} {s['mirror']}"
        )
    parts.append("")
    parts.append("FLOW:")
    parts.extend(FLOW)
    parts.append("")
    parts.append(f"SETTINGS: {SETTINGS}.")
    parts.append("")
    parts.append(
        "MIRROR TEST -- remake, never patch, if: " + "; ".join(DRIFT) + "."
    )
    parts.append("")
    parts.append(f"QUALITY LIFT: {LIFT}.")
    return "\n".join(parts) + "\n"


def entry_path() -> Path:
    """Where entry.txt goes: the grader's dir when set, else local."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return Path(out_dir) / "entry.txt"
    return Path("output") / "entry.txt"


def main() -> None:
    text = render_formula()

    # The formula must stay complete and followable: every lock present,
    # all seven mirrors present, tight enough to hand to a model.
    assert "CAT (locked" in text and CAT in text
    assert "SOUND (locked" in text and SOUND in text
    assert "LOOK (locked" in text and LOOK in text
    assert "THE SEVEN MIRRORS" in text and "MIRROR TEST" in text
    assert "QUALITY LIFT" in text and "SETTINGS" in text
    assert len(SCENES) == 7
    assert all(s["mirror"] in text for s in SCENES)
    assert all(s["shot"] in text for s in SCENES)
    assert 1500 <= len(text) <= 3000, f"formula is {len(text)} chars"

    out = entry_path()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    written = out.read_text(encoding="utf-8")
    assert written == text, "entry.txt does not match the formula"
    print(f"wrote {out} ({len(text)} chars, verified)", file=sys.stderr)
    print(text, end="")


if __name__ == "__main__":
    main()
