"""Fetch the daily totals from WouldYouTurnOffAI.com and rebuild the files, charts and README."""
import csv, io, json, pathlib, sys, urllib.request
from html import escape

ROOT = pathlib.Path(__file__).parent
SOURCE = "https://wouldyouturnoffai.com/data/daily.csv"
INK, PAPER, OFF, ON, RULE, MUTED = "#15161A", "#F3F3EF", "#D9261C", "#2B50C8", "#C9C8C0", "#5D5E66"
FONT = "font-family=\"'Libre Franklin','Helvetica Neue',Helvetica,Arial,sans-serif\""
NAMES = json.loads((ROOT / "data/country_names.json").read_text())


def name(code):
    return "Other countries" if code == "other" else NAMES.get(code, code)


def flag(code):
    return "🌍" if code == "other" else "".join(chr(127397 + ord(c)) for c in code)


def pct(part, whole):
    return f"{100 * part / whole:.1f}%"


def text(x, y, size, body, fill=INK, weight=400, anchor="start"):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" {FONT}>{escape(body)}</text>'


def svg(w, h, label, parts):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}"><rect width="{w}" height="{h}" fill="{PAPER}"/>{"".join(parts)}</svg>\n'


def bar(x, y, w, h, off, on):
    if not off + on:
        half = (w - 4) / 2
        return f'<rect x="{x}" y="{y}" width="{half}" height="{h}" fill="{RULE}"/><rect x="{x + half + 4}" y="{y}" width="{half}" height="{h}" fill="{RULE}"/>'
    gap = 3 if off and on else 0
    left = (w - gap) * off / (off + on)
    return f'<rect x="{x}" y="{y}" width="{left:.1f}" height="{h}" fill="{OFF}"/><rect x="{x + left + gap:.1f}" y="{y}" width="{w - gap - left:.1f}" height="{h}" fill="{ON}"/>'


def main():
    raw = pathlib.Path(sys.argv[1]).read_text() if len(sys.argv) > 1 else urllib.request.urlopen(
        urllib.request.Request(SOURCE, headers={"User-Agent": "open-data-build"}), timeout=30).read().decode()
    rows = list(csv.DictReader(io.StringIO(raw)))
    assert raw.startswith("date,country,turn_it_off,keep_it_on\n"), "unexpected file"

    totals = {}
    for r in rows:
        t = totals.setdefault(r["country"], [0, 0])
        t[0] += int(r["turn_it_off"])
        t[1] += int(r["keep_it_on"])
    off, on = sum(t[0] for t in totals.values()), sum(t[1] for t in totals.values())
    total, last = off + on, max((r["date"] for r in rows), default=None)
    ranked = sorted(((c, *t) for c, t in totals.items()), key=lambda r: (r[0] == "other", -(r[1] + r[2])))
    named = [r for r in ranked if r[0] != "other"]

    (ROOT / "data/daily.csv").write_text(raw)
    with open(ROOT / "data/countries.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["country", "name", "turn_it_off", "keep_it_on", "total", "percent_off"])
        w.writerows([c, name(c), a, b, a + b, round(100 * a / (a + b), 1)] for c, a, b in ranked)

    # The headline picture
    p = [text(48, 62, 22, "WouldYouTurnOffAI.com", weight=900),
         text(1152, 62, 20, f"{total:,} votes, through {last}" if total else "The first numbers arrive after the first full day", MUTED, anchor="end"),
         f'<rect x="48" y="80" width="1104" height="5" fill="{INK}"/>',
         text(44, 196, 84, "Would you turn off", weight=900), text(44, 290, 84, "AI right now?", weight=900),
         f'<rect x="46" y="302" width="86" height="9" fill="{OFF}"/>', bar(48, 356, 1104, 40, off, on),
         text(48, 436, 26, f"Turn it off {pct(off, total)}" if total else "Turn it off", weight=900),
         text(1152, 436, 26, f"Keep it on {pct(on, total)}" if total else "Keep it on", weight=900, anchor="end")]
    (ROOT / "images/result.svg").write_text(svg(1200, 476, "Would you turn off AI right now? Current result", p))

    # Countries, most votes first
    top = named[:15]
    p, y = [text(48, 56, 28, "Countries with the most votes", weight=900), f'<rect x="48" y="74" width="1104" height="3" fill="{INK}"/>'], 118
    if not top:
        p.append(text(48, y, 20, "A country appears here once it has 5 votes.", MUTED))
        y += 36
    for c, a, b in top:
        p += [text(48, y, 20, name(c)[:24], weight=700), bar(330, y - 18, 560, 22, a, b),
              text(910, y, 18, f"{pct(a, a + b)} off", MUTED), text(1152, y, 18, f"{a + b:,} votes", weight=700, anchor="end")]
        y += 40
    (ROOT / "images/countries.svg").write_text(svg(1200, y, "Share of votes by country", p))

    # The numbers inside the README
    if total:
        lines = [f"**{total:,} votes** through {last}. **{pct(off, total)}** would turn it off, **{pct(on, total)}** would keep it on.", "",
                 "| Country | Turn it off | Keep it on | Votes |", "|---|--:|--:|--:|"]
        lines += [f"| {flag(c)} {name(c)} | {pct(a, a + b)} | {pct(b, a + b)} | {a + b:,} |" for c, a, b in ranked[:20]]
    else:
        lines = ["Voting has just opened. The first numbers arrive after the first full day."]
    readme = (ROOT / "README.md").read_text()
    start, end = "<!-- numbers -->", "<!-- /numbers -->"
    head, rest = readme.split(start)
    (ROOT / "README.md").write_text(head + start + "\n" + "\n".join(lines) + "\n" + end + rest.split(end)[1])
    print(f"{total} votes, {len(named)} named countries, through {last}")


main()
