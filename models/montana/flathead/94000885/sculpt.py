#!/usr/bin/env python3
"""MANUAL bespoke: Flathead Wholesale Grocery (94000885), Kalispell.
Read Section 7 + Photos PDF pp.1,3,5,7,9,11 (captions even):
p.1 SW corner: west 3-bay end (tall upper windows, awning lower
windows, mural, basement windows), long south elevation with raised
loading dock + shed canopy on posts + railing, stepped parapet;
p.3 south dock close: 3 small upper sliding windows, double doors,
canopy brackets; p.5 east end upper windows + light rear addition;
p.7 west mural + south-west office windows/awnings, side stair;
p.9 south elevation/dock full length; p.11 north rear plywood
addition, 3 large bays, flat roof, main brick parapet behind.
Text: two-story brick American bond (header every 7th row), parapet
minor corbel + metal coping, 1/1 wood double-hung, brick sills,
corbeled belts above lintel rows, 3 small sliding sash center south
2nd floor, 1915 size 50x150ft, south platform 3 double doors with
9 lights + metal platform roof, rear plywood addition metal roof
3 large bays, office SW corner, mural west 12x16ft, awnings 1941.
Footprint OSM rectangle 34.3x14.2m rotated 15deg (width matches
50ft; length short of 150ft, see mismatch). Local x=east(ENE),
y=north; rotate 15. Parapet 7.6m photo/text (ML 4.77 set aside)."""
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
from manual_lib import Builder, footprint, write_model, ROOT
REF, GERS = "94000885", "d9961953-87c2-4880-9061-55ea7cf0a2a0"
EAVE, TOTAL = 7.6, 7.85
NOTE = ("Manual model from nomination Section 7 + Photos pp.1,3,5,7,9,11; "
        "two-story brick warehouse, parapet/corbel coping, south loading "
        "dock with canopy, north plywood rear addition, west mural; "
        "parapet 7.6m (Overture ML height 4.77m set aside).")
REVIEW = {"iterations": 2, "photoPagesViewed": [1, 3, 5, 7, 9, 11],
 "captionPagesViewed": [2, 4, 6, 8, 10, 12],
 "renders": [f"public/data/nrhp-enrich/manual-review/{REF}-render1.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2-north.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-photo-vs-render.png"],
 "evidenceQuotes": [
  "twostory brick commercial building is laid up in American bond, with every 7th row a header row",
  "parapet has some minor corbel detail, and the coping is metal",
  "windows are one-over-one-light wooden double-hung units with brick sills and corbeled belts above each lintel row",
  "three small sliding sash replacement windows in the center of the south elevation, on the second floor",
  "in January of 1915 the building was described as a two-story structure, 50' X 150'",
  "rear addition is constructed of plywood and has a metal roof. It has three large bays",
  "south platform has three double doors with nine lights that open out",
  "office of the wholesale grocery was located in the southwest corner",
  "painted a 12' X 16' mural on the west side of the building",
  "fabric awnings over the first-floor office windows"],
 "gaps": ["Parapet height inferred from two-story warehouse proportions in photos; ML 4.77m set aside as too low.",
  "Painted cornice signage ('KALISPELL GROCERY COMPANY' / later 'THE LOADING DOCK') not lettered; mural shown as plain light panel, no image.",
  "North (rail) platform removed 1981-82 per text; not modeled. Small non-contributing shed behind not modeled.",
  "Rear addition bay/door positions from photo p.11; exact spacing inferred."],
 "footprintMismatch": "Moderate: OSM rectangle 34.3x14.2m at 15deg followed for main block (width matches text 50ft=15.2m approx) but length is ~11m short of text 150ft=45.7m; south dock platform/canopy and north rear addition protrude beyond the polygon (polygon is main block only). Model does not stretch to 45.7m; coordinator may check join/scale."}

def build():
    pts, _ = footprint(GERS); B = Builder(pts)
    # main brick block, basement plinth, parapet + corbel + coping
    B.box("trim", -17.1, 17.1, -7.1, 7.1, 0, 0.7)
    B.box("wall", -17, 17, -7, 7, 0, 7.05)
    B.box("accent", -16.7, 16.7, -6.7, 6.7, 6.85, 7.05)  # flat roof behind parapet
    for (a, b) in [([-17, -7], [17, -7]), ([17, 7], [-17, 7]),
                   ([-17, 7], [-17, -7]), ([17, -7], [17, 7])]:
        B.strip(a, b, 7.05, EAVE, "wall", 0.02)   # parapet band
        B.strip(a, b, 7.05, 7.32, "wall", 0.16)   # corbel course
        B.strip(a, b, 7.55, 7.85, "trim", 0.13)   # metal coping
        B.strip(a, b, 4.55, 4.72, "wall", 0.1)    # corbeled belt, upper lintels approx
    B.chimney(12.5, 3.5, 7.3, 8.6, w=0.8, mat="wall")
    B.box("accent", -13.5, -12.7, 2.5, 3.3, 7.3, 8.2)  # roof vent/stack west (photo p.1)
    # west end: 3 tall upper + 3 awning lower windows, mural panel, basement windows
    west = ([-17, 7], [-17, -7])
    for t in (0.22, 0.4, 0.58):
        B.rect(west[0], west[1], t, 0.95, 4.9, 7.0, mullions=0)
        B.rect(west[0], west[1], t, 1.15, 1.6, 3.6, mullions=1)
        # awning slab over lower window
        n, L = B.outward(west[0], west[1])
        cx = west[0][0] + (west[1][0] - west[0][0]) * t; cy = west[0][1] + (west[1][1] - west[0][1]) * t
        B.roof_quad("roof", ([cx, cy - 0.75], 3.85), ([cx, cy + 0.75], 3.85),
                    ([cx - 0.85, cy + 0.75], 3.45), ([cx - 0.85, cy - 0.75], 3.45))
    B.poly(west[0], west[1], 0.82, 4.4, [(-.5, 0.8), (.5, 0.8), (.5, 4.6), (-.5, 4.6)], "trim", 0.08)
    for t in (0.18, 0.34, 0.5):
        B.rect(west[0], west[1], t, 0.8, 0.18, 0.62, mullions=0)
    # east end: 3 upper windows (photo p.5), basement windows
    east = ([17, -7], [17, 7])
    for t in (0.3, 0.5, 0.7):
        B.rect(east[0], east[1], t, 0.95, 4.9, 7.0, mullions=0)
        B.rect(east[0], east[1], t, 0.8, 0.18, 0.62, mullions=0)
    # south elevation: office windows west, 3 small upper sliders center,
    # 3 nine-light double doors onto dock, upper windows east
    south = ([17, -7], [-17, -7])  # t from east
    for t in (0.86, 0.93):  # office (SW)
        B.rect(south[0], south[1], t, 1.3, 1.7, 3.7, mullions=1)
    B.door(south[0], south[1], 0.79, w=1.0, h0=1.1, h1=3.4, transom=False)
    for t in (0.42, 0.5, 0.58):  # small sliding sash, 2nd floor center
        B.rect(south[0], south[1], t, 1.05, 5.5, 6.55, mullions=1)
    for t in (0.2, 0.45, 0.68):  # dock double doors, 9 lights suggested by mullions
        B.door(south[0], south[1], t, w=2.0, h0=1.1, h1=3.9, double=True, transom=False)
    # south loading dock: platform, canopy on posts+brackets, railing, stairs
    B.box("trim", -13.5, 16.8, -9.7, -7.0, 0, 1.1)
    B.roof_quad("roof", ([-14.0, -6.9], 4.75), ([17.2, -6.9], 4.75),
                ([17.2, -10.1], 4.05), ([-14.0, -10.1], 4.05))
    for i in range(9):
        x = -13.0 + i * 3.7
        B.column(x, -9.55, 1.1, 4.12, r=0.09, square=True)
        B.box("trim", x - 0.06, x + 0.06, -9.55, -8.55, 3.55, 3.68)  # bracket arm
    for h in (1.65, 2.15):  # railing rails
        B.box("trim", -13.5, 16.8, -9.72, -9.62, h, h + 0.07)
    for i in range(16):
        x = -13.2 + i * 2.0
        B.box("trim", x - 0.04, x + 0.04, -9.72, -9.62, 1.1, 2.2)
    B.steps(south[0], south[1], 0.79, w=1.6, top=1.1, n=5)  # office/dock stair west
    # north rear plywood addition: light walls, flat metal roof, 3 bays
    B.box("trim", -14.5, 14.5, 7.0, 10.6, 0, 4.15)
    B.box("roof", -14.8, 14.8, 6.9, 10.9, 4.15, 4.38)
    north_add = ([-14.5, 10.6], [14.5, 10.6])
    for t in (0.18, 0.55, 0.85):
        B.door(north_add[0], north_add[1], t, w=2.6, h0=0.15, h1=3.3, double=True, transom=False)
    for t in (0.36, 0.7):
        B.rect(north_add[0], north_add[1], t, 0.8, 2.6, 3.5, mullions=1)
    # main north upper windows peeking above addition
    north = ([-17, 7], [17, 7])
    for t in (0.15, 0.85):
        B.rect(north[0], north[1], t, 0.95, 5.0, 6.9, mullions=0)
    rotate(B, 15)
    return B

def rotate(B, deg):
    th = math.radians(deg); c, s = math.cos(th), math.sin(th)
    for bucket in B.g.materials.values():
        for key in ("positions", "normals"):
            v = bucket[key]
            for i in range(0, len(v), 3):
                x, y = v[i], -v[i+2]
                v[i] = x*c - y*s; v[i+2] = -(x*s + y*c)
def finish(name, B, wall, roof, accent, texture):
    result = write_model(REF, name, GERS, B, wall, roof, accent, EAVE, TOTAL, NOTE, texture=texture)
    model_path = ROOT / f"public/models/montana/{REF}.gltf"
    out = {"ref": REF, "name": name, "manual": True, "method": "manual-bespoke",
     "script": f"models/montana/flathead/94000885/sculpt.py", "model": f"public/models/montana/{REF}.gltf",
     "bytes": model_path.stat().st_size, "triangles": result["triangles"],
     "eaveHeightM": EAVE, "totalHeightM": TOTAL, "iterations": REVIEW["iterations"],
     "gaps": REVIEW["gaps"], "review": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
     "renders": REVIEW["renders"], "footprintMismatch": REVIEW["footprintMismatch"],
     "materials": {"nrhpRef": REF,
       "npsTextPdfUrl": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/{REF}.pdf",
       "npsPhotosPdfUrl": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/{REF}.pdf",
       "nrhpAssetUrl": f"https://npgallery.nps.gov/AssetDetail/NRIS/{REF}",
       "textCache": f".cache-nrhp-text/{REF}.txt", "photosCache": f".cache-nrhp-photos/{REF}.pdf",
       "photoPagesViewed": REVIEW["photoPagesViewed"], "captionPagesViewed": REVIEW["captionPagesViewed"],
       "evidenceQuotes": REVIEW["evidenceQuotes"], "overtureRelease": "2026-11-18.0", "gersId": GERS,
       "footprintSource": "public/models/montana/manifest.json + .cache-nrhp-match/overture-montana.json",
       "scriptPath": f"models/montana/flathead/94000885/sculpt.py", "reviewRenderPaths": REVIEW["renders"],
       "reviewPath": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
       "noPhotoTextures": True, "noGenericGenerator": True,
       "publishingNote": "GitHub later: model+metadata/text only, NO images (renders/photo side-by-sides stay local)."}}
    (ROOT/f"public/data/nrhp-enrich/manual-review/{REF}-result.json").write_text(json.dumps(out, indent=1))
    print(REF, out["bytes"], out["triangles"])
if __name__ == "__main__":
    finish("Flathead Wholesale Grocery", build(), [0.55,0.32,0.26,1], [0.30,0.29,0.28,1], [0.16,0.20,0.24,1], "brick")
