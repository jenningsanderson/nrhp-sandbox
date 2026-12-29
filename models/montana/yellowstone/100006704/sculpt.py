#!/usr/bin/env python3
"""MANUAL bespoke: Billings Communal Mausoleum (100006704), 1920-22, John G. Link.
NO NPS NOMINATION AVAILABLE: Text+Photos pdfhost return 'Unknown Asset'
PNG placeholder (fetched sequentially, viewed); listed 2021, not digitized.
Evidence: Historic Montana entry + Red Lodge Communal Mausoleum nomination
comparative description of Billings: 330-crypt reinforced concrete, simple
cruciform plan, barrel-roofed chapel flanked both sides by long flat-roofed
crypt wing, modified temple front with Tuscan columns + entablature on both
sides of recessed entry, entablatures support arch parapet at barrel roof,
smooth stucco veneer, little ornament; stained-glass memorial window.
Footprint 11.9x38.1m N-S rectangle fits wings N-S + chapel centre, front
east (Historic Montana caption: view looking west at mausoleum). Cruciform
protrusion of chapel east is inside footprint; polygon itself is plain
rectangle (ML simplification, flagged minor). Height ML 4.68m taken as
wing eave; barrel top 6.3m inferred."""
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
REF, GERS = "100006704", "83cbb1bc-52d9-4131-8dbc-c2f67340c4d7"
EAVE, TOTAL = 4.68, 6.3
NOTE = ("Manual model; NPS nomination Text/Photos not digitized ('Unknown Asset' "
 "placeholder fetched+viewed) - from Historic Montana + Red Lodge nomination "
 "comparative description. Cruciform stucco mausoleum: barrel-vault chapel, "
 "Tuscan-column temple front w/ recessed entry + arch parapet, long flat-roof "
 "crypt wings N-S. Wing eave 4.68m Overture; barrel top 6.3m inferred.")
REVIEW = {"iterations": 2, "photoPagesViewed": [], "captionPagesViewed": [],
 "renders": [f"public/data/nrhp-enrich/manual-review/{REF}-render1.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2-west.png"],
 "footprintMismatch": "Minor: Overture footprint is a plain 11.9x38.1m N-S rectangle; evidence plan is cruciform. Chapel protrusion/portico modeled inside the rectangle (wings recessed west of chapel front), so model occupies footprint but wing east walls sit ~2.4m inside polygon east edge.",
 "evidenceQuotes": [
  "simple cruciform plan, comprised of a barrel-roofed chapel flanked on both sides by a long, flat-roofed crypt wing",
  "chapel features a modified temple front comprised of Tuscan columns and an entablature on both sides (one each) of a recessed entry",
  "two entablatures support either end of an arch parapet at the chapel's barrel roof",
  "exterior walls are finished by a smooth veneer stucco",
  "330-crypt reinforced concrete facility",
  "austere, classical design - which featured a symmetrical cruciform (cross-shaped) plan, barrel-vaulted roof, and columned portico (Historic Montana)"],
 "gaps": ["NO NOMINATION TEXT/PHOTOS: NPS pdfhost returns 'Unknown Asset' placeholder (fetched sequentially, viewed). Exterior photo search results were other mausoleums and were rejected; model from Historic Montana text + Red Lodge nomination comparative passage only.",
  "Barrel top 6.3m, chapel/wing split, window counts inferred; wing eave = Overture height 4.68m.",
  "Footprint rectangle vs cruciform plan (see footprintMismatch).",
  "Stained-glass memorial window placed at west chapel end (interior photos show it at far end); exterior visibility unverified."]}
def build():
    pts, _ = footprint(GERS)
    B = Builder([(-5.9,-19),(5.9,-19),(5.9,19),(-5.9,19)]); g = B.g
    # crypt wings N + S: x -5.6..3.4, flat roof; chapel centre x -5.6..5.7, y -6.2..6.2
    for y0, y1 in ((-18.8,-6.2),(6.2,18.8)):
        B.box("wall", -5.6, 3.4, y0, y1, 0, EAVE)
        B.box("trim", -5.75, 3.55, y0-0.12, y1+0.12, EAVE-0.32, EAVE)       # cornice
        B.box("roof", -5.4, 3.2, y0+0.2, y1-0.2, EAVE, EAVE+0.14)          # flat roof
        B.box("trim", -5.75, 3.55, y0-0.12, y1+0.12, 0, 0.45)              # base
    B.box("wall", -5.6, 4.6, -6.2, 6.2, 0, 4.9)                            # chapel body
    B.box("trim", -5.75, 4.75, -6.35, 6.35, 0, 0.45)
    # barrel vault over chapel, axis E-W, segmented
    seg = 14
    for i in range(seg):
        a0 = math.pi*i/seg; a1 = math.pi*(i+1)/seg
        y_a, h_a = -6.2*math.cos(a0), 4.9 + 1.4*math.sin(a0)
        y_b, h_b = -6.2*math.cos(a1), 4.9 + 1.4*math.sin(a1)
        B.roof_quad("roof", ([-5.6,y_a],h_a), ([4.9,y_a],h_a), ([4.9,y_b],h_b), ([-5.6,y_b],h_b))
    # arch parapet at east front of barrel (segmented band)
    for i in range(seg):
        a0 = math.pi*i/seg; a1 = math.pi*(i+1)/seg
        y_a, h_a = -6.35*math.cos(a0), 4.85 + 1.45*math.sin(a0)
        y_b, h_b = -6.35*math.cos(a1), 4.85 + 1.45*math.sin(a1)
        B.roof_quad("trim", ([5.55,y_a],h_a-0.55), ([5.55,y_b],h_b-0.55), ([5.55,y_b],h_b), ([5.55,y_a],h_a))
    # temple front: entablatures both sides of recessed entry + Tuscan columns
    for y0, y1 in ((-6.2,-1.7),(1.7,6.2)):
        B.box("trim", 4.6, 5.7, y0, y1, 4.35, 4.9)                          # entablature
        B.box("wall", 4.6, 5.15, y0, y1, 0.45, 4.35)                        # front wall panels
    for y in (-5.6,-3.9,-2.2,2.2,3.9,5.6):
        B.column(5.45, y, 0.45, 4.35, r=0.30)
    # recessed entry: dark double door + steps east
    east = ([4.6,-6.2],[4.6,6.2])
    B.door(east[0], east[1], 0.5, w=2.2, h0=0.45, h1=3.6, double=True, transom=True)
    B.steps(east[0], east[1], 0.5, w=3.4, top=0.45, n=3)
    # wing east windows: small, regular (crypt corridors)
    for y in (-16.5,-13.5,-10.5,-8.0,8.0,10.5,13.5,16.5):
        segm = ([3.4,y-1.2],[3.4,y+1.2])
        B.rect(segm[0], segm[1], 0.5, 0.85, 2.2, 3.7, mullions=0)
    # wing end walls (N/S): single window + cross suggestion panel
    for y, sgn in ((-18.8,-1),(18.8,1)):
        segm = ([-5.6,y],[3.4,y])
        B.rect(segm[0], segm[1], 0.5, 0.95, 2.1, 3.8, mullions=0)
        B.rect(segm[0], segm[1], 0.5, 0.22, 3.95, 4.5, mat="trim", trim=False, mullions=0)
        B.rect(segm[0], segm[1], 0.5, 0.62, 4.18, 4.36, mat="trim", trim=False, mullions=0)
    # west side: corridor windows + stained-glass chapel window
    for y in (-15,-11,-8,8,11,15):
        segm = ([-5.6,y+1.2],[-5.6,y-1.2])
        B.rect(segm[0], segm[1], 0.5, 0.85, 2.2, 3.7, mullions=0)
    west = ([-5.6,6.2],[-5.6,-6.2])
    B.arch(west[0], west[1], 0.5, 2.6, 1.4, 5.2)
    for dt in (-0.09, 0.09):
        B.rect(west[0], west[1], 0.5+dt, 0.7, 1.6, 4.4, mullions=0)
    return B
def finish():
    B = build()
    result = write_model(REF, "Billings Communal Mausoleum", GERS, B,
        [0.90,0.86,0.78,1],[0.48,0.47,0.44,1],[0.22,0.26,0.30,1], EAVE, TOTAL, NOTE, texture="ashlar")
    mp = ROOT / f"public/models/montana/{REF}.gltf"
    out = {"ref": REF, "name": "Billings Communal Mausoleum", "manual": True, "method": "manual-bespoke",
     "script": f"models/montana/yellowstone/100006704/sculpt.py", "model": f"public/models/montana/{REF}.gltf",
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
       "scriptPath": f"models/montana/yellowstone/100006704/sculpt.py", "reviewRenderPaths": REVIEW["renders"],
       "reviewPath": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
       "noPhotoTextures": True, "noGenericGenerator": True,
       "publishingNote": "GitHub later: model+metadata/text only, NO images (renders/photo side-by-sides stay local)."}}
    (ROOT/f"public/data/nrhp-enrich/manual-review/{REF}-result.json").write_text(json.dumps(out, indent=1))
    print(REF, out["bytes"], out["triangles"])
if __name__ == "__main__":
    finish()
