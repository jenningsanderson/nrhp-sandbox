#!/usr/bin/env python3
"""MANUAL bespoke: Baatz Block (100010108), Great Falls, 1913.
NO NPS NOMINATION AVAILABLE: Text+Photos pdfhost both return 'Unknown
Asset' PNG placeholder (fetched sequentially 2026-12-17, viewed); listed
2024, not yet digitized. Sculpted from exterior photographs viewed
(2025 renovation front elevation + listing corner photo descriptions)
and published descriptions: 3-story brick former tavern/hotel/apartments,
original storefront + prismatic glass, historic wood windows, skylight
above main stair. Photo evidence: dark-red brick, tan brick corner/centre
piers, 8 upper windows/floor in 4 pairs, segmental-arch 3rd-floor,
rectangular 2nd-floor, decorative brick frieze + 'BAATZ BLOCK' parapet
panel, ground storefronts with transom band, west entry door.
FOOTPRINT FLAG (MAJOR): Overture polygon ~66x45m with east appendage
(whole block/merged neighbours) vs photo facade ~21m wide. Modeled
21x18m at NE of main rectangle, north facade on 2nd Ave S frontage
(y=21 edge), east wall to side street; rest of polygon left empty.
Height: ML 8.12m rejected for 3 tall stories+parapet; parapet 11.2m
by photo proportion (inferred, flagged)."""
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
REF, GERS = "100010108", "b9ed7183-14e2-42c7-99df-8b5113c7d347"
EAVE, TOTAL = 10.4, 11.2
NOTE = ("Manual model; NPS nomination Text/Photos not digitized ('Unknown Asset' "
 "placeholder fetched+viewed) - sculpted from exterior photos + published "
 "descriptions, labeled as such. 3-story dark-red brick, tan piers, 8 paired "
 "upper windows/floor, arched 3rd floor, frieze + BAATZ BLOCK parapet, "
 "storefront w/ prism transom. Footprint merged whole-block: modeled 21x18m "
 "at NE corner, flagged. Parapet 11.2m inferred (ML 8.12 rejected).")
REVIEW = {"iterations": 3, "photoPagesViewed": [], "captionPagesViewed": [],
 "renders": [f"public/data/nrhp-enrich/manual-review/{REF}-render1.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2-east.png"],
 "footprintMismatch": "MAJOR: Overture footprint ~66x45m polygon with east appendage (merged whole block/neighbours) vs ~21m photo facade. Modeled 21x18m at NE of main rectangle on north/2nd Ave S frontage; remainder of polygon left empty. Facade orientation/placement inferred from address+corner photos.",
 "evidenceQuotes": [
  "three-story Baatz Block housed a former tavern/cabaret, hotel and apartments. Built in 1913",
  "restored or preserved original features such as the skylight above the main stairwell, pressed tin ceilings, historic wood windows, the original storefront, prismatic glass windows",
  "Built in 1913 as a 40-room hotel",
  "dark red brick with lighter tan brick accents, decorative brickwork patterns below the roofline, and rows of white-framed windows - arched on the third floor and rectangular on the second (photo description, verified visually)"],
 "gaps": ["NO NOMINATION TEXT/PHOTOS: NPS pdfhost Text and Photos both return 'Unknown Asset' placeholder for this 2024 listing (fetched sequentially, viewed). Model from exterior photos + published descriptions only; Section 7 not read because unavailable.",
  "FOOTPRINT MAJOR mismatch (see footprintMismatch); placement/orientation within merged polygon inferred.",
  "Height inferred 11.2m parapet; Overture ML 8.12m rejected.",
  "East/south/rear fenestration inferred from side-photo descriptions; ground storefront layout partly obscured by renovation hoarding in photo.",
  "Parapet lettering suggested with blocks, not literal text geometry."]}
X0, X1, Y0, Y1 = -2.0, 19.0, 3.0, 21.0   # 21 x 18 m, north facade y=Y1
def build():
    footprint(GERS)  # provenance check; polygon itself is merged (flagged)
    B = Builder([(X0,Y0),(X1,Y0),(X1,Y1),(X0,Y1)]); g = B.g
    faces = {"north": ([X0,Y1],[X1,Y1]), "east": ([X1,Y1],[X1,Y0]),
             "south": ([X1,Y0],[X0,Y0]), "west": ([X0,Y0],[X0,Y1])}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.5, "trim", 0.06)
        B.strip(seg[0], seg[1], 4.15, 4.4, "wall", 0.12)       # storefront cornice band
        B.strip(seg[0], seg[1], 9.55, 10.05, "wall", 0.10)     # frieze band
        B.strip(seg[0], seg[1], EAVE, TOTAL, "wall", 0.16)     # parapet
    g.quad("roof", P([X0,Y0],10.3),P([X1,Y0],10.3),P([X1,Y1],10.3),P([X0,Y1],10.3), u=6, v=5, normal=[0,1,0])
    n = faces["north"]
    # tan piers: corners + centre (photo)
    for t, w in ((0.03,1.1),(0.5,1.2),(0.97,1.1)):
        B.rect(n[0], n[1], t, w, 0.5, 9.55, mat="trim", trim=False, mullions=0)
    # frieze dentils + parapet name panel blocks
    for i in range(28):
        B.rect(n[0], n[1], (i+0.5)/28, 0.34, 9.68, 9.95, mat="trim", trim=False, mullions=0)
    B.rect(n[0], n[1], 0.5, 13.0, 10.55, 11.05, mat="accent", trim=False, mullions=0)
    for i in range(9):  # BAATZ BLOCK lettering suggestion
        B.rect(n[0], n[1], 0.30+i*0.05, 0.55, 10.66, 10.94, mat="trim", trim=False, mullions=0)
    # upper windows: 4 pairs; 2nd rectangular, 3rd segmental arch
    for cx in (0.16, 0.36, 0.64, 0.84):
        for dt in (-0.038, 0.038):
            B.rect(n[0], n[1], cx+dt, 1.05, 5.15, 7.35, mullions=0)
            B.arch(n[0], n[1], cx+dt, 1.0, 7.95, 9.45)
    # ground storefront: west door, display windows, prism transom band
    B.door(n[0], n[1], 0.91, w=1.3, h0=0.15, h1=3.1, transom=False)
    for t in (0.18, 0.38, 0.68):
        B.rect(n[0], n[1], t, 3.4, 0.65, 3.05, mullions=2)
    for t in (0.18, 0.38, 0.68):
        B.rect(n[0], n[1], t, 3.4, 3.25, 3.95, mat="trim", trim=False, mullions=4)  # prism glass
    # east side: regular windows, storefront wrap at north end
    e = faces["east"]
    for t in (0.16, 0.38, 0.60, 0.82):
        B.rect(e[0], e[1], t, 1.05, 5.15, 7.35, mullions=0)
        B.arch(e[0], e[1], t, 1.0, 7.95, 9.45)
    B.rect(e[0], e[1], 0.14, 3.2, 0.65, 3.05, mullions=2)
    B.rect(e[0], e[1], 0.14, 3.2, 3.25, 3.95, mat="trim", trim=False, mullions=3)
    B.door(e[0], e[1], 0.55, w=1.1, h0=0.15, h1=2.9, transom=True)
    for t in (0.75, 0.9):
        B.rect(e[0], e[1], t, 1.1, 1.0, 2.9, mullions=0)
    # west party wall + south rear: plainer regular windows
    w = faces["west"]
    for t in (0.3, 0.65):
        B.rect(w[0], w[1], t, 1.0, 5.15, 7.35, mullions=0)
        B.rect(w[0], w[1], t, 1.0, 7.95, 9.3, mullions=0)
    s = faces["south"]
    for t in (0.15, 0.35, 0.55, 0.75, 0.9):
        B.rect(s[0], s[1], t, 1.05, 5.15, 7.35, mullions=0)
        B.rect(s[0], s[1], t, 1.0, 7.95, 9.3, mullions=0)
        B.rect(s[0], s[1], t, 1.1, 1.0, 2.9, mullions=0)
    B.door(s[0], s[1], 0.45, w=1.1, h0=0.15, h1=2.9, transom=False)
    # roof skylight over main stair (rehab evidence) + small penthouse
    B.box("accent", 6.5, 10.5, 10.0, 13.0, 10.3, 10.95)
    B.box("wall", 14.5, 17.5, 5.0, 8.0, 10.3, 11.6)
    return B
def finish():
    B = build()
    result = write_model(REF, "Baatz Block", GERS, B,
        [0.42,0.20,0.16,1],[0.35,0.33,0.32,1],[0.20,0.26,0.32,1], EAVE, TOTAL, NOTE, texture="brick")
    mp = ROOT / f"public/models/montana/{REF}.gltf"
    out = {"ref": REF, "name": "Baatz Block", "manual": True, "method": "manual-bespoke",
     "script": f"models/montana/cascade/100010108/sculpt.py", "model": f"public/models/montana/{REF}.gltf",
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
       "scriptPath": f"models/montana/cascade/100010108/sculpt.py", "reviewRenderPaths": REVIEW["renders"],
       "reviewPath": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
       "noPhotoTextures": True, "noGenericGenerator": True,
       "publishingNote": "GitHub later: model+metadata/text only, NO images (renders/photo side-by-sides stay local)."}}
    (ROOT/f"public/data/nrhp-enrich/manual-review/{REF}-result.json").write_text(json.dumps(out, indent=1))
    print(REF, out["bytes"], out["triangles"])
if __name__ == "__main__":
    finish()
