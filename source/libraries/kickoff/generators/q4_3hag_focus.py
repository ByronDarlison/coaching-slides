#!/usr/bin/env python3
"""Draw the Q4 3HAG page from the Kick Off 3HAG page, so the team sees the page they already know
(slide standard rule 43). Each Q4 picture uses the matching Kick Off picture, adds annual head count,
replaces key capabilities with "Differentiators (3 to 5)", and moves the date one year later. The team builds its differentiators
before it writes the new 3HAG, so block 3 lists the four from the Activity Fit Map example in every picture. Run from the library folder:
python3 generators/q4_3hag_focus.py"""
import re
from q4_common import ASSETS

# Q4 picture -> the Kick Off picture with the same block highlighted.
SOURCES = {"numbers": "3hag-map-1.svg", "statement": "3hag-map-2.svg",
           "differentiators": "3hag-map-3.svg", "known-for": "3hag-map-4.svg"}
# The four differentiators in q4-activity-fit-map-example.svg.
BUILT = ["A Named Person for 90 Days", "Live in a Day", "One Flat Price", "Standard, Not Custom"]
BULLET = re.compile(r'(<text x="980" y="(?:428|480|532|584)"[^>]*>)•  [^<]*(</text>)')

# The annual 3HAG includes head count. The Kick Off 3HAG stops at the Profit per X example row.
PROFIT_OWNER = re.compile(r'<text x="812\.5" y="740"[^>]*>Allison</text>')
ANNUAL_HEAD_COUNT = (
    '<line x1="62.5" y1="826" x2="875" y2="826" stroke="#e1ded6" stroke-width="2.5"/>'
    '<text x="67.5" y="802" font-size="26.25" font-weight="500" fill="#5b6670" text-anchor="start">Head count</text>'
    '<text x="725" y="802" font-size="31.25" font-weight="700" fill="#20282f" text-anchor="end">70</text>'
    '<text x="812.5" y="802" font-size="25" font-weight="700" fill="#326ab6" text-anchor="middle">Pat</text>'
)

def draw(key):
    """The highlighted Kick Off picture draws its lit block twice, so block 3 may appear more than once."""
    page = (ASSETS / SOURCES[key]).read_text()
    if "Key capabilities (3 to 5)" not in page:
        raise SystemExit(f"{SOURCES[key]} no longer has a 'Key capabilities (3 to 5)' heading")
    page = page.replace("Key capabilities (3 to 5)", "Differentiators (3 to 5)")
    # The new 3HAG is one year further out than the Kick Off example.
    if "December 31, 2029" not in page:
        raise SystemExit(f"{SOURCES[key]} no longer shows 'December 31, 2029'")
    page = page.replace("December 31, 2029", "December 31, 2030")
    seen = [0]
    def swap(match):
        name = BUILT[seen[0] % 4]
        seen[0] += 1
        return f"{match.group(1)}•  {name}{match.group(2)}"
    page = BULLET.sub(swap, page)
    if seen[0] == 0 or seen[0] % 4:
        raise SystemExit(f"{SOURCES[key]}: expected capability lines in fours; found {seen[0]}")
    page, rows = PROFIT_OWNER.subn(lambda match: match[0] + ANNUAL_HEAD_COUNT, page)
    if rows != (2 if key == "numbers" else 1):
        raise SystemExit(f"{SOURCES[key]}: unexpected number of 3HAG targets tables ({rows})")
    return page

for key in SOURCES:
    (ASSETS / f"q4-3hag-focus-{key}.svg").write_text(draw(key))
print("wrote four Q4 3HAG page variants")
