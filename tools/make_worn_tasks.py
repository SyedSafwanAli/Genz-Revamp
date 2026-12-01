"""Write Codex prompts for on-model product photos (design B campaign style), in 3 batches."""
import json, os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
products = {p["id"]: p for p in json.load(open(os.path.join(ROOT, "tools/data/products.json"), encoding="utf-8"))}

# id: (model, where it is worn, extra note)
PLAN = {
    250: ("woman", "wrist", "delicate gold chain bracelet with smoky-brown rectangular stones and an oval centre stone ringed with tiny crystals"),
    249: ("woman", "wrist", "gold bangle with black Roman numerals and small crystals"),
    248: ("woman", "wrist", "gold bangle with a black pavé swan on top"),
    247: ("woman", "wrist", "gold tennis-style bracelet with a square violet stone"),
    246: ("woman", "wrist", "very thin gold chain bracelet with one small round charm"),
    245: ("woman", "ears", "round gold stud earrings with a crystal rim"),
    244: ("woman", "ears", "square black onyx stud earrings in gold frames"),
    243: ("man", "neck", "black onyx rectangle pendant on a gold snake chain"),
    242: ("woman", "neck", "round gold pendant with a crystal rim on a fine gold chain"),
    241: ("woman", "neck", "small black pavé swan pendant on a fine gold chain"),
    240: ("woman", "neck", "square green emerald pendant on a gold snake chain"),
    239: ("man", "wrist", "brown braided leather wrap bracelet"),
    237: ("man", "neck", "round silver coin pendant with Arabic calligraphy on a black cord"),
    236: ("man", "neck", "round dark-silver coin pendant with Arabic calligraphy on a black cord"),
    234: ("man", "neck", "silver Zulfiqar sword pendant on a fine silver chain"),
    233: ("man", "wrist", "thick silver twisted rope chain bracelet"),
    232: ("man", "neck", "silver rope chain necklace"),
    231: ("man", "wrist", "flat silver snake chain bracelet"),
    230: ("man", "neck", "flat silver snake chain necklace"),
    229: ("man", "wrist", "silver foxtail chain bracelet"),
    228: ("man", "neck", "silver foxtail chain necklace"),
}
BATCHES = [[250, 249, 248, 247, 246, 245, 244], [243, 242, 241, 240, 239, 237, 236], [234, 233, 232, 231, 230, 229, 228]]

STYLE = """Style for EVERY image (matches the brand's homepage campaign): dark charcoal / black seamless studio backdrop,
dramatic but soft studio lighting with a gentle rim light, high contrast, editorial fashion-magazine quality, real photo look.
Models are young South Asian (Pakistani), 18–26, confident and calm. Modest styling: women wear black high-neck long-sleeve tops,
men wear black or charcoal t-shirts or knitwear. No text, no logos, no watermarks, no props, no other jewellery than the piece described.

The jewellery must match its reference photo EXACTLY: same shape, metal colour (gold or silver), stones, chain type, charm and
proportions, shown at a realistic small size on the body. Do not invent a different design. If the piece has Arabic calligraphy,
keep the calligraphy small and identical in layout to the reference; do not add new writing."""

for n, batch in enumerate(BATCHES, 1):
    lines = []
    refs = []
    for k, pid in enumerate(batch, 1):
        who, where, desc = PLAN[pid]
        name = html.unescape(products[pid]["name"])
        refs.append(f"assets/img/original/p{pid}.webp")
        close = {"wrist": "a tight close-up of the wrist and hand", "ears": "a tight close-up of the ear and jawline (hair tucked back)",
                 "neck": "a tight close-up of the neck and collarbone (from the chin down)"}[where]
        lines.append(f"""### {k}. {name} (reference image #{k}: `{refs[-1]}`)
The piece: {desc}.
a) `assets/img/worn/p{pid}-model.png`, portrait 4:5: a {who}, framed from the waist up, wearing it on the {where}; the piece clearly visible and in focus.
b) `assets/img/worn/p{pid}-close.png`, portrait 4:5: {close} of a {who} wearing it; the piece fills the centre of the frame.""")
    text = f"""# Task: on-model photos for Gen Z Jewellery product pages (batch {n} of 3)

Use your image generation tool. Make TWO images per product below and save each as PNG at the exact path given
(create the folder `assets/img/worn/` if needed). Do not edit or delete any other file.

{STYLE}

The reference photos are attached in the same order as the numbered products.

{chr(10).join(lines)}

When done, list every file you created with its pixel size, and note any product you could not match faithfully.
"""
    path = os.path.join(ROOT, "frontend", "codex-tasks", f"worn-batch{n}.md")
    open(path, "w", encoding="utf-8", newline="\n").write(text)
    open(path.replace(".md", ".refs"), "w", encoding="utf-8").write(" ".join(refs))
    print(path)
