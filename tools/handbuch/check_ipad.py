#!/usr/bin/env python3
"""Prueft die iPad-Fassung einer Sprache gegen die deutsche.   python3 tools/handbuch/check_ipad.py <sprache> [git-stand]
1. Die Mac-Fassung ist Zeichen fuer Zeichen die aus `git-stand` (ab Werk origin/main).   2. Je Thema gleich viele Stellen {{..}{..}},
Tabellenzeilen, Listenpunkte, Ueberschriften und Verweise wie im Deutschen.   3. Nichts vom Mac uebrig.   4. Gezeigt wird, wo noch "klicken"
steht: von Hand ansehen. Exit 0 = 1 bis 3 in Ordnung."""
import importlib.util, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("bh", os.path.join(HERE, "..", "build-handbuch.py"))
bh = importlib.util.module_from_spec(spec); spec.loader.exec_module(bh)
lang, base = sys.argv[1], (sys.argv[2:] or ["origin/main"])[0]
src = {l: open(os.path.join(HERE, l + ".md"), encoding="utf-8").read() for l in {"de", lang}}
bad = 0


def fail(text):
    global bad
    bad += 1
    print("FEHLER " + text)


old = subprocess.run(["git", "show", "%s:tools/handbuch/%s.md" % (base, lang)], cwd=HERE, capture_output=True, text=True).stdout
mac = bh.edition(src[lang], False)
if mac != old:
    a, b = mac.split("\n"), old.split("\n")
    i = next((k for k, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
    fail("Mac-Fassung weicht ab, Zeile %d:\n   neu %r\n   alt %r" % (i + 1, a[i:i + 1], b[i:i + 1]))


def sections(md):
    out, key = {}, "Anfang"
    for line in md.split("\n"):
        m = re.match(r"(##+) (\d+(?:\.\d+)?|[A-Z](?= ))?", line)
        if m and len(m.group(1)) < 4:
            key = m.group(2) or key + "+"
        out.setdefault(key, []).append(line)
    return out


def count(lines):
    t = "\n".join(lines)
    return dict(Tabellenzeilen=sum(l.startswith("|") for l in lines), Punkte=len(re.findall(r"^\s*(?:-|\d+\.)\s", t, re.M)),
                Ueberschriften=len(re.findall(r"^#+ ", t, re.M)), Verweise=len(re.findall(r"\]\(#", t)), Fett=t.count("**") // 2)


ipad = {l: bh.edition(src[l], True) for l in src}
ref, got = sections(ipad["de"]), sections(ipad[lang])
if list(ref) != list(got):
    fail("Abschnitte verschieden: %s" % (set(ref) ^ set(got)))
for k in ref:
    if k in got:
        a, b = count(ref[k]), count(got[k])
        for w in a:
            if a[w] != b[w]:
                print("  hinweis %s: %s %d, im Deutschen %d" % (k, w, b[w], a[w])) if w == "Fett" else fail("%s: %s %d, im Deutschen %d" % (k, w, b[w], a[w]))
n = {l: src[l].count("{{") for l in src}
print("Stellen {{..}{..}}: %d, im Deutschen %d (darf abweichen, wenn die Sprache es braucht)" % (n[lang], n["de"]))
final, _ = bh.renumber(bh.finger(ipad[lang], lang), lang)
for w in ("macOS", "Finder", "Stream Deck", "Mackie", "Premiere", "MPEG IMX", "Blackmagic", "UltraStudio", "BlackHole", "Cmd+Shift+B", "-Klick", "VST"):
    if w in final:
        fail("vom Mac uebrig: %s in %r" % (w, next(l for l in final.split("\n") if w in l)[:160]))
CLICK = {"de": r"[Kk]lick", "en": r"[Cc]lick|[Mm]ouse|[Dd]rag.{0,20}window", "fr": r"[Cc]liqu|[Cc]lic\b|[Ss]ouris", "es": r"[Cc]lic|[Rr]at[oó]n", "it": r"[Cc]lic|[Ff]are clic|[Mm]ouse",
         "pt": r"[Cc]li[cq]|[Rr]ato\b|[Mm]ouse"}[lang]
print("Noch vom Klicken die Rede (ansehen):")
for l in final.split("\n"):
    for m in re.finditer(CLICK, l):
        print("   ..." + l[max(0, m.start() - 45):m.end() + 35])
print("FEHLER: %d" % bad)
sys.exit(1 if bad else 0)
