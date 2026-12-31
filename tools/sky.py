"""Draw the Line 13 tickets from Waypoint's timetable and the sky in the header."""

import argparse
import json
import re
import xml.etree.ElementTree as ET
from collections import Counter
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TICKETS = ROOT / "assets" / "line-13"
LINK = "https://0xaell.github.io/Waypoint/#ride/"

# A little woodcut of the first stop on each ride, drawn in a 72 × 72 square.
# The keys are Waypoint catalogue numbers. They survive a change in set order.
PLATES = {
    119: ("89c4e5", """
      <path d="M23 72Q42 58 33 32M33 36 23 20M32 35 16 36M34 34 49 20M33 32V13M33 34 50 37"/>
      <g fill="none"><circle cx="33" cy="32" r="18" stroke-dasharray="1 3"/>
        <circle cx="33" cy="32" r="14" stroke-dasharray="2 2"/>
        <path d="M25 65 14 51M30 63 47 54M53 22 61 12M56 8 61 12 66 11"/>
      </g>"""),
    68: ("ffc06b", """
      <path d="M1 68H72M14 68V51H66V68M39 34V64H44V34Z"/>
      <circle cx="41" cy="26" r="15"/>
      <path fill="none" stroke="#101b35" stroke-width="3" d="M41 16V26L49 31M18 57H63M27 54V62M37 54V62M48 54V62M57 54V62"/>
      <path d="M3 46H60L69 51H5Z"/>"""),
    1: ("f3999e", """
      <path d="M-3 72 15 49 24 53 29 30 36 23 31 60 25 72ZM41 72 48 42 59 51 67 36 76 60V72Z"/>
      <path fill="#ffdb96" d="M43 25 48 18 54 25 48 30ZM21 33 16 29 20 24ZM63 24 66 17 69 23Z"/>
      <path stroke="#0f1a32" fill="none" d="M28 53 33 32M49 67 50 49 56 53"/>"""),
    41: ("adbded", """
      <path d="M-6 72 19 36 24 41 41 13 64 47 71 36 85 69Z"/>
      <path fill="#152039" stroke="none" d="M38 26 19 61 34 45 40 47 48 39 62 52 41 18 43 31 37 34Z"/>
      <path fill="none" stroke="#ebbc7f" d="M4 33Q36 65 71 44M18 39 14 43M27 44 25 49M58 47 61 53"/>"""),
    78: ("8cdbce", """
      <path fill="none" stroke-width="3" d="M31 70Q18 22 37 22 49 22 49 31M33 66 14 44M31 63 41 54"/>
      <path fill="#fff7dd" d="M48 30Q45 40 52 49L57 41 62 43Q57 31 48 30ZM46 31Q34 37 37 47L44 42Z"/>
      <path d="M4 64 4 48 11 60 15 58 21 72H3Z M49 72 62 52 64 63 68 59 73 71Z"/>"""),
    101: ("68c1d3", """
      <path d="M5 53Q34 61 69 50L59 63H19ZM15 46Q31 31 33 9V46ZM37 17V47H58ZM34 11V57"/>
      <path fill="none" d="M0 68Q10 62 20 68T40 68T60 68T80 68M45 16 51 19M50 19 59 13"/>
      <path fill="#132240" stroke="none" d="M21 44 31 29V44ZM39 28 52 45H39Z"/>"""),
    79: ("a89fea", """
      <ellipse cx="37" cy="39" rx="32" ry="8" transform="rotate(-28 37 39)" fill="none"/>
      <circle cx="37" cy="39" r="17"/>
      <path fill="#201d3f" stroke="none" d="M22 37Q38 19 52 42 34 58 22 37Z"/>
      <circle cx="37" cy="39" r="5" fill="#ffda82"/><circle cx="63" cy="15" r="3"/>
      <path stroke="#ffdb86" d="M12 58 61 30"/>"""),
    23: ("c59bea", """
      <path d="M4 34H26V53H4ZM43 48H64V65H43ZM3 8H68M9 9V34M22 9V34M47 8V48M59 8V48"/>
      <path fill="#1b1731" stroke="none" d="M8 38H22V49H8ZM46 51H61V62H46Z"/>
      <path fill="none" stroke="#ffc768" d="M15 42V46M53 54V59"/>"""),
    63: ("efad99", """
      <path d="M-4 47H14L30 25 33 29 17 52H-4ZM77 47H61L47 27 43 31 57 52H77ZM10 34V69H14V34ZM60 34V69H64V34Z"/>
      <path fill="none" d="M0 63H34M19 67H48M53 63H77M1 42 12 34 26 31M48 32 62 34 75 43"/>
      <path d="M36 18Q30 10 24 12 30 9 36 15 42 8 48 11 40 11 36 18Z"/>"""),
    116: ("ffc885", """
      <path d="M5 52 18 60H52L68 48 38 52 16 45 29 57Z"/>
      <path fill="none" d="M10 63H31M40 64H57M26 68H48M34 43V30H42V45Z"/>
      <path fill="#fff6b5" d="M39 7Q22 25 38 27 46 26 42 18 38 15 39 7Z"/>"""),
    4: ("ff8855", """
      <path d="M4 72V55L13 46V29H23V48L29 52V72ZM34 72V45L46 35V25H59V40L66 46V72Z"/>
      <path stroke="#ffcc70" fill="#ffe79f" d="M17 24Q9 20 18 12L19 17 23 14Q23 23 17 24ZM51 21Q41 18 51 5L52 14 58 10Q59 19 51 21Z"/>
      <path stroke="none" fill="#18142a" d="M12 69V60Q17 53 22 60V69ZM45 69V54Q51 44 57 54V69Z"/>"""),
    7: ("efb5b2", """
      <path d="M49 13A23 23 0 1 0 62 50A25 25 0 0 1 49 13Z"/>
      <path d="M-1 72 8 53 5 55 13 35 21 55 17 52 28 72ZM48 72 60 51 56 53 64 34 73 55 68 52 78 72Z"/>
      <path fill="#ffdc8a" d="M35 71Q30 67 37 57V65L42 61Q44 70 35 71Z"/>"""),
}


def chart(points):
    """Fit a line from the header into the left side of the ticket without stretching it."""
    xs, ys = zip(*points)
    cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    scale = min(134 / (max(xs) - min(xs)), 54 / (max(ys) - min(ys)))
    stops = [(94 + (x - cx) * scale, 64 + (y - cy) * scale) for x, y in points]
    line = ' '.join(f'{x:.1f},{y:.1f}' for x, y in stops)
    parts = [f'<polyline points="{line}" fill="none" stroke="#9eb3d1" stroke-width="1.25"/>']
    for x, y in stops[1:]:
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.4" fill="#eef8ff"/>')
    x, y = stops[0]
    parts.append(f'<path transform="translate({x:.1f} {y:.1f})" fill="#ffd480" '
                 'd="M0-10 2-2 9 0 2 2 0 10-2 2-9 0-2-2Z"/>')
    return '\n    '.join(parts)


def ticket(number, name, time, first, points):
    ink, engraving = PLATES[first]
    title = escape(name)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="300" height="156" viewBox="0 0 300 156">
  <title>{number:02} · {title} · {time}</title>
  <defs>
    <radialGradient id="sky" cx="82%" cy="65%" r="88%">
      <stop stop-color="#{ink}" stop-opacity=".4"/><stop offset=".42" stop-color="#283456"/>
      <stop offset="1" stop-color="#0c1427"/>
    </radialGradient>
    <clipPath id="paper">
      <path d="M10 1H290Q299 1 299 10V100A10 10 0 0 0 299 120V146Q299 155 290 155H10Q1 155 1 146V120A10 10 0 0 0 1 100V10Q1 1 10 1Z"/>
    </clipPath>
  </defs>
  <g clip-path="url(#paper)">
    <rect width="300" height="156" fill="#0c1427"/>
    <rect width="300" height="110" fill="url(#sky)"/>
    <path fill="#0c1427" opacity=".7" d="M0 86 58 102 132 96 174 85 210 97 270 83 300 88V112H0Z"/>
    <g fill="#{ink}" stroke="#{ink}" stroke-width="1.7" stroke-linejoin="round"
       stroke-linecap="round" transform="translate(197 34)">{engraving}
    </g>
    {chart(points)}
    <path d="M16 110H284" stroke="#d0b483" stroke-dasharray="3 5"/>
    <g font-family="ui-monospace, monospace" font-size="15" fill="#ffdda2">
      <text x="18" y="23" letter-spacing="2">LINE 13 · {number:02}</text>
      <text x="280" y="23" text-anchor="end">{time}</text>
    </g>
    <text x="18" y="141" font-family="Georgia, serif" font-size="23" fill="#fff4da">{title}</text>
    <path d="M262 133H280M273 126 280 133 273 140" stroke="#ffda92" stroke-width="2" fill="none"/>
  </g>
</svg>
"""


def render(waypoint):
    album = waypoint / "game/src/album"
    sets = json.loads((album / "sets.json").read_text(encoding="utf-8"))
    tracks = json.loads((album / "list.json").read_text(encoding="utf-8"))
    actual = Counter(stop for ride in sets for stop in ride["tracks"])
    if actual != Counter(track["number"] for track in tracks) or any(n != 1 for n in actual.values()):
        raise ValueError("Every catalogue number must appear exactly once")

    svg = ET.parse(ROOT / "assets/profile-header.svg")
    lines = svg.findall(".//{*}g[@id='routes']/{*}polyline")
    timetable = (waypoint / "docs/journeys.md").read_text(encoding="utf-8")
    times = dict(re.findall(r"^\| \[([^\]]+)\]\(#set-\d+\) \| \d+ \| (\d+:\d+) \|", timetable, re.M))
    if len(sets) != len(lines) or len(sets) != len(times):
        raise ValueError("The timetable, routes and header must have the same number of sets")

    links = []
    files = {}
    for n, (ride, line) in enumerate(zip(sets, lines), 1):
        name, stops = ride["name"], ride["tracks"]
        points = [tuple(map(int, point.split(","))) for point in line.attrib["points"].split()]
        if len(stops) != len(points):
            raise ValueError(f"{name} has {len(stops)} stops but {len(points)} stars")
        url = LINK + ".".join(map(str, stops))
        if f"({url})" not in timetable:
            raise ValueError(f"{name} has no matching ride in the timetable")
        filename = TICKETS / f"{n:02}.svg"
        files[filename] = ticket(n, name, times[name], stops[0], points)
        alt = f"Ride {escape(name)}. {len(stops)} stops, {times[name]}."
        links.append(f'  <a href="{url}"><img src="{filename.relative_to(ROOT)}" width="250" alt="{alt}"></a>')

    page = ROOT / "NIGHT.md"
    before, rest = page.read_text(encoding="utf-8").split("<!-- tickets -->")
    _, after = rest.split("<!-- /tickets -->")
    files[page] = before + "<!-- tickets -->\n" + "\n".join(links) + "\n<!-- /tickets -->" + after
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("waypoint", type=Path, help="Path to a local Waypoint checkout")
    parser.add_argument("--write", action="store_true", help="Update the tickets instead of checking them")
    args = parser.parse_args()
    changes = []
    for path, content in render(args.waypoint).items():
        if path.exists() and path.read_text(encoding="utf-8") == content:
            continue
        changes.append(str(path.relative_to(ROOT)))
        if args.write:
            path.write_text(content, encoding="utf-8")
    if changes:
        if not args.write:
            raise SystemExit("Out of date: " + ", ".join(changes))
        print("Updated", *changes)
    else:
        print("The tickets, sky and timetable agree.")


if __name__ == "__main__":
    main()
