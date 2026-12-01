# Task: SEO copy for the Gen Z Jewellery site (write ONE JSON file)

Write `tools/content/seo.json` (UTF-8, valid JSON). Do not edit any other file.

## The store (facts you may use — use NOTHING else as a fact)
- Gen Z Jewellery, Karachi, Pakistan. Online store selling affordable fashion jewellery for young people (Gen Z).
- Products (21): gold-tone and silver-tone pieces — chain bracelets, bangles (Roman numeral bangle, swan bangle), tennis-style bracelet,
  stud earrings (onyx square studs, round studs), pendant necklaces (black onyx, green emerald-colour stone, swan, round crystal pendant),
  men's stainless steel chains (rope, snake, foxtail) and chain bracelets, a brown leather braided bracelet, and Islamic pendants
  (Allah / Ayatul Kursi pendant, Ya Hussain / Naad-e-Ali pendant, Zulfiqar sword pendant chain).
- Prices: Rs 400 to Rs 1,380 (sale prices); most items are on sale (10%–60% off).
- Cash on Delivery all over Pakistan; EasyPaisa also accepted. Free delivery; delivery in 3–5 working days.
- Returns within 7 days of delivery for unused, unworn items in original packaging; damaged/wrong items reported within 48 hours are replaced or refunded.
- Gift packaging (velvet pouch, gift box, premium box) and a free note card are available at checkout.
- WhatsApp support: 0335 3210988.

## Hard rules
- Do NOT invent facts: no claims about gold purity/karat, real silver, hallmarks, "925", hypoallergenic, waterproof, lifetime warranty,
  tarnish-proof, number of customers, awards, reviews, ratings, stores, or delivery times other than above. Stainless steel may only be
  mentioned for the men's chains/bracelets and Islamic pendants. Say "gold-tone" / "silver-tone", never "gold" or "silver" jewellery as material.
- No medical/spiritual promises about Islamic pendants; describe them respectfully as faith-inspired jewellery.
- Natural, helpful English for Pakistani shoppers (you may use common terms like "Eid", "mehndi", "nikkah" as occasions). No keyword stuffing;
  each target keyword at most 2–3 times per page. Every page's text must be unique (no copy-paste between categories).
- Care advice must be general and safe (keep away from water, perfume and sweat; store separately in a pouch; wipe with a soft dry cloth).

## JSON shape
{
  "home": { "title": "...", "meta": "...", "h2": "...", "body_html": "...", "faq": [ {"q": "...", "a": "..."} ] },
  "shop": { "title": "...", "meta": "...", "intro": "...", "body_html": "...", "faq": [...] },
  "categories": {
    "<key>": { "title": "...", "meta": "...", "h1": "...", "intro": "...", "body_html": "...", "faq": [...] }
  },
  "care": { "gold-tone": "...", "silver-tone": "...", "leather": "..." }
}

- "title": <= 60 characters, include the main keyword + "Gen Z Jewellery" where it fits (e.g. "Women's Jewellery Online in Pakistan | Gen Z Jewellery").
- "meta": 140–158 characters, a compelling description with the keyword and "Cash on Delivery".
- "intro": 1–2 sentences (max 45 words) shown under the H1.
- "body_html": 180–280 words of HTML using only <h2>, <h3>, <p>, <ul>, <li>, <strong>; 2–3 short sections such as how to choose / style ideas /
  occasions / care. Use <h2> for section titles. No links, no images.
- "faq": 3 or 4 questions with short answers (max 45 words each), plain text, useful and truthful (delivery, payment, returns, choosing size/style, care).
- "home.body_html": 220–320 words: what Gen Z Jewellery is, what you can shop (mention the categories), why order (COD, free delivery, returns, gift packaging).
- "care": 2–3 sentences each, plain text.

Category keys and their main keyword:
- "new": new arrivals jewellery Pakistan
- "women": women's jewellery online Pakistan
- "men": men's jewellery / chains for men Pakistan
- "islamic": Islamic jewellery / Islamic pendant Pakistan (Allah, Ayatul Kursi, Naad-e-Ali, Zulfiqar)
- "necklaces": pendant necklaces Pakistan
- "chains": chains for men (rope, snake, foxtail)
- "bracelets": bracelets for women and men Pakistan
- "bangles": bangles online Pakistan
- "earrings": stud earrings Pakistan
- "gemstone": gemstone-style jewellery (onyx, emerald-colour stones) — describe as "stone" pieces, no claims they are genuine gems
- "under999": jewellery under Rs 1,000
- "sale": jewellery sale Pakistan

When done, print one line: OK and the number of categories written.
