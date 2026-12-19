#!/usr/bin/env python3
"""Erzeugt das Pressematerial fuer voyzSESSION PRO: Produktportraet, Datenblatt,
Testleitfaden, "Neu in Version X" und beide Press Kits; zieht press.html nach.

Die TEXTE stehen in tools/press_texts.py, hier steht nur die Gestaltung. Bei einem Release
aendert sich dort VERSION, das Datum und der Abschnitt "news"; das Portraet bleibt stehen
(Nutzer 16.12.2026: fuer Redaktionen ist die ganze App neu, nicht nur die letzte Version).

AUFRUF (im Wurzelverzeichnis des Website-Repos):

    python3 tools/build-press-kit.py

Schreibt press/*.pdf, press/*.zip und press.html. Danach die PDFs ANSEHEN -- der Generator
prueft die Gestaltung nicht.

BILDER liegen in press/assets/voyzsession/ (SHOTS unten). Ein neues Bild im Web IMMER unter
neuem Dateinamen hochladen: Cloudflare haelt die alte Fassung 30 Tage.

WARUM ES DAS GIBT: bis 1.5.2 wurde das Material von Hand nachgebaut; dabei ging ein altes
Logo an Redaktionen. Bilder im Kit kommen deshalb nur aus press/assets/.

VORAUSSETZUNGEN: Google Chrome (druckt die PDFs) und die Schrift Inter im System.
"""
import re, shutil, subprocess, zipfile, pathlib, sys

ROOT  = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from press_texts import DE, EN, VERSION   # noqa: E402

PRESS  = ROOT / "press"
SHOTS_DIR = PRESS / "assets" / "voyzsession"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
VTAG   = "230"                        # Cache-Buster in den Links: ?v=230

# Datei ({l} = Sprache der Oberflaeche), Bildunterschrift DE, Bildunterschrift EN.
# Aufgenommen am 16.12.2026 an Version 2.2.0. Das Bild im Video ist ein eigenes Foto von
# Sascha Hoemske (Monschau) -- KEIN Sendematerial verwenden: das Kit sagt die Freigabe zu.
SHOTS = [
 ("voyzsession-pro-arbeitsflaeche-{l}.jpg",
  "Die Arbeitsfläche: Prompter, Script Editor und Video über der Zeitleiste. Jeder Bereich lässt sich einzeln ausblenden.",
  "The workspace: prompter, Script Editor and video above the timeline. Each pane can be hidden individually."),
 ("voyzsession-pro-prompter-video-{l}.jpg",
  "Prompter und Video nebeneinander. Beim Einsprechen läuft der Text mit der Stimme mit.",
  "Prompter and video side by side. During recording, the text follows the voice."),
 ("voyzsession-pro-script-editor-{l}.jpg",
  "Der Script Editor zeigt die Aufnahme als Text. Gelöschte Wörter verschwinden auch aus dem Ton.",
  "The Script Editor shows the recording as text. Deleted words disappear from the audio too."),
 ("voyzsession-pro-zeitleiste-{l}.jpg",
  "Zeitleiste mit Sprecher, O-Ton, Atmo und Musik nach dem AUTO MIX. Unten der Lautheitsverlauf bei -23 LUFS.",
  "Timeline with voice, production sound, ambience and music after AUTO MIX. The loudness curve at -23 LUFS is at the bottom."),
 ("voyzsession-pro-mixer-{l}.jpg",
  "Das Mischpult mit den Klangmodulen im Kanalzug, Gruppen, AUX-Bus und Master.",
  "The mixer with sound modules in the channel strip, groups, AUX bus and master."),
 ("voyzsession-pro-klangmodule.jpg",
  "Die neun Klangmodule: Reparatur, Rauschunterdrückung, EQ, Resonanz, De-Esser, Kompressor, De-Breath, Saturate, Hall.",
  "The nine sound modules: repair, noise reduction, EQ, resonance, de-esser, compressor, de-breath, saturate, reverb."),
]
TITLE_IMAGE = ("voyzsession-pro-titelbild-1920x1080.jpg", "Titelbild im Format 16:9 (Text englisch).", "Title image, 16:9.")

# ------------------------------------------------------------- Gestaltung ----
CSS = """
/* Seitenrand 0 + Innenabstand im Satz: NUR so blutet das Kopfband bis an die
   Blattkante. Chrome druckt NICHTS ausserhalb des Seitenrand-Kastens, negative
   Raender werden abgeschnitten (am 21.09.2026 gemessen). Nebenwirkung, die das
   Original genauso hat: Folgeseiten beginnen buendig oben. */
@page { size: A4; margin: 14mm 0 16mm; }
/* Erste Seite oben ohne Rand (Kopfband bis an die Kante), unten mit Rand; Folgeseiten
   mit Rand oben und unten (17.11.2026: der Text lief unten bis an die Blattkante, und
   Seite 2 begann buendig oben). */
@page :first { margin: 0 0 16mm; }
* { box-sizing: border-box; }
body { margin:0; padding:0 16mm; font-family:'Inter', -apple-system, sans-serif;
       font-size:9.6pt; line-height:1.5; color:#23232a;
       -webkit-print-color-adjust:exact; print-color-adjust:exact; }
.band { background:#0a0a0b; color:#fff; margin:0 -16mm; padding:10mm 16mm 7mm;
        display:flex; align-items:center; justify-content:space-between;
        border-bottom:3px solid #4fb99a; }
.band img { width:52mm; }
.kicker { color:#4fb99a; font-size:7.6pt; font-weight:700; letter-spacing:.22em; }
h1 { font-size:20pt; line-height:1.2; margin:9mm 0 4mm; color:#0a0a0b; letter-spacing:-.01em; }
.lead { font-size:11.4pt; line-height:1.45; color:#7c7c88; margin:0 0 6mm; }
p { margin:0 0 3.6mm; break-inside:avoid; orphans:3; widows:3; }
li, .box, tr { break-inside:avoid; }
h2 { break-after:avoid; }
h2 { color:#4fb99a; font-size:8pt; font-weight:700; letter-spacing:.22em;
     margin:8mm 0 3mm; text-transform:uppercase; }
ul { margin:0; padding:0; list-style:none; }
li { position:relative; padding-left:6mm; margin-bottom:2.6mm; }
li::before { content:''; position:absolute; left:0; top:1.55mm;
             width:1.9mm; height:1.9mm; background:#4fb99a; }
.box { background:#f4f6f5; border-left:3px solid #4fb99a; padding:4mm 5mm; margin:4mm 0 0; }
.box p { margin:0; }
.foot { margin-top:9mm; padding-top:3mm; border-top:1px solid #dcdce2;
        font-size:8pt; color:#7c7c88; }
.foot { break-inside:avoid; } .foot p { margin:0 0 1mm; }
table { width:100%; border-collapse:collapse; margin-top:7mm; }
td { vertical-align:top; padding:2.8mm 0; border-top:1px solid #e4e4ea; }
tr:first-child td { border-top:none; }
td.k { width:36mm; padding-right:5mm; color:#4fb99a; font-weight:700;
       font-size:8pt; letter-spacing:.06em; }
.lead { margin-bottom:4mm; }
ol { margin:0; padding:0; list-style:none; counter-reset:s; }
ol li { counter-increment:s; padding-left:8mm; }
ol li::before { content:counter(s); background:none; width:auto; height:auto; top:0;
                color:#4fb99a; font-weight:700; }
.step-h { display:flex; justify-content:space-between; font-weight:700; color:#0a0a0b; }
.step-h span { color:#7c7c88; font-weight:400; font-size:8.6pt; }
figure { margin:2mm 0 5mm; break-inside:avoid; }
figure img { width:100%; display:block; border-radius:1.5mm; }
figcaption { font-size:8pt; color:#7c7c88; margin-top:1.6mm; }
.two-thirds { width:56%; margin-top:4mm; }
.pair { display:flex; gap:5mm; } .pair figure { margin-bottom:2mm; }
.box table { margin:0; } .box td { padding:1.4mm 0; }
.faq p { margin:0 0 3mm; } .faq b { color:#0a0a0b; }
.newpage { break-before:page; }
.compact { font-size:9.2pt; line-height:1.42; } .compact td { padding:2.1mm 0; }
.compact table { margin-top:3mm; }
"""


def page(lang, kicker, inner, cls=""):
    logo = (ROOT / "logo-lockup-2.svg").as_uri()
    return f"""<!doctype html><html lang="{lang}"><meta charset="utf-8">
<style>{CSS}</style><body class="{cls}">
<div class="band"><img src="{logo}" alt="pegelWERK"><span class="kicker">{kicker}</span></div>
{inner}</body></html>"""

def foot(t):      return f'<div class="foot"><p>{t["contact"]}</p><p>{t["cleared"]}</p></div>'
def head(d):      return f'<h1>{d["title"]}</h1><p class="lead">{d["lead"]}</p>'
def ul(items):    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
def rows(items):  return "<table>" + "".join(f'<tr><td class="k">{k}</td><td>{v}</td></tr>' for k, v in items) + "</table>"

def figure(t, i):
    f, de, en = SHOTS[i]
    src = SHOTS_DIR / f.format(l=t["lang"])
    # Fuers PDF verkleinert: volle Aufloesung liegt im Kit, sonst wird das PDF 20 MB gross.
    small = pathlib.Path("/tmp") / f"press-{src.stem}.jpg"
    subprocess.run(["sips", "-Z", "1900", "-s", "formatOptions", "85", str(src), "--out", str(small)],
                   check=True, capture_output=True)
    w, h = map(int, re.findall(r"pixel(?:Width|Height): (\d+)", subprocess.run(
        ["sips", "-g", "pixelWidth", "-g", "pixelHeight", str(small)], capture_output=True, text=True).stdout))
    return f'<figure style="flex:{w / h:.3f}"><img src="{small.as_uri()}"><figcaption>{de if t["lang"] == "de" else en}</figcaption></figure>'

def portrait_html(t):
    d, out = t["portrait"], []
    for n, (h, body) in enumerate(d["sections"]):
        out.append(f"<h2>{h}</h2>")
        if body == "STEPS":
            out.append("<ol>" + "".join(f"<li>{s}</li>" for s in d["steps"]) + "</ol>")
        elif body == "HIGHLIGHTS":
            out.append(ul(d["highlights"]) + f'<div class="two-thirds">{figure(t, 5)}</div>')
        else:
            out += [f"<p>{p}</p>" for p in body]
            if n == 2: out.append(f'<div class="pair">{figure(t, 3)}{figure(t, 4)}</div>')
    return page(t["lang"], d["kicker"], head(d) + figure(t, 0) + "".join(out)
        + f'<h2>{d["box_h"]}</h2><div class="box">{rows(d["box"])}</div>'
        + f'<h2>{t["about_h"]}</h2><p>{t["about"]}</p>' + foot(t), "compact")

def facts_html(t):
    d = t["facts"]
    return page(t["lang"], d["kicker"], head(d) + rows(d["rows"]) + foot(t)
        + f'<h2 class="newpage">{d["features_h"]}</h2>' + rows(d["features"]), "compact")

def guide_html(t):
    d = t["guide"]
    steps = "".join(f'<li><div class="step-h">{h}<span>{m}</span></div>{b}</li>' for h, m, b in d["steps"])
    faq = "".join(f"<p><b>{q}</b><br>{a}</p>" for q, a in d["faq"])
    return page(t["lang"], d["kicker"], head(d)
        + f'<h2>{d["prep_h"]}</h2>{ul(d["prep"])}<h2>{d["steps_h"]}</h2><ol>{steps}</ol>'
        + f'<h2>{d["more_h"]}</h2>{ul(d["more"])}<h2>{d["limits_h"]}</h2>{ul(d["limits"])}'
        + f'<h2>{d["faq_h"]}</h2><div class="faq">{faq}</div>' + foot(t))

def news_html(t):
    d = t["news"]
    return page(t["lang"], d["kicker"], head(d) + ul(d["bullets"])
        + f'<h2>{d["avail_h"]}</h2><div class="box"><p>{d["avail"]}</p></div>'
        + f'<h2>{d["what_h"]}</h2><p>{d["what"]}</p><h2>{t["about_h"]}</h2><p>{t["about"]}</p>' + foot(t))

# Schluessel -> (Dateistamm im Web, Dateiname im Kit DE, im Kit EN, HTML-Funktion)
DOCS = [
 ("portrait", "voyzsession-portrait",      "1-produktportraet", "1-product-portrait", portrait_html),
 ("facts",    "voyzsession-fact-sheet",    "2-datenblatt",      "2-fact-sheet",       facts_html),
 ("guide",    "voyzsession-test-guide",    "3-testleitfaden",   "3-reviewers-guide",  guide_html),
 ("news",     "voyzsession-press-release", "4-neu-in-dieser-version", "4-new-in-this-version", news_html),
]

# ------------------------------------------------------------- Textfassung ---
def plain(s):
    s = re.sub(r"<br>", "\n", s)
    s = re.sub(r"<[^>]+>", "", s)
    for a, b in [("&ndash;", "-"), ("&middot;", "-"), ("&gt;", ">"), ("&amp;", "&")]:
        s = s.replace(a, b)
    return s

def as_text(html):
    """Textfassung aus demselben HTML -- so koennen PDF und Text nicht auseinanderlaufen."""
    h = html[html.index("<h1>"):]
    h = re.sub(r"<figure>.*?</figure>", "", h, flags=re.S)
    h = re.sub(r'<div class="step-h">(.*?)<span>(.*?)</span></div>', r"\1 (\2): ", h)
    h = re.sub(r"<li>", "- ", h)
    h = re.sub(r'<td class="k">(.*?)</td><td>', r"\1: ", h)
    h = re.sub(r"<h2[^>]*>(.*?)</h2>", lambda m: "\n" + m.group(1).upper() + "\n\n", h)
    h = re.sub(r"</(h1|p|tr)>", "\n\n", h)
    h = re.sub(r"</li>", "\n", h)
    return re.sub(r"\n{3,}", "\n\n", plain(h)).strip() + "\n"

def readme(t):
    de = t["lang"] == "de"
    out = [f"pegelWERK voyzSESSION PRO - {'Pressematerial' if de else 'Press Kit'}", ""]
    for key, _, kd, ke, _f in DOCS:
        out.append(f"{kd if de else ke}.pdf / .txt - {t['names'][key]}")
    out += ["", "Bilder:" if de else "Images:"]
    out += [("bilder/" if de else "images/") + f.format(l=t["lang"]) + " - " + (d if de else e) for f, d, e in SHOTS + [TITLE_IMAGE]]
    out += ["logos/ - " + ("App-Symbol, Produkt- und Herstellerlogo" if de else "App icon, product and company logo"), "",
            plain(t["about"]), "", plain(t["cleared"]), plain(t["contact"])]
    return "\n".join(out) + "\n"

# ------------------------------------------------------------------ Bauen ----
def to_pdf(html, out):
    tmp = pathlib.Path("/tmp") / (out.stem + ".html")
    tmp.write_text(html, encoding="utf-8")
    subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    "--virtual-time-budget=4000", f"--print-to-pdf={out}", tmp.as_uri()],
                   check=True, capture_output=True)
    print(f"    {out.name}  {out.stat().st_size:,} Bytes")

def build():
    if not pathlib.Path(CHROME).exists():
        sys.exit("Google Chrome fehlt - es druckt die PDFs.")
    for lang, t in (("de", DE), ("en", EN)):
        print(f"==> {lang.upper()}")
        stage = pathlib.Path("/tmp") / f"kit-{lang}" / f"voyzsession-pro-press-{lang}"
        shutil.rmtree(stage.parent, ignore_errors=True)
        img, logos = stage / ("bilder" if lang == "de" else "images"), stage / "logos"
        img.mkdir(parents=True); logos.mkdir()
        for key, stem, kd, ke, fn in DOCS:
            html, name = fn(t), kd if lang == "de" else ke
            to_pdf(html, PRESS / f"{stem}-{lang}.pdf")
            shutil.copy(PRESS / f"{stem}-{lang}.pdf", stage / f"{name}.pdf")
            (stage / f"{name}.txt").write_text(as_text(html), encoding="utf-8")
        (stage / ("LIESMICH.txt" if lang == "de" else "README.txt")).write_text(readme(t), encoding="utf-8")
        for f, _d, _e in SHOTS + [TITLE_IMAGE]:
            f = f.format(l=lang)
            shutil.copy(SHOTS_DIR / f, img / f)
        shutil.copy(PRESS / "assets" / "pegelwerk-logo.png", logos)
        shutil.copy(PRESS / "assets" / "voyzsession-icon.png", logos)
        for f in sorted(SHOTS_DIR.glob("voyzsession-logo-*.png")):
            shutil.copy(f, logos)
        zpath = PRESS / f"pegelwerk-voyzsession-press-kit-{lang}.zip"
        with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
            for f in sorted(stage.rglob("*")):
                if f.is_file():
                    z.write(f, f.relative_to(stage.parent))
        print(f"    {zpath.name}  {zpath.stat().st_size:,} Bytes")

def patch_html():
    p = ROOT / "press.html"
    s = before = p.read_text(encoding="utf-8")
    # NUR die voyzSESSION-Dateien: ein blankes ?v=... erwischt auch die seitenweiten
    # Favicon-Marker und die Anhaenge der anderen Produkte (21.09.2026 einmal passiert).
    s = re.sub(r"(/press/(?:pegelwerk-)?voyzsession-[A-Za-z0-9._-]+\.(?:pdf|zip))\?v=\d+", rf"\g<1>?v={VTAG}", s)
    s = re.sub(r'(<div class="card-meta">pegelWERK voyzSESSION)(?: PRO)? [\d.]+(</div>)', rf"\g<1> PRO {VERSION}\g<2>", s)
    s = re.sub(r'(data-i18n="latest_h">)[^<]*(</div>)', lambda m: m.group(1) + DE["card_h"] + m.group(2), s)
    s = re.sub(r'(data-i18n="latest_p">)[^<]*(</p>)',   lambda m: m.group(1) + DE["card_p"] + m.group(2), s)
    for tbl, t in (("de", DE), ("en", EN)):
        start = s.index(f"\n {tbl}: {{"); end = s.index("\n }", start); chunk = s[start:end]
        for key in ("h", "p"):
            chunk = re.sub(rf"(latest_{key}: ')[^']*(')", lambda m: m.group(1) + t[f"card_{key}"] + m.group(2), chunk)
        s = s[:start] + chunk + s[end:]
    p.write_text(s, encoding="utf-8")
    print("==> press.html", "geändert" if s != before else "unverändert")

if __name__ == "__main__":
    build()
    patch_html()
    print("\nFertig. Jetzt die PDFs ANSEHEN - der Generator prueft keine Gestaltung.")
