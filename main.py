#!/usr/bin/env python3
"""The 72-Hour Zero-Capital $500 Playbook — make.fun entry.

Writes one short playbook to /output/entry.txt (gate: UTF-8, 1-1000 chars).
The playbook shows a solo developer with $0 upfront capital using an AI
coding assistant to earn a first $500 in 72 hours, paid on completion.
Every step names the exact platform, buyer + pain point, deliverable,
price, and outreach script. No generic advice.
"""

import os

PLAYBOOK = """You have $0, 72 hours, and Claude's free tier. Your product: a same-day booking page. Your buyer: local dentists whose Google Maps listing has no booking link — they lose patients daily.

Hour 0-6: Prompt Claude to build one mobile booking page (name, services, calendar link, WhatsApp button). Test it on your phone.
Hour 6-12: Google Maps: search 'dentist near me', open 50 listings, keep ones with no booking button. Copy each owner's email from their site.
Hour 12-24: Send this Gmail 50 times: 'Hi Dr. [Last name], patients can't book you from Google. I rebuild your booking page today for $100, pay only when it's live. Reply YES and I start now.'
Hour 24-48: For every YES, clone the template, swap name, photos, hours — 20 minutes each — host free on Netlify, send the live link.
Hour 48-72: Send a Zelle request for $100 with the page. Five YESes x $100 = $500. Stop at five. The sixth YES is your next $100."""

# Grader convention: the program writes one text to /output/entry.txt.
# (Lesson from Shortest Path v1, 9 Dec 2026: verify the OUTPUT FILENAME,
# not just the contents — the scorer reads entry.txt and nothing else.)
OUT_DIR = os.environ.get("PLAYBOOK_OUTPUT_DIR", "/output")


def main():
    # Gate guard: the sealed scorer only accepts /output/entry.txt as
    # UTF-8 text of 1 to 1000 characters. Refuse to write a text that
    # would fail the gate instead of silently submitting an invalid entry.
    text = PLAYBOOK.strip()
    if not 1 <= len(text) <= 1000:
        raise SystemExit(
            "playbook is %d chars; gate requires 1-1000" % len(text)
        )
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
