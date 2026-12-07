#!/usr/bin/env python3
"""Erzeugt das Handbuch zu voyzSESSION PRO als PDF (eine Datei je Sprache).

Quelle wie beim Online-Handbuch: tools/handbuch/<sprache>.md und die Bilder in voyzsession-handbuch/img/.
Weg: Markdown -> pandoc (HTML mit Inhaltsverzeichnis) -> Chrome ohne Fenster -> PDF.
Querverweise [Text](#k12-5) zeigen im PDF auf dieselbe Stelle, die Kennungen entstehen wie im Generator
build-handbuch.py aus den Nummern.

AUFRUF (im Wurzelverzeichnis des Repos):
    python3 tools/build-handbuch-pdf.py <ausgabeordner> [de en fr es it pt]
Braucht pandoc und Google Chrome. Titel und Versionszeile kommen aus der Tabelle T in build-handbuch.py.
"""
import html, importlib.util, os, re, subprocess, sys, tempfile, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "tools", "handbuch")
IMGDIR = os.path.join(ROOT, "voyzsession-handbuch", "img")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

spec = importlib.util.spec_from_file_location("bh", os.path.join(ROOT, "tools", "build-handbuch.py"))
bh = importlib.util.module_from_spec(spec); spec.loader.exec_module(bh)
TEXT = getattr(bh, "T", None) or getattr(bh, "S")

PAGE = {"de": "Seite", "en": "Page", "fr": "Page", "es": "Página", "it": "Pagina", "pt": "Página"}
FILE = {"de": "Benutzerhandbuch", "en": "User-Guide", "fr": "Manuel", "es": "Manual", "it": "Manuale", "pt": "Manual"}

CSS = r"""
@page { size: A4; margin: 18mm 17mm 20mm 17mm;
        @bottom-center { content: "%PAGE% " counter(page); font: 8.5pt Inter, Helvetica, sans-serif; color: #777; } }
@page :first { @bottom-center { content: none; } }
html { font: 10pt/1.45 Inter, "Helvetica Neue", Helvetica, Arial, sans-serif; color: #1a1a1f; }
body { margin: 0; }
.cover { height: 250mm; display: flex; flex-direction: column; justify-content: center; page-break-after: always; }
.cover .brand { font-size: 11pt; letter-spacing: .2em; color: #3a5bd9; font-weight: 600; }
.cover h1 { font-size: 34pt; margin: 6mm 0 3mm; border: 0; page-break-before: avoid; }
.cover .sub { font-size: 14pt; color: #444; }
.cover .date { margin-top: 14mm; color: #777; font-size: 10pt; }
nav#TOC { page-break-after: always; }
nav#TOC::before { content: "%TOC%"; display: block; font-size: 20pt; font-weight: 700; margin-bottom: 6mm; }
nav#TOC ul { list-style: none; padding-left: 0; margin: 0; }
nav#TOC > ul > li { margin-top: 2.2mm; font-weight: 600; }
nav#TOC ul ul { padding-left: 7mm; font-weight: 400; }
nav#TOC ul ul li { margin: .4mm 0; }
nav#TOC a { color: inherit; text-decoration: none; }
h1 { font-size: 19pt; margin: 0 0 5mm; padding-bottom: 2mm; border-bottom: 1.5pt solid #3a5bd9; page-break-before: always; }
h2 { font-size: 12.5pt; margin: 7mm 0 2.5mm; page-break-after: avoid; color: #14141a; }
h1 + h2 { margin-top: 3mm; }
p, li { orphans: 3; widows: 3; }
a { color: #2f4fc4; text-decoration: none; }
code { font: 9pt "DM Mono", Menlo, monospace; background: #f1f2f6; padding: 0 2px; border-radius: 2px; }
table { border-collapse: collapse; width: 100%; margin: 3mm 0 4mm; font-size: 8.8pt; page-break-inside: auto; }
tr { page-break-inside: avoid; }
th { text-align: left; background: #eceef5; font-weight: 600; }
th, td { border: .5pt solid #c9ccd8; padding: 1.4mm 2mm; vertical-align: top; }
figure { margin: 4mm 0 5mm; page-break-inside: avoid; text-align: center; }
figure img { max-width: 100%; max-height: 120mm; border-radius: 4px; }
figure.small img { max-width: 60%; }
figcaption { font-size: 8.5pt; color: #555; margin-top: 1.5mm; }
"""

def prepare(md):
    """Kennungen wie im Online-Handbuch, Bilder als Abbildung, Kapitel als h1."""
    out, cid = [], None
    for line in md.splitlines():
        m2 = re.match(r"^## (.*)$", line)
        m3 = re.match(r"^### (.*)$", line)
        mi = re.match(r"^\[\[IMG:([^|\]]+)\|([^\]]*)\]\]\s*$", line)
        if m2:
            head = m2.group(1).strip()
            mm = re.match(r"(\d+) ", head)
            cid = "k" + mm.group(1) if mm else "anhang"
            out.append(f"# {head} {{#{cid}}}")
        elif m3:
            head = m3.group(1).strip()
            mm = re.match(r"(\d+\.\d+|[A-Z]) ", head)
            num = mm.group(1) if mm else ""
            tid = f"{cid}-{num.split('.')[1]}" if "." in num else f"{cid}-{num.lower()}"
            out.append(f"## {head} {{#{tid}}}")
        elif mi:
            f, cap = mi.group(1), mi.group(2)
            cls = ""   # NR hat seit 27.11. die Familiengroesse wie die anderen Module
            out.append(f'\n<figure{cls}><img src="file://{os.path.join(IMGDIR, f)}" alt="{html.escape(cap)}">'
                       f"<figcaption>{html.escape(cap)}</figcaption></figure>\n")
        else:
            out.append(line)
    return "\n".join(out) + "\n"

def build(lang, outdir):
    t = TEXT[lang]
    md = prepare(open(os.path.join(SRC, lang + ".md"), encoding="utf-8").read())
    toc = t.get("toc_long", t.get("toc", "Contents"))
    css = CSS.replace("%PAGE%", PAGE[lang]).replace("%TOC%", toc)
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "in.md"); open(src, "w", encoding="utf-8").write(md)
        body = subprocess.run(["pandoc", "-f", "markdown-smart", "-t", "html5", "--wrap=none", src],
                              check=True, capture_output=True, text=True).stdout
        # Das Inhaltsverzeichnis gibt pandoc nur mit Vorlage aus: eine Minimalvorlage, die nur $toc$ enthaelt
        tpl = os.path.join(tmp, "toc.html"); open(tpl, "w").write("$toc$")
        tochtml = subprocess.run(["pandoc", "-f", "markdown-smart", "-t", "html5", "--wrap=none", "--toc",
                                  "--toc-depth=2", "-s", "--template", tpl, "--metadata", "title=x", src],
                                 check=True, capture_output=True, text=True).stdout
        date = datetime.date.today().strftime("%d.%m.%Y")
        page = (f'<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><title>{html.escape(t["title"])}</title>'
                f"<style>{css}</style></head><body>"
                f'<section class="cover"><div class="brand">pegelWERK</div><h1>{html.escape(t["title"])}</h1>'
                f'<div class="sub">{html.escape(t.get("version", ""))}</div><div class="date">{date}</div></section>'
                f'<nav id="TOC">{tochtml}</nav>{body}</body></html>')
        hp = os.path.join(tmp, "handbuch.html"); open(hp, "w", encoding="utf-8").write(page)
        out = os.path.join(outdir, f"voyzSESSION-PRO-{FILE[lang]}-2.1-{lang}.pdf")
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        "--allow-file-access-from-files", f"--print-to-pdf={out}", "file://" + hp],
                       check=True, capture_output=True)
    return out

if __name__ == "__main__":
    outdir = os.path.abspath(sys.argv[1]); os.makedirs(outdir, exist_ok=True)
    for lang in (sys.argv[2:] or ["de", "en", "fr", "es", "it", "pt"]):
        print(build(lang, outdir))
