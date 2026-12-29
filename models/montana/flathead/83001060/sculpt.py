#!/usr/bin/env python3
"""MANUAL bespoke model: Granite Park Chalet (83001060), Glacier NP.
Built by hand from nomination Section 7 + Photos PDF pp.1,3,5,9,11,
13,15,17,19,21 viewed (captions pp.2,4,6,8,10,12,14,16,18,20,22),
NOT the generic generator. OSM footprint 0a640338 roots it: a rotated
(~47 deg) ~14x14 m outline = 48-ft gable width x 36-ft depth plus
front/rear balconies and wide eaves. Model built in local frame
(x = NW-SE width, front gable -y = SW, rear +y = NE, +x = SE side)
then rotated -42.7 deg in plan to the footprint orientation.

Evidence: 1914, Alpine/Swiss chalet, native stone and logs, two-story
48' x 36' with gabled cedar-shingle roof (pole rafters), 12' x 12'
one-story shed-roofed storeroom ell, south-facing on a knoll.
Second-floor Douglas-fir log joists extend through masonry walls to
form front and rear balconies serving eight guest rooms; casement
sash single/double 4-over-4 swinging windows. Photos: stone gable
front/rear with full-width (front) and partial (rear) log-post
balconies, log railings, exterior stairs (front NW end, rear centre),
stone chimney on ridge, SE side (p.1, looking north) with two upper
windows, lower window + door, shed ell at rear SE side; rear ell
sign "Entrance in Front" (p.3). Dormitory (Bldg 799, 36'x20', ~100 ft
away) and 1965 comfort station are separate buildings, NOT in this
footprint and not modeled.
Heights: ML/Overture 5.92 m is below the gable ridge in photos;
eave 6.2 m, ridge 9.6 m, chimney 10.4 m inferred (labeled).
"""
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

REF, GERS = "83001060", "0a640338-fc73-4545-bf27-a7fc23068dfa"
EAVE, RIDGE, TOTAL = 6.2, 9.6, 10.4
NOTE = ("Manual model from nomination Section 7 + Photos PDF pp.1,3,5,11,19,21; "
        "OSM footprint roots it (rotated ~47deg, 48ft gable width x 36ft depth "
        "plus balconies/eaves), ML height 5.92m rejected as below ridge, "
        "eave 6.2m/ridge 9.6m/chimney 10.4m inferred. Dormitory/comfort "
        "station separate, not modeled.")
REVIEW = {
 "iterations": 2,
 "photoPagesViewed": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22],
 "photoPagesZoomed": [1, 3, 5, 19],
 "renders": ["public/data/nrhp-enrich/manual-review/83001060-render1.png",
             "public/data/nrhp-enrich/manual-review/83001060-render2.png",
             "public/data/nrhp-enrich/manual-review/83001060-render2-rear.png",
             "public/data/nrhp-enrich/manual-review/83001060-render2-side.png"],
 "evidenceQuotes": [
  "main building is constructed of native stone and logs. It is a two-story structure, 48' X 36', with a gabled roof, and 12' X 12', one-story, shed roofed storeroom ell",
  "second floor is constructed of single span Douglas fir log joists, approximately 2 feet on center, which extend through the masonry walls to form front and rear balconies providing access to the eight second floor guests' rooms",
  "Casement sash is provided to each room by single or double 4 over 4, swinging windows",
  "cedar shingled roof is constructed of pole rafters and 1\" decking",
  "south-facing position on a knoll in a subalpine meadowland",
  "Building No. 799, the Granite Park Chalet Dormitory was built in 1913",
  "single story, stone structure, 36' X 20'",
  "set about 100' to the left rear of the main building and also faces south",
  "comfort station. The recently built structure (1965) of stone",
  "This building is not a historic building"],
 "gaps": [
  "48x36 ft read as 48-ft gable width (front/rear balconies serving 4+4 rooms, photo openings) x 36-ft depth; footprint outline ~14x14 m rotated includes balconies/wide eaves, so stone block is inset from footprint edges.",
  "Ell placed on SE side at rear (photo p.1 side view + p.3 rear view); exact ell junction inferred. NW side fenestration inferred (no clear photo); front/rear lower openings from photos pp.3,5,19 with counts approximate behind balcony posts/rails.",
  "Dormitory (Bldg 799) and comfort station are separate buildings ~100 ft away, outside this footprint: not modeled, flagged.",
  "ML height 5.92 m rejected; eave 6.2 m / ridge 9.6 m / chimney 10.4 m inferred from photo proportions. Stone/log/cedar colors from text + B/W photos.",
  "Photo captions' compass directions are inconsistent with a SW-facing gable front (e.g. p.5 'front view looking east'); orientation taken from footprint rotation + south-facing text."]}

W2, D2 = 7.3, 5.5          # half width (48 ft), half depth (36 ft)
BALC = 1.75                # balcony depth beyond gable faces
DECK = 3.15                # balcony deck height

def balcony(B, y_face, s, x0=-W2, x1=W2, stair=None):
    """Log-post balcony: deck, posts to ground, log railing, joist ends."""
    y_out = y_face + s * BALC
    ya, yb = sorted([y_face, y_out])
    B.box("roof", x0 - 0.15, x1 + 0.15, ya, yb, DECK - 0.22, DECK)
    xs = [x0 + i * (x1 - x0) / 6 for i in range(7)]
    for x in xs:  # log posts + joist ends under deck
        B.column(x, y_out - s * 0.18, 0, DECK - 0.1, r=0.21, mat="roof")
        B.box("roof", x - 0.09, x + 0.09, ya, yb, DECK - 0.42, DECK - 0.22)
    # railing: top/mid rails + balusters (gap at stair)
    for h in (DECK + 0.95, DECK + 0.5):
        B.box("roof", x0 - 0.1, x1 + 0.1, y_out - s * 0.16 - 0.06,
              y_out - s * 0.16 + 0.06, h - 0.07, h + 0.07)
    n = int((x1 - x0) / 0.55)
    for i in range(n + 1):
        x = x0 + i * (x1 - x0) / n
        if stair and abs(x - stair) < 0.75:
            continue
        B.box("roof", x - 0.045, x + 0.045, y_out - s * 0.16 - 0.045,
              y_out - s * 0.16 + 0.045, DECK, DECK + 0.95)
    for x in (x0, x1):  # side rails
        B.box("roof", x - 0.06, x + 0.06, ya, yb, DECK + 0.88, DECK + 1.02)

def stair_run(B, x_top, y, s, direction=1):
    """Exterior stair from balcony deck to ground, parallel to facade."""
    steps = 11
    for i in range(steps):
        h = DECK * (steps - i) / steps
        x = x_top + direction * (i + 0.5) * 0.30
        B.box("roof", x - 0.18, x + 0.18, y - 0.55, y + 0.55, h - 0.38, h)
    # stringer/rail diagonal approximated by sloped boxes segments
    for i in range(5):
        h = DECK * (1 - (i + 0.5) / 5) + 0.85
        x = x_top + direction * (i + 0.5) * 0.66
        B.box("roof", x - 0.36, x + 0.36, y + s * 0.48 - 0.05,
              y + s * 0.48 + 0.05, h - 0.06, h + 0.06)

def build():
    pts, _b = footprint(GERS)
    B = Builder(pts)   # centroid only; geometry in local frame, rotated later
    B.c = (0.0, 0.0)
    # stone main block + gable ends, wide-eave cedar roof
    B.box("wall", -W2, W2, -D2, D2, 0, EAVE)
    B.gable(-W2, W2, -D2, D2, EAVE, RIDGE, axis="y", over=0.85, gable_mat="wall")
    # stone chimney on ridge, offset toward rear (photo p.1)
    B.chimney(0, 1.6, 8.6, TOTAL, w=1.05, mat="wall")
    # balconies front (full width) + rear (NW portion; ell at SE rear)
    balcony(B, -D2, -1, stair=-6.2)
    balcony(B, D2, +1, x0=-W2, x1=2.6, stair=1.9)
    stair_run(B, -6.6, -D2 - BALC / 2, -1, direction=1)   # front NW stair
    # rear stair descending rearward from deck near ell
    for i in range(11):
        h = DECK * (11 - i) / 11
        y = D2 + BALC + (i + 0.5) * 0.30
        B.box("roof", 1.35, 2.45, y - 0.18, y + 0.18, h - 0.40, h)
    # shed-roof storeroom ell, SE side at rear (12x12 ft)
    ex0, ex1, ey0, ey1 = W2, W2 + 3.66, D2 - 3.66, D2
    B.box("wall", ex0, ex1, ey0, ey1, 0, 2.95)
    B.roof_quad("roof", ([ex0 - 0.15, ey0 - 0.25], 3.75), ([ex0 - 0.15, ey1 + 0.25], 3.75),
                ([ex1 + 0.35, ey1 + 0.25], 2.95), ([ex1 + 0.35, ey0 - 0.25], 2.95))
    ell_e = ([ex1, ey0], [ex1, ey1])
    B.rect(ell_e[0], ell_e[1], 0.5, 0.95, 1.15, 2.35, "accent", mullions=1)
    ell_n = ([ex0, ey1], [ex1, ey1])
    B.rect(ell_n[0], ell_n[1], 0.5, 0.95, 1.15, 2.35, "accent", mullions=1)

    # --- front gable (-y): 5 upper room openings, lower windows/door
    front = ([-W2, -D2], [W2, -D2])
    for x in (-5.7, -2.85, 0.0, 2.85, 5.7):
        t = (x + W2) / (2 * W2)
        B.rect(front[0], front[1], t, 1.25, DECK + 0.05, 5.75, "accent", mullions=1)
    for x, w in ((-5.4, 1.2), (-1.8, 1.1), (1.8, 1.1), (5.4, 1.2)):
        t = (x + W2) / (2 * W2)
        B.rect(front[0], front[1], t, w, 0.95, 2.45, "accent", mullions=1)
    B.door(front[0], front[1], 0.5, w=1.05, h0=0.1, h1=2.35, transom=False)
    # --- rear gable (+y): window over ell side + 3 door/window groups
    rear = ([W2, D2], [-W2, D2])
    def RT(x): return (W2 - x) / (2 * W2)
    B.rect(rear[0], rear[1], RT(5.6), 1.1, 3.6, 5.2, "accent", mullions=1)
    for x in (2.2, -1.4, -5.0):
        B.door(rear[0], rear[1], RT(x), w=1.0, h0=DECK + 0.02, h1=5.35, transom=False)
        B.rect(rear[0], rear[1], RT(x - 1.35), 1.05, DECK + 0.35, 5.25,
               "accent", mullions=1)
    for x in (5.6, 1.2, -2.6, -5.8):
        B.rect(rear[0], rear[1], RT(x), 1.1, 0.95, 2.4, "accent", mullions=1)
    B.door(rear[0], rear[1], RT(-0.6), w=1.0, h0=0.1, h1=2.3, transom=False)
    # --- SE side (+x, photo p.1): 2 upper, lower window + door, ell rear
    se = ([W2, -D2], [W2, D2])
    def ST(y): return (y + D2) / (2 * D2)
    for y in (-3.0, 0.8):
        B.rect(se[0], se[1], ST(y), 1.25, 3.75, 5.35, "accent", mullions=1)
    B.rect(se[0], se[1], ST(-3.0), 1.35, 0.95, 2.5, "accent", mullions=1)
    B.door(se[0], se[1], ST(0.8), w=1.05, h0=0.1, h1=2.4, transom=False)
    # --- NW side (-x): inferred, mirror rhythm fewer openings
    nw = ([-W2, D2], [-W2, -D2])
    def NT(y): return (D2 - y) / (2 * D2)
    for y in (-2.6, 1.6):
        B.rect(nw[0], nw[1], NT(y), 1.2, 3.75, 5.35, "accent", mullions=1)
        B.rect(nw[0], nw[1], NT(y), 1.2, 0.95, 2.45, "accent", mullions=1)
    # rotate local frame to footprint orientation (-42.7 deg in plan)
    th = math.radians(-42.7); c, s = math.cos(th), math.sin(th)
    for bucket in B.g.materials.values():
        for key in ("positions", "normals"):
            v = bucket[key]
            for i in range(0, len(v), 3):
                x, z = v[i], v[i + 2]
                v[i] = x * c + z * s
                v[i + 2] = -x * s + z * c
    return B

def main():
    result = write_model(REF, "Granite Park Chalet", GERS, build(),
                         [0.62, 0.57, 0.50, 1], [0.45, 0.38, 0.30, 1],
                         [0.16, 0.18, 0.20, 1], EAVE, TOTAL, NOTE,
                         texture="stone")
    out = {"ref": REF, "name": "Granite Park Chalet", "manual": True,
           "method": "manual-bespoke", "script": f"models/montana/flathead/83001060/sculpt.py",
           "model": f"public/models/montana/{REF}.gltf",
           "bytes": result["bytes"], "triangles": result["triangles"],
           "eaveHeightM": EAVE, "totalHeightM": TOTAL, "heightNote": NOTE,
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
               "review": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
               "reviewRenders": REVIEW["renders"],
               "script": f"models/montana/flathead/83001060/sculpt.py"},
           "provenanceNote": "Manual bespoke model from NRHP nomination Section 7 + Photos PDF viewed, render-vs-photo review loop; Overture footprint/GERS roots it. No generic generator, no photo textures. Coordinator merges manifest/by-GERS; GitHub later model+metadata/text only, no images."}
    p = ROOT / f"public/data/nrhp-enrich/manual-review/{REF}-result.json"
    p.write_text(json.dumps(out, indent=1))
    print(REF, result["bytes"], result["triangles"])

if __name__ == "__main__":
    main()
