#!/usr/bin/env python3
"""Enrich matched NRHP buildings from nomination text PDFs.

Sequential, cached, resumable. Parses stories/materials/roof/style with
evidence snippets. Usage: enrich_nrhp.py <state> [limit]
Output: .cache-nrhp-text/<ref>.pdf/.txt and public/data/nrhp-enrich/<state>.json
"""
import json, re, subprocess, sys, time
from pathlib import Path
import requests

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / ".cache-nrhp-text"; CACHE.mkdir(exist_ok=True)
STATE = sys.argv[1] if len(sys.argv) > 1 else "florida"
LIMIT = int(sys.argv[2]) if len(sys.argv) > 2 else 12

WORDS = {"one":1,"two":2,"three":3,"four":4,"five":5,"six":6,"seven":7,
         "eight":8,"nine":9,"ten":10,"eleven":11,"twelve":12}
MATERIALS = ["brick","stone","wood","frame","stucco","concrete","terracotta",
             "terra cotta","limestone","sandstone","granite","marble","adobe",
             "log","metal","clapboard","shingle","tile"]
ROOFS = ["gabled","hipped","mansard","flat","gambrel","pyramidal","conical",
         "shed","jerkinhead","domed"]
STYLES = ["Queen Anne","Colonial Revival","Craftsman","Prairie","Italianate",
          "Gothic Revival","Romanesque","Classical Revival","Art Deco",
          "Mission Revival","Spanish Colonial Revival","Tudor Revival",
          "Stick","Shingle Style","Federal","Greek Revival","Second Empire",
          "Beaux Arts","International Style","Ranch","Vernacular"]

def snippet(text, m, span=90):
    return re.sub(r"\s+", " ", text[max(0,m.start()-span):m.end()+span]).strip()

def description_section(text):
    low = text.lower()
    starts = [m.start() for m in re.finditer(r"narrative description|physical description", low)]
    if not starts: return text
    start = starts[0]
    end = low.find("8. statement of significance", start)
    if end < 0: end = low.find("verbal boundary description", start + 500)
    return text[start:end if end > start else len(text)]

def parse(text):
    text = description_section(text)
    low = text.lower(); out = {}
    m = re.search(r"\b(one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|\d+)[ -]stor(?:y|ies|ey)\b", low)
    if m:
        v = m.group(1); out["stories"] = {"value": WORDS.get(v, int(v) if v.isdigit() else None),
                                          "evidence": snippet(text, m)}
    for label, vocab in [("materials", MATERIALS), ("roofForms", ROOFS), ("styles", STYLES)]:
        hits = []
        for term in vocab:
            m = re.search(r"\b" + re.escape(term.lower()) + r"\b", low)
            if m: hits.append({"value": term, "evidence": snippet(text, m, 60)})
        if hits: out[label] = hits[:6]
    m = re.search(r"(\d{2,3})\s*(?:feet|ft\.?)\s*(?:by|x|×)\s*(\d{2,3})\s*(?:feet|ft)", low)
    if m: out["dimensionsFt"] = {"value": [int(m.group(1)), int(m.group(2))], "evidence": snippet(text, m)}
    for feat in ["porch","tower","dome","cupola","turret","balcony","chimney","dormer","bay window"]:
        m = re.search(r"\b" + feat + r"\b", low)
        if m: out.setdefault("features", []).append({"value": feat, "evidence": snippet(text, m, 60)})
    return out

def fetch(ref):
    pdf, txt = CACHE / f"{ref}.pdf", CACHE / f"{ref}.txt"
    if not pdf.exists():
        url = f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/{ref}.pdf"
        r = requests.get(url, timeout=60, headers={"User-Agent": "nrhp-sandbox research (jenningsanderson)"})
        if r.status_code == 429: raise SystemExit("429 from NPGallery — stopping, cache preserved")
        if r.status_code != 200 or not r.content.startswith(b"%PDF"):
            return None, f"http {r.status_code}"
        pdf.write_bytes(r.content); time.sleep(2)
    if not txt.exists():
        subprocess.run(["pdftotext", str(pdf), str(txt)], check=False)
    text = txt.read_text(errors="ignore") if txt.exists() else ""
    return text, None

def main():
    matches = json.loads((ROOT / f"public/data/nrhp-match/{STATE}-matches.json").read_text())
    rows = [r for r in matches["rows"] if r.get("matchStatus") == "matched" and r.get("resourceType") == "building"][:LIMIT]
    out = {}
    for r in rows:
        text, err = fetch(r["ref"])
        if err: out[r["ref"]] = {"error": err}; print(r["ref"], err); continue
        feats = parse(text)
        out[r["ref"]] = {"name": r["name"], "textChars": len(text),
                         "source": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/{r['ref']}.pdf",
                         "features": feats}
        print(r["ref"], r["name"][:40], len(text), {k: (v["value"] if isinstance(v, dict) else [h["value"] for h in v]) for k, v in feats.items()})
    dest = ROOT / "public/data/nrhp-enrich"; dest.mkdir(parents=True, exist_ok=True)
    (dest / f"{STATE}.json").write_text(json.dumps(out, indent=1))
    print("wrote", dest / f"{STATE}.json", len(out))

if __name__ == "__main__":
    main()
