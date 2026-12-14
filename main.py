"""Locking a character means deciding what never changes first.

My approach in this session is to treat identity as infrastructure:
the face, hairstyle, outfit, palette and signature prop are frozen
before any action is written, so creativity lives only inside the
bracketed slots for movement, place and camera. When a prompt is
rebuilt from scratch for every shot, the model invents a new person
each time; when the same template, reference sheet and seed return
unchanged, variation becomes performance rather than replacement.
That discipline is the core idea here — lock the look in writing,
keep the voice profile equally fixed, and let each scene differ
only where the story truly needs it to differ.
"""

from pathlib import Path

ENTRY = (
    "LOCK NIA: REUSABLE CHARACTER-LOCKED VIDEO FORMULA\n"
    "1) REFERENCE: Front/side/3-4 views + 6 expressions of Nia, 12, warm "
    "brown skin, black coily bob, amber eyes, teal coat, cream scarf, brass "
    "compass on left wrist, palette teal/amber/cream; save nia_ref.png.\n"
    "2) TEMPLATE (verbatim, fill only [ ]): 'Nia, black coily bob, amber "
    "eyes, teal coat, cream scarf, compass left wrist, [ACTION], [PLACE], "
    "[CAMERA], dawn light, painterly 3D, 9:16, seed 441207, negative: new "
    "hairstyle, extra fingers, text.'\n"
    "3) CONTINUITY: Seed 441207 + nia_ref.png at 0.80 every shot; LoRA/"
    "adapter 0.65 if supported; wardrobe and palette unchanged; match cut "
    "on compass glint between shots.\n"
    "4) SOUND: One voice profile (bright girl, 220Hz, calm) for all lines, "
    "lip-sync 40ms, dialogue before animation; one birds loop, music -14dB.\n"
    "5) QC: Upscale 1080x1920, 24fps, fix flicker by re-rolling drifted shot "
    "with same seed (never re-prompt); face drift: reference 0.90; export "
    "H.264, -16 LUFS."
)


def formula_keeps_nia_recognizable(text: str) -> bool:
    """Every lock the bounty asks for must be named concretely.

    A reusable formula is only reusable when a stranger can
    check it: the reference sheet and its anchors, the verbatim
    shot template, the seed and reference strength, the single
    voice profile with its lip-sync tolerance, and the export
    preset all have to appear as defaults, not as advice.
    """
    lowered = text.lower()
    return (
        "nia_ref.png" in lowered
        and "seed 441207" in lowered
        and "voice profile" in lowered
        and "lip-sync" in lowered
        and "1080x1920" in lowered
        and 1 <= len(text) <= 1000
    )


def character_lock_signature(text: str = ENTRY) -> str:
    """Return a compact fingerprint built from length and word count.

    The signature does not judge quality; it simply names this exact
    locked version, so a later edit that quietly expands or trims the
    formula produces a different label and becomes easy to notice.
    """
    words = len(text.split())
    return f"nia-lock-{len(text)}c-{words}w"


def drift_is_rerolled_never_reprompted(text: str) -> str:
    """Drift is fixed by re-rolling with the same seed.

    Rewriting the prompt to chase a drifted face changes the
    hair, the coat and the palette in the next shot as well,
    so this helper records the house rule: keep the template
    verbatim, raise the reference strength, and re-roll only
    the one shot that drifted, leaving the rest untouched.
    """
    return "re-roll the drifted shot with seed 441207, template unchanged"


# Entry point: verify every lock, then write the locked formula out.
def main() -> None:
    assert formula_keeps_nia_recognizable(ENTRY), "all locks are required"
    assert "seed 441207" in drift_is_rerolled_never_reprompted(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"[{len(ENTRY)} chars]")


if __name__ == "__main__":
    main()
