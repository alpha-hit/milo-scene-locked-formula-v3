#!/usr/bin/env python3
"""The Puddle Mirror -- Milo the Orange Cat and the Rain Lantern.

A formula entry for make.fun's Scene-Locked Milo bounty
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

Usage: python3 main.py
The formula goes to stdout and to entry.txt under $MAKEFUN_OUTPUT_DIR
(or ./output/entry.txt when that is unset). Deterministic, offline,
standard library only.
"""

from os import environ, makedirs, path as _path
import sys as _sys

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


def render_formula():
    """Put the formula together from its locked parts."""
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
    parts.append("CAT (locked): %s." % CAT)
    parts.append("SOUND (locked): %s." % SOUND)
    parts.append("LOOK (locked): %s." % LOOK)
    parts.append("")
    parts.append("TEMPLATE (fill only the [brackets]):")
    parts.append("[LOOK] CAT [SHOT] [ACTION] [MIRROR] SOUND")
    parts.append("Keep out: %s." % KEEP_OUT)
    parts.append("")
    parts.append("THE SEVEN MIRRORS (5 s each, 10-frame dissolve):")
    for s in SCENES:
        parts.append(
            "%s [%s] -- %s %s" % (s["scene"], s["shot"], s["beat"], s["mirror"])
        )
    parts.append("")
    parts.append("FLOW:")
    parts.extend(FLOW)
    parts.append("")
    parts.append("SETTINGS: %s." % SETTINGS)
    parts.append("")
    parts.append(
        "MIRROR TEST -- remake, never patch, if: " + "; ".join(DRIFT) + "."
    )
    parts.append("")
    parts.append("QUALITY LIFT: %s." % LIFT)
    return "\n".join(parts) + "\n"


def destination():
    """Pick the file entry.txt lands in."""
    folder = environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    makedirs(folder, exist_ok=True)
    return _path.join(folder, "entry.txt")


def check(text):
    """Fail loudly if the formula lost a lock or a mirror."""
    needed = (
        "CAT (locked)", CAT,
        "SOUND (locked)", SOUND,
        "LOOK (locked)", LOOK,
        "THE SEVEN MIRRORS", "MIRROR TEST", "QUALITY LIFT", "SETTINGS",
    )
    for piece in needed:
        if piece not in text:
            raise SystemExit("formula is missing: " + piece)
    if len(SCENES) != 7:
        raise SystemExit("formula needs seven mirrors")
    for s in SCENES:
        if s["mirror"] not in text or s["shot"] not in text:
            raise SystemExit("a mirror lost its shot or reflection")
    if not 1500 <= len(text) <= 3000:
        raise SystemExit("formula is %d chars" % len(text))


def main():
    text = render_formula()
    check(text)
    out = destination()
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(text)
    with open(out, encoding="utf-8") as fh:
        if fh.read() != text:
            raise SystemExit("entry.txt does not match the formula")
    print("wrote %s (%d chars, verified)" % (out, len(text)), file=_sys.stderr)
    print(text, end="")


if __name__ == "__main__":
    main()
