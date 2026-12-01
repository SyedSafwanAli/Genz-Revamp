# Task: clean up the live site's page content into HTML fragments

Input: the raw WordPress page HTML in `tools/data/live-pages/` (about-us, contact-us, privacy-policy, refund-policy, track-your-orders), downloaded from genzjewellery.com.

Output: one clean HTML fragment per page in `tools/content/`, named `about.html`, `contact.html`, `privacy.html`, `refund.html`, `track-faq.html`. Do not edit any other file.

Rules:
- Keep the owner's wording. Do NOT invent, add or "improve" facts, numbers, promises or policies. You may fix obvious typos ("requesst") and broken characters (mojibake such as "�" that should be an en dash, em dash or apostrophe).
- Fragment only: no <html>, <head>, <body>, no inline styles, no classes except those listed below, no scripts, no page builder wrappers, no images, no forms, no buttons, no social icon widgets.
- Use only: <h2>, <h3>, <p>, <ul>, <ol>, <li>, <strong>, <em>, <a href="...">, <section class="block">.
- Wrap each top-level section (each numbered policy section, each about-page section) in <section class="block">.
- Drop the page's own top title (the page template prints it) and the "Last updated" line goes in a first <p class="updated"> (allowed class) if present.
- Emails as mailto: links, phone numbers as tel: links (+923353210988 format).
- about.html: keep the story, the four "What We Stand For" principles as <h3> + <p> each, the "Made for..." section and its bullet list. Drop the "Shop Now" call to action.
- contact.html: only the contact details (address, email, phone, opening time) as a <ul class="contact-list"> (allowed class), one <li> each with a <strong> label. Drop the form.
- track-faq.html: the page has FAQ content (also inside a JSON-LD script). Output ONLY the questions and answers as a list of <details><summary>Question</summary><p>Answer</p></details> (allowed tags here). Drop the JSON-LD and the tracking form.

When finished, print a short list of anything inconsistent you noticed between the pages (for example different email addresses or different delivery times), quoting each.
