#!/usr/bin/env python3
"""MANUAL bespoke: Billings First Congregational Church (100012464).
NO NPS NOMINATION AVAILABLE: Text+Photos pdfhost return 'Unknown Asset'
PNG placeholder (fetched sequentially, viewed); listed Dec 2025.
Evidence: Historic Montana entry (photos captioned east elevation view SW,
SW corner view N, north+east elevations) + east-elevation photo viewed:
red-brick complex in 3 phases - 1928 north Parish House wing (gabled,
round window in east gable, twin chimneys), 1951 education wing, 1957
Modern addition replacing 1883 church: shallow-gabled sanctuary with
stained-glass windows, tall square tower with cream panel + cross finial
and slit windows, central entrance with steps, glass doors, window grid
above. East facade to N 27th St is principal.
FOOTPRINT FLAG: Overture polygon is an irregular 33x31m diagonal heptagon
(ML outline, no height). Modeled phased complex inside its bbox with east
components toward east vertex; exact wall lines do not follow polygon
edges - flagged. Heights inferred from photo: sanctuary eave 7.0/ridge
8.6, parish eave 6.0/ridge 8.8, tower total 17.5 (eaveHeightM = sanctuary
eave 7.0)."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import json, math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, ROOT, P
REF, GERS = "100012464", "cbc2bfc3-2a03-4c74-8e2f-35521cc1c6bf"
EAVE, TOTAL = 7.0, 17.5
NOTE = ("Manual model; NPS nomination Text/Photos not digitized ('Unknown Asset' "
 "placeholder fetched+viewed) - from Historic Montana entry + east-elevation "
 "photo viewed. Red-brick phased complex: 1957 Modern sanctuary + tall tower "
 "w/ cream panel/cross, central entrance, 1928 gabled parish house w/ round "
 "window + twin chimneys, education wing. Irregular ML footprint flagged; "
 "heights inferred (tower 17.5m).")
REVIEW = {"iterations": 2, "photoPagesViewed": [], "captionPagesViewed": [],
 "renders": [f"public/data/nrhp-enrich/manual-review/{REF}-render1.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2-north.png"],
 "footprintMismatch": "MAJOR-ish: Overture footprint is an irregular diagonal heptagon (~33x31m bbox, ML outline, no height) whose edges do not correspond to the phased rectangular wings. Modeled sanctuary/tower/entrance/parish/education blocks inside the bbox oriented to east/N 27th frontage; wall lines are evidence-form, not polygon-following.",
 "evidenceQuotes": [
  "church leaders commissioned a north-side Parish House wing in 1928, adding classrooms and assembly spaces. An education wing followed in 1951, and the current Modern style addition replaced the 1883 church and part of the 1928 addition in 1957 (Historic Montana)",
  "East elevation of the church, view to the southwest (Historic Montana photo caption, photo viewed)",
  "The church building as it stands today was built in 3 phases between 1928 and 1957",
  "tall, narrow tower featuring a cross at its top; main entrance centered with concrete steps to glass doors (photo, verified visually)"],
 "gaps": ["NO NOMINATION TEXT/PHOTOS: NPS pdfhost returns 'Unknown Asset' placeholder for this Dec 2025 listing (fetched sequentially, viewed). Model from Historic Montana text/photos + east-elevation photo only.",
  "FOOTPRINT irregular ML heptagon (see footprintMismatch); wing dimensions/placement inferred within bbox.",
  "All heights inferred from photo proportion; Overture height absent (manifest area-default 5.0m rejected).",
  "West/rear elevations unseen; education-wing fenestration inferred. Pride banners in photo are temporary and not modeled."]}
def build():
    footprint(GERS)
    B = Builder([(-16,-16),(12,-16),(12,15),(-16,15)]); g = B.g
    # --- 1957 sanctuary (south): x -15..1, y -15.5..-4, shallow gable ridge E-W
    B.box("wall", -15, 1, -15.5, -4, 0, EAVE)
    B.box("trim", -15.15, 1.15, -15.65, -3.85, 0, 0.5)
    B.gable(-15, 1, -15.5, -4, EAVE, 8.6, axis="x", over=0.35)
    se = ([1,-15.5],[1,-4])   # east gable end
    B.rect(se[0], se[1], 0.38, 2.6, 4.6, 6.2, mullions=2)      # stained glass high
    B.rect(se[0], se[1], 0.38, 2.6, 1.6, 3.0, mullions=2)      # stained glass low
    ss = ([1,-15.5],[-15,-15.5])
    for t in (0.2,0.4,0.6,0.8):
        B.rect(ss[0], ss[1], t, 1.6, 3.4, 5.8, mullions=1)     # sanctuary side glass
    # --- tower: x 1..5, y -4.5..-0.5, cream east panel, cross finial
    B.box("wall", 1, 5, -4.5, -0.5, 0, 16.2)
    B.box("trim", 4.95, 5.25, -4.1, -0.9, 0.5, 16.2)           # cream panel east
    B.box("trim", 0.85, 5.15, -4.65, -0.35, 16.2, 16.45)       # cap
    B.box("trim", 4.95, 5.35, -2.7, -2.3, 14.8, 17.5)         # cross vertical
    B.box("trim", 4.95, 5.3, -3.15, -1.85, 16.55, 16.85)       # cross arm
    tn = ([5,-0.5],[1,-0.5])
    for h in (9.5,11.0,12.5,14.0):
        for t in (0.35,0.65):
            B.rect(tn[0], tn[1], t, 0.35, h, h+0.8, mullions=0)  # slit windows
    # --- central entrance/narthex: x 5..10.5, y -3..5.5
    B.box("wall", 5, 10.5, -3, 5.5, 0, 5.6)
    B.box("trim", 4.9, 10.65, -3.15, 5.65, 5.6, 5.9)
    B.box("roof", 5.2, 10.3, -2.8, 5.3, 5.9, 6.05)
    ee = ([10.5,-3],[10.5,5.5])
    for t in (0.22,0.5,0.78):
        B.door(ee[0], ee[1], t, w=1.5, h0=0.9, h1=3.2, double=True, transom=False)
        B.rect(ee[0], ee[1], t, 1.9, 3.7, 5.3, mullions=2)     # window grid above
    B.steps(ee[0], ee[1], 0.5, w=6.5, top=0.9, n=4)
    # --- education wing (centre/west): x -12..5, y -3.5..5.5
    B.box("wall", -12, 5, -3.5, 5.5, 0, 6.2)
    B.box("roof", -12.2, 5.2, -3.7, 5.7, 6.2, 6.45)
    en = ([5,5.5],[-12,5.5])
    for t in (0.15,0.35,0.55,0.75,0.92):
        B.rect(en[0], en[1], t, 1.5, 2.6, 4.6, mullions=1)
        B.rect(en[0], en[1], t, 1.5, 0.9, 2.1, mullions=1)
    # --- 1928 parish house (north): x -9..8, y 5.5..14.5, gable ridge E-W
    B.box("wall", -9, 8, 5.5, 14.5, 0, 6.0)
    B.box("trim", -9.15, 8.15, 5.35, 14.65, 0, 0.5)
    B.gable(-9, 8, 5.5, 14.5, 6.0, 8.8, axis="x", over=0.35)
    pe = ([8,5.5],[8,14.5])   # east gable end: round window + DH windows
    B.disc(pe[0], pe[1], 0.5, 1.15, 7.3, ring=True)
    for t in (0.25,0.75):
        B.rect(pe[0], pe[1], t, 1.05, 3.9, 5.5, mullions=0)
        B.rect(pe[0], pe[1], t, 1.05, 1.3, 2.9, mullions=0)
    pn = ([8,14.5],[-9,14.5])
    for t in (0.15,0.35,0.55,0.75,0.9):
        B.rect(pn[0], pn[1], t, 1.1, 3.9, 5.5, mullions=0)
        B.rect(pn[0], pn[1], t, 1.1, 1.3, 2.9, mullions=0)
    B.chimney(6.8, 8.6, 7.6, 9.6, w=0.85)    # twin chimneys near east gable
    B.chimney(6.8, 11.4, 7.6, 9.6, w=0.85)
    B.chimney(-7.5, 10.0, 7.8, 9.4, w=0.8)
    return B
def finish():
    B = build()
    result = write_model(REF, "Billings First Congregational Church", GERS, B,
        [0.62,0.36,0.27,1],[0.38,0.34,0.30,1],[0.20,0.28,0.36,1], EAVE, TOTAL, NOTE, texture="brick")
    mp = ROOT / f"public/models/montana/{REF}.gltf"
    out = {"ref": REF, "name": "Billings First Congregational Church", "manual": True, "method": "manual-bespoke",
     "script": f"models/montana/yellowstone/100012464/sculpt.py", "model": f"public/models/montana/{REF}.gltf",
     "bytes": mp.stat().st_size, "triangles": result["triangles"],
     "eaveHeightM": EAVE, "totalHeightM": TOTAL, "iterations": REVIEW["iterations"],
     "gaps": REVIEW["gaps"], "review": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
     "renders": REVIEW["renders"], "footprintMismatch": REVIEW["footprintMismatch"],
     "materials": {"nrhpRef": REF,
       "npsTextPdfUrl": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/{REF}.pdf",
       "npsPhotosPdfUrl": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/{REF}.pdf",
       "nrhpAssetUrl": f"https://npgallery.nps.gov/AssetDetail/NRIS/{REF}",
       "textCache": f".cache-nrhp-text/{REF}.txt (ABSENT - NPS Unknown Asset placeholder)",
       "photosCache": f".cache-nrhp-photos/{REF}.pdf (Unknown Asset PNG placeholder, not a PDF)",
       "photoPagesViewed": [], "captionPagesViewed": [],
       "evidenceQuotes": REVIEW["evidenceQuotes"], "overtureRelease": "2026-11-18.0", "gersId": GERS,
       "footprintSource": "public/models/montana/manifest.json + .cache-nrhp-match/overture-montana.json",
       "scriptPath": f"models/montana/yellowstone/100012464/sculpt.py", "reviewRenderPaths": REVIEW["renders"],
       "reviewPath": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
       "noPhotoTextures": True, "noGenericGenerator": True,
       "publishingNote": "GitHub later: model+metadata/text only, NO images (renders/photo side-by-sides stay local)."}}
    (ROOT/f"public/data/nrhp-enrich/manual-review/{REF}-result.json").write_text(json.dumps(out, indent=1))
    print(REF, out["bytes"], out["triangles"])
if __name__ == "__main__":
    finish()
