"""Single-product Codex prompts to redo on-model photos that did not match their product."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_worn_tasks import PLAN, STYLE, products, ROOT  # noqa: E402
import html

# pid: which images to redo, plus extra emphasis
REDO_ONLY = None
REDO = {
    239: (["model", "close"], "It is a brown leather wrap bracelet: two wraps of woven/plaited brown leather plus one braided brown cord, with sliding knot ties. Show it at a REALISTIC size on a normal male wrist (about 1.5 cm wide per strand, not chunky). "
          "POSE MUST BE NATURAL AND RELAXED: no raised fist, no punching or boxing pose, no hand in front of the face. For the model shot: he sits or stands relaxed, one forearm resting across his body or his hand lightly holding his sleeve cuff, wrist turned so the bracelet faces the camera. "
          "For the close-up: the forearm rests on his knee or on a dark table, fingers relaxed and slightly open, all five fingers anatomically correct, the bracelet in sharp focus."),
    249: (["model", "close"], "It is a solid rigid BANGLE (a closed gold ring, not a chain): polished gold band with black Roman numerals engraved all around and a few tiny crystals."),
    248: (["model", "close"], "It is a solid rigid gold BANGLE (not a chain) with a hinge; on top sits a black pavé swan figure. The swan must be clearly visible."),
    247: (["model", "close"], "It is a thin gold tennis-style bracelet made of a single row of small clear crystals, with ONE square light-violet/pink stone in a crystal halo in the centre. No brown stones."),
    246: (["model", "close"], "It is a very thin delicate chain bracelet (silver-tone) with ONE small round charm in the centre: a round crystal-rimmed disc with a small cut-out cross-shaped motif. No coloured stones."),
    244: (["close"], "The earrings are SQUARE (with slightly rounded corners): flat black onyx squares set in thin gold frames. Not round."),
    243: (["close"], "The pendant is a solid flat BLACK onyx stone (elongated octagon) fully filling its gold frame — the black stone must be visible, not an empty frame. Gold snake chain."),
}

for pid, (which, emphasis) in REDO.items():
    who, where, desc = PLAN[pid]
    name = html.unescape(products[pid]["name"])
    close = {"wrist": "a tight close-up of the wrist and hand", "ears": "a tight close-up of the ear and jawline (hair tucked back)",
             "neck": "a tight close-up of the neck and collarbone (from the chin down)"}[where]
    jobs = []
    if "model" in which:
        jobs.append(f"- `assets/img/worn/p{pid}-model.png`, portrait 4:5: a {who}, framed from the waist up, wearing it on the {where}, the piece clearly visible and in sharp focus. Overwrite the existing file.")
    if "close" in which:
        jobs.append(f"- `assets/img/worn/p{pid}-close.png`, portrait 4:5: {close} of a {who} wearing it; the piece fills the centre of the frame. Overwrite the existing file.")
    text = f"""# Task: redo on-model photo(s) for ONE product: {name}

Use your image generation tool. The attached image(s) show this one product only. Do not edit any other file.

{STYLE}

THE PRODUCT: {desc}. {emphasis}
Look closely at the attached reference and copy it exactly. The previous attempt showed a different bracelet/piece — avoid that.

Make:
{chr(10).join(jobs)}

When done, list the files and say in one line how the piece in your image matches the reference.
"""
    open(os.path.join(ROOT, "frontend", "codex-tasks", f"worn-redo-{pid}.md"), "w", encoding="utf-8", newline="\n").write(text)
    print(pid)
