#!/usr/bin/env python3
"""MANUAL bespoke model: Raymond Hough House (87001242), 312 S. Second,
Bridger. Built by hand from nomination Section 7 (inventory physical
description) + Photos PDF p.1 viewed (p.2 caption: looking west,
Feb 1987), NOT the generic generator. Overture/Microsoft ML footprint
dea198f1 (18.1x11.6 m, 190 m2) roots it within its extents: front
east (+x), porch/bay south projection in footprint.

Evidence: 1910, irregular wood-frame clapboard 2-story Queen Anne/
Colonial Revival, basic rectangular plan, hipped roof (black asphalt
shingles), formed concrete foundation, 1,210 sq ft/floor, 532 sq ft
open porch. Gable-roofed 2-story polygonal bay front (east), 1-story
polygonal bay south, 1-story gable projection rear (west).
Commodious clipped-corner porch wraps front (east) and south,
apron framed/wood-shingled, roof on Doric columns; concrete steps
to front oval-glass wood door. Front bay: central cottage window
flanked by 1/1 double-hung; most windows 1/1; tripartite fixed in
gable ends of front/southern bays; fixed hipped-roof dormer windows;
two small 4x4 diamond multi-pane fixed windows; all sash black.
Three-bay garage at rear of lot non-contributing, NOT modeled.
Heights: ML 4.72 m too low for 2 stories+hip; eave 6.6 m, front
gable 9.8 m, hip ridge 9.4 m inferred from text+photo (labeled).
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

REF, GERS = "87001242", "dea198f1-6e6b-462a-92a4-6681bb91c274"
EAVE, RIDGE = 6.6, 9.4
NOTE = ("Manual model from nomination Section 7 + photo p.1; ML footprint "
        "roots it (18.1x11.6m incl. porch/rear projection, area larger "
        "than 1210sqft/floor+532sqft porch), ML height 4.72m rejected, "
        "eave 6.6m/hip ridge 9.4m/front gable 9.8m inferred.")
REVIEW = {
 "iterations": 2,
 "photoPagesViewed": [1, 2],
 "photoPagesZoomed": [1],
 "renders": ["public/data/nrhp-enrich/manual-review/87001242-render1.png",
             "public/data/nrhp-enrich/manual-review/87001242-render2.png",
             "public/data/nrhp-enrich/manual-review/87001242-render2-south.png"],
 "evidenceQuotes": [
  "irregularly shaped, wood frame, clapboard-sided two story residence combines elements of the Queen Anne and Colonial Revival styles",
  "house is of a basic rectangular plan with a hipped roof",
  "gable roofed two story polygonal bay projects in the front (east) facade, a one story polygonal bay on the south facade, and a one story gable roofed projection to the rear",
  "commodious, clipped-corner porch wraps around the front (east) and south facades",
  "porch apron is framed in and covered with wooden shingles and the roof is supported by Doric columns",
  "Concrete steps lead up to the front oval glass, wooden door",
  "front bay window is finished with a central cottage window flanked by two, one-over-one double hung sash",
  "triparite fixed windows in the gable end of the front and southern bays",
  "fixed windows of the hipped roof dormers",
  "All window sash is painted black. The roof is covered with black asphalt shingles",
  "three bay garage sets at the back of the lot and is not considered to be a contributing structure"],
 "gaps": [
  "Single front photo (looking west); north/west/rear fenestration inferred from text + footprint. South polygonal bay and rear gable projection modeled from text, not photographed.",
  "ML footprint 190 m2 exceeds documented 1,210 sq ft/floor + 532 sq ft porch (~161 m2); model kept within footprint extents but main block sized from text/photo. ML height 4.72 m rejected; eave 6.6 m / ridge 9.4 m / gable 9.8 m inferred.",
  "Clapboard color light/white from B/W photo (not stated in text); black sash and black roof are documented. Oval door glass simplified to oval accent; diamond windows simplified to small squares.",
  "Non-contributing rear garage not modeled."]}

def bay(B, cx, cy, r, h1, facing="E"):
    """Polygonal (half-octagon) bay; returns front facet endpoints."""
    pts = []
    for i in range(5):
        ang = math.radians(-67.5 + i * 33.75) if facing == "E" else math.radians(202.5 + i * 33.75)
        # east bay: angles around +x; south bay handled by caller rotation-free coords
        pts.append([cx + r * math.cos(ang), cy + r * math.sin(ang)])
    if facing == "S":
        pts = [[cx + r * math.sin(math.radians(-67.5 + i * 33.75)),
                cy - r * math.cos(math.radians(-67.5 + i * 33.75))] for i in range(5)]
    for i in range(4):
        B.wall(pts[i], pts[i + 1], h1, "wall", 0.0)
    return pts

def build():
    pts, _b = footprint(GERS)
    B = Builder(pts)
    # main block + rear (west) 1-story gable projection
    B.box("wall", -5.0, 6.0, -4.5, 5.0, 0, EAVE)
    B.box("wall", -9.4, -5.0, -3.0, 2.6, 0, 3.4)
    B.gable(-9.65, -4.8, -3.25, 2.85, 3.4, 5.3, axis="x", over=0.0)
    B.box("trim", -5.08, 6.08, -4.58, 5.08, 0, 0.45)        # concrete found.
    # main hipped roof + hipped dormers N/S
    B.hip(-5.35, 6.35, -4.85, 5.35, EAVE, RIDGE, inset=3.6, over=0.0)
    for cy, s in [(4.35, 1), (-3.85, -1)]:
        B.box("wall", -0.6, 1.1, cy - .75, cy + .75, 7.15, 8.2)
        B.hip(-0.8, 1.3, cy - .95, cy + .95, 8.2, 8.85, inset=0.8, over=0.0)
        a, b = [-0.6, cy + s * .76], [1.1, cy + s * .76]
        B.rect(a, b, 0.5, 0.95, 7.4, 8.05, "accent", mullions=1)
    # front (east) 2-story polygonal bay + gable above
    fb = bay(B, 6.0, -1.5, 2.15, EAVE, "E")
    for i in (1, 2):  # front facets: cottage center + flanking 1/1, both floors
        a, b = fb[i], fb[i + 1]
        B.rect(a, b, 0.5, 1.05, 1.25, 2.85, "accent", mullions=0)
        B.rect(a, b, 0.5, 1.15, 4.15, 5.95, "accent", mullions=0)
    for i in (0, 3):
        a, b = fb[i], fb[i + 1]
        B.rect(a, b, 0.5, 0.7, 1.35, 2.8, "accent", mullions=0)
        B.rect(a, b, 0.5, 0.7, 4.25, 5.85, "accent", mullions=0)
    B.gable(4.6, 8.35, -3.85, 0.85, EAVE, 9.8, axis="x", over=0.0)
    gable_e = ([8.36, -3.85], [8.36, 0.85])                  # tripartite gable windows
    for t in (0.32, 0.5, 0.68):
        B.rect(gable_e[0], gable_e[1], t, 0.5, 7.55, 8.5, "accent", mullions=0)
    # south 1-story polygonal bay (under porch wrap)
    sb = bay(B, 1.8, -4.5, 1.7, 3.35, "S")
    for i in (1, 2):
        B.rect(sb[i], sb[i + 1], 0.5, 0.85, 1.2, 2.75, "accent", mullions=0)
    # --- wraparound clipped-corner porch, east + south
    # deck/apron (shingle apron = wall mat), clipped SE corner via diagonal wall
    B.box("wall", 6.0, 8.55, -3.9, 5.25, 0, 1.02)           # east porch apron
    B.box("wall", -2.6, 6.9, -6.15, -4.5, 0, 1.02)          # south porch apron
    B.wall([8.55, -3.9], [6.9, -6.15], 1.02, "wall", 0.0)   # clipped corner
    B.box("trim", 5.95, 8.6, -4.45, 5.3, 1.02, 1.16)        # deck cap
    B.box("trim", -2.65, 6.0, -6.2, -4.45, 1.02, 1.16)
    # porch hip roof: east + south slabs meeting at clipped corner
    B.hip(5.8, 8.8, -4.65, 5.5, 3.55, 4.35, inset=1.35, over=0.0)
    B.hip(-2.85, 6.2, -6.4, -4.3, 3.55, 4.35, inset=1.0, over=0.0)
    # Doric columns east + south + clipped corner
    for py in (-3.7, -3.35, 0.35, 1.2, 3.4, 5.0):
        B.column(8.35, py, 1.16, 3.55, r=0.14)
    for px in (-2.35, -0.2, 2.0, 4.2, 6.2):
        B.column(px, -5.95, 1.16, 3.55, r=0.14)
    B.column(7.75, -5.35, 1.16, 3.55, r=0.14)
    # front door (oval glass) north of bay + concrete steps through porch
    front = ([6.0, 0.9], [6.0, 5.0])
    B.rect(front[0], front[1], 0.48, 1.05, 1.16, 3.35, "accent", mullions=0)
    B.disc(front[0], front[1], 0.48, 0.52, 2.75, "trim", off=0.1, seg=12)
    for i in range(4):
        hh = 1.16 * (4 - i) / 4
        B.box("trim", 8.55 + i * .3, 8.85 + i * .3, 2.15, 3.75, 0, hh)
    B.rect(front[0], front[1], 0.82, 1.15, 1.35, 2.9, "accent", mullions=1)
    B.rect(front[0], front[1], 0.48, 1.5, 4.3, 5.9, "accent", mullions=1)  # 2nd fl. wide
    B.rect(front[0], front[1], 0.85, 0.95, 4.3, 5.9, "accent", mullions=0)
    # north + south + west windows (inferred counts), diamond windows
    north = ([-5.0, 5.0], [6.0, 5.0])
    for cx in (-3.4, -0.6, 2.4, 4.8):
        t = (cx + 5.0) / 11.0
        B.rect(north[0], north[1], t, 0.95, 1.35, 2.9, "accent", mullions=0)
        B.rect(north[0], north[1], t, 0.95, 4.3, 5.9, "accent", mullions=0)
    B.rect(north[0], north[1], 0.62, 0.42, 3.45, 3.87, "accent", mullions=0)  # diamond
    south = ([6.0, -4.5], [-5.0, -4.5])
    for cx in (-3.6, -1.2, 4.6):
        t = (6.0 - cx) / 11.0
        B.rect(south[0], south[1], t, 0.95, 4.3, 5.9, "accent", mullions=0)
    B.rect(south[0], south[1], 0.78, 0.95, 1.35, 2.9, "accent", mullions=0)
    B.rect(south[0], south[1], 0.45, 0.42, 3.45, 3.87, "accent", mullions=0)  # diamond
    west = ([-9.4, 2.6], [-9.4, -3.0])
    B.rect(west[0], west[1], 0.5, 0.95, 1.25, 2.75, "accent", mullions=0)
    B.rect([-5.0, 5.0], [-5.0, 2.6], 0.5, 0.9, 4.3, 5.9, "accent", mullions=0)
    B.chimney(-2.8, 0.6, 7.5, 10.15, w=0.7, mat="trim")
    return B

def main():
    result = write_model(REF, "Hough, Raymond, House", GERS, build(),
                         [0.84, 0.82, 0.76, 1], [0.13, 0.13, 0.14, 1],
                         [0.15, 0.17, 0.20, 1], EAVE, 10.15, NOTE,
                         texture="clapboard")
    out = {"ref": REF, "name": "Hough, Raymond, House", "manual": True,
           "method": "manual-bespoke", "script": f"models/montana/carbon/87001242/sculpt.py",
           "model": f"public/models/montana/{REF}.gltf",
           "bytes": result["bytes"], "triangles": result["triangles"],
           "eaveHeightM": EAVE, "totalHeightM": 10.15, "heightNote": NOTE,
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
               "script": f"models/montana/carbon/87001242/sculpt.py"},
           "provenanceNote": "Manual bespoke model from NRHP nomination Section 7 + Photos PDF viewed, render-vs-photo review loop; Overture footprint/GERS roots it. No generic generator, no photo textures. Coordinator merges manifest/by-GERS; GitHub later model+metadata/text only, no images."}
    p = ROOT / f"public/data/nrhp-enrich/manual-review/{REF}-result.json"
    p.write_text(json.dumps(out, indent=1))
    print(REF, result["bytes"], result["triangles"])

if __name__ == "__main__":
    main()
