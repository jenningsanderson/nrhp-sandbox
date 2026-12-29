#!/usr/bin/env python3
"""MANUAL bespoke model: Granite Apartments (00001517), 214 E. Third St.,
Anaconda. Built by hand from nomination Section 7 + Photos PDF pp.1,3,5
viewed (all 6 pp.; captions pp.2,4,6), NOT the generic generator.

FOOTPRINT MISMATCH (major): matched Overture/OSM w1333151069 polygon is
an irregular ~50x53 m, 1,401 m2 outline (place: Southwest Montana
Community Health Center) -- it cannot be this rectangular 2-story,
8-unit block (3 bays wide x 4 bays long, photos pp.1/3/5). Model is
therefore the documented building at photo-proportioned 22.5x13.5 m
centered at origin, south front to -y, and must NOT be map-placed on
that footprint/centroid until coordinator rematches. ML height 4.53 m
also rejected (2 full stories + parapet in photos).

Evidence: pressed brick, concrete foundation/partial basement, flat
tar roof behind detailed brick cornice, brick pilasters with corbeled
caps outlining bays, belt courses, brick sills. South: engaged center
entry, steel door, 1-light transom, canvas awning; each flanking bay
3 pairs of 1/1 double-hung with fixed transoms per level; soldier
course over 1st-level, header courses above/below 2nd-level windows.
East/west: single 1/1 per bay per level (4 bays), wood head, brick
sill, segmental relieving arch. North rear: single + pair each side
per level, center rear entrances both levels, frame stair to upper.
Two interior + one exterior brick chimneys; 2nd-level skylights.
Removed shed-roof garage/storage at rear NOT modeled.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import json, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, write_model, ROOT

REF, GERS = "00001517", "cf0642d3-33fc-4c93-9de4-891b887f9eb5"
W, D, PARAPET = 22.5, 13.5, 7.6   # photo-proportioned, labeled inference
X, Y = W / 2, D / 2
NOTE = ("Manual model from nomination Section 7 + photos; FOOTPRINT "
        "MISMATCH: Overture/OSM w1333151069 is a 50x53m/1401m2 irregular "
        "polygon, not this rectangular block -- model is documented "
        "22.5x13.5m centered at origin, do not map-place on that "
        "footprint until rematched; parapet 7.6m from 2 stories+photos, "
        "ML height 4.53m rejected.")
REVIEW = {
 "iterations": 2,
 "photoPagesViewed": [1, 2, 3, 4, 5, 6],
 "photoPagesZoomed": [1, 3, 5],
 "renders": ["public/data/nrhp-enrich/manual-review/00001517-render1.png",
             "public/data/nrhp-enrich/manual-review/00001517-render2.png",
             "public/data/nrhp-enrich/manual-review/00001517-render2-rear.png"],
 "evidenceQuotes": [
  "two-story Granite Apartments at 214 East Third is rectangular in design, and is three bays wide and four bays long",
  "Pressed brick composes the walls, and there is a concrete foundation with a partial basement",
  "Brick pilasters with corbeled brick caps outline the bays",
  "detailed brick cornice, brick belt courses, and brick sills",
  "Two interior and one exterior brick chimneys also appear",
  "south facade of the building features an engaged entry on the first level of the bay",
  "Above the door is a one-light transom, and a new canvas awning shelters the engaged entry",
  "Each flanking bay features three pairs of 1-over-l doublehung windows with single-light, fixed transoms on each level",
  "Each bay of the east and west walls of the building houses a single 1-over-l double-hung window in each level",
  "segmental brick relieving arch",
  "rear (north) elevation displays a single double hung window unit and a pair of double hung window units in each level",
  "Centrally located on each level is a rear entrance that mimics the entrance on the south facade. A frame stairway accesses the entrance on the second level",
  "second level is also characterized by original skylights"],
 "gaps": [
  "FOOTPRINT MISMATCH (major): matched Overture/OSM w1333151069 polygon ~50x53 m / 1,401 m2, irregular, associated place Southwest Montana Community Health Center; not this rectangular block. Model built at documented form, photo-proportioned 22.5x13.5 m, centered at origin; must not be map-placed on that footprint/centroid until coordinator rematches to the actual Granite Apartments footprint at 214 E. Third St.",
  "No dimensions in text; 22.5x13.5 m plan and 7.6 m parapet inferred from 3-bay/4-bay counts, 8 units and photo proportions (door/window scale); ML height 4.53 m rejected as incompatible with 2 stories.",
  "Brick color from B/W photos + 'pressed brick' only (mid red-brown assumed); awning dark canvas as photographed.",
  "Rear frame stair/balcony simplified; skylight positions inferred; removed rear garage/storage shed not modeled."]}

def paired(B, a, b, t, h0, h1):
    """Paired 1/1 window with fixed transom light above (south front)."""
    B.rect(a, b, t, 1.35, h0, h1, "accent", trim=True, mullions=1)
    B.rect(a, b, t, 1.35, h1 + 0.08, h1 + 0.42, "accent", trim=True, mullions=1)

def build():
    B = Builder([[-X, -Y], [X, -Y], [X, Y], [-X, Y]])
    B.box("wall", -X, X, -Y, Y, 0, PARAPET - 0.45)          # main block
    B.box("trim", -X - .06, X + .06, -Y - .06, Y + .06, 0, 0.5)  # concrete found.
    # flat tar roof inset behind parapet + parapet/cornice cap
    B.box("roof", -X + .35, X - .35, -Y + .35, Y - .35, PARAPET - .5, PARAPET - .32)
    for (x0, x1, y0, y1) in [(-X-.12, X+.12, -Y-.12, -Y+.3), (-X-.12, X+.12, Y-.3, Y+.12),
                             (-X-.12, -X+.3, -Y, Y), (X-.3, X+.12, -Y, Y)]:
        B.box("wall", x0, x1, y0, y1, PARAPET - .45, PARAPET)
    # belt courses (brick, proud) front/back/sides
    for h in (3.5, 6.35):
        B.box("wall", -X-.09, X+.09, -Y-.14, -Y+.02, h, h + .22)
        B.box("wall", -X-.09, X+.09, Y-.02, Y+.14, h, h + .22)
        B.box("wall", -X-.14, -X+.02, -Y, Y, h, h + .22)
        B.box("wall", X-.02, X+.14, -Y, Y, h, h + .22)
    # pilasters with corbeled caps: front/back at bay divisions, sides per bay
    for px in (-X + .3, -3.75, 3.75, X - .3):
        for py in (-Y, Y):
            B.box("wall", px - .34, px + .34, py - .24, py + .24, 0.5, 6.85)
            B.box("wall", px - .46, px + .46, py - .32, py + .32, 6.85, 7.22)
    for py in (-Y + .3, -3.38, 0, 3.38, Y - .3):
        for px in (-X, X):
            B.box("wall", px - .24, px + .24, py - .34, py + .34, 0.5, 6.85)
            B.box("wall", px - .32, px + .32, py - .46, py + .46, 6.85, 7.22)
    south = ([-X, -Y], [X, -Y]); north = ([X, Y], [-X, Y])
    # south: 3 pairs per flanking bay, both levels; center entry + awning
    for cx in (-9.4, -7.5, -5.6, 5.6, 7.5, 9.4):
        t = (cx + X) / W
        paired(B, south[0], south[1], t, 0.95, 2.85)
        paired(B, south[0], south[1], t, 4.05, 5.95)
    B.rect(south[0], south[1], 0.5, 1.25, 0.25, 2.6, "accent", mullions=0)
    B.rect(south[0], south[1], 0.5, 1.25, 2.68, 3.05, "accent", mullions=0)
    B.roof_quad("accent", ([-1.25, -Y - 1.35], 2.95), ([1.25, -Y - 1.35], 2.95),
                ([1.25, -Y], 3.6), ([-1.25, -Y], 3.6))   # canvas awning
    B.steps(south[0], south[1], 0.5, w=1.8, top=0.25, n=2)
    # east/west: single segmental-arch window per bay per level
    for a, b in [([X, -Y], [X, Y]), ([-X, Y], [-X, -Y])]:
        for cy in (-5.05, -1.7, 1.7, 5.05):
            t = abs(cy + Y) / D if a[0] > 0 else abs(Y - cy) / D
            B.arch(a, b, t, 0.9, 1.0, 2.95)
            B.arch(a, b, t, 0.9, 4.1, 6.05)
    # north rear: single + pair each side, stacked center doors
    for cx, w in [(-8.6, .95), (-5.1, 1.5), (5.1, 1.5), (8.6, .95)]:
        t = (X - cx) / W
        B.rect(north[0], north[1], t, w, 1.0, 2.9, "accent", mullions=1 if w > 1 else 0)
        B.rect(north[0], north[1], t, w, 4.1, 6.0, "accent", mullions=1 if w > 1 else 0)
    B.rect(north[0], north[1], 0.5, 1.15, 0.2, 2.5, "accent", mullions=0)
    B.rect(north[0], north[1], 0.5, 1.15, 2.58, 2.92, "accent", mullions=0)
    B.rect(north[0], north[1], 0.5, 1.15, 3.75, 6.05, "accent", mullions=0)
    # frame stair + balcony to upper rear door (photo p.5)
    B.box("trim", -1.5, 1.5, Y, Y + 1.25, 3.55, 3.75)       # balcony deck
    for px in (-1.45, -0.75, 0, 0.75, 1.45):
        B.column(px, Y + 1.18, 3.75, 4.65, r=0.045, square=True)
    B.box("trim", -1.55, 1.55, Y + 1.1, Y + 1.26, 4.6, 4.72)  # rail
    for i in range(11):  # stair descending north, east of door
        hh = 3.55 * (11 - i) / 11
        B.box("trim", 0.55, 1.5, Y + 1.25 + i * .3, Y + 1.58 + i * .3, hh - .16, hh)
    # chimneys: exterior east + two interior; skylights
    B.box("wall", X, X + .75, 5.65, 6.55, 0, 9.0)
    B.box("trim", X - .05, X + .8, 5.6, 6.6, 8.85, 9.02)
    B.chimney(-8.0, 3.2, PARAPET - .4, 9.1, w=0.85)
    B.chimney(6.2, -2.4, PARAPET - .4, 8.9, w=0.85)
    for sx in (-5.5, 4.5):
        B.box("accent", sx - .8, sx + .8, -0.7, 0.7, PARAPET - .32, PARAPET - .05)
    return B

def main():
    result = write_model(REF, "Granite Apartments", GERS, build(),
                         [0.63, 0.45, 0.35, 1], [0.25, 0.24, 0.23, 1],
                         [0.27, 0.32, 0.37, 1], PARAPET, 9.1, NOTE,
                         texture="brick")
    out = {"ref": REF, "name": "Granite Apartments", "manual": True,
           "method": "manual-bespoke", "script": f"models/montana/deer_lodge/00001517/sculpt.py",
           "model": f"public/models/montana/{REF}.gltf",
           "bytes": result["bytes"], "triangles": result["triangles"],
           "eaveHeightM": PARAPET, "totalHeightM": 9.1, "heightNote": NOTE,
           "iterations": REVIEW["iterations"], "gaps": REVIEW["gaps"],
           "materials": {
               "nrhpAssetUrl": f"https://npgallery.nps.gov/AssetDetail/NRIS/{REF}",
               "textPdfUrl": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/{REF}.pdf",
               "photosPdfUrl": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/{REF}.pdf",
               "textCache": f".cache-nrhp-text/{REF}.txt (Section 7 read; cache-first, no NPS fetch this session)",
               "photosCache": f".cache-nrhp-photos/{REF}.pdf",
               "photoPagesViewed": REVIEW["photoPagesViewed"],
               "photoPagesZoomed": REVIEW["photoPagesZoomed"],
               "evidenceQuotes": REVIEW["evidenceQuotes"],
               "overtureRelease": "2026-11-18.0", "gersId": GERS,
               "footprintMismatch": True,
               "review": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
               "reviewRenders": REVIEW["renders"],
               "script": f"models/montana/deer_lodge/00001517/sculpt.py"},
           "provenanceNote": "Manual bespoke model from NRHP nomination Section 7 + Photos PDF viewed, render-vs-photo review loop; footprint mismatch flagged, model NOT rooted in matched footprint. No generic generator, no photo textures. Coordinator merges manifest/by-GERS; GitHub later model+metadata/text only, no images."}
    p = ROOT / f"public/data/nrhp-enrich/manual-review/{REF}-result.json"
    p.write_text(json.dumps(out, indent=1))
    print(REF, result["bytes"], result["triangles"])

if __name__ == "__main__":
    main()
