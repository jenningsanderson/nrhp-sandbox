#!/usr/bin/env python3
"""MANUAL bespoke model: St. Joseph's Catholic Church (99000345),
D'Aste townsite, Moiese. Built by hand from nomination Section 7 +
Photos PDF pp.1,3,5,7,9 viewed, NOT the generic generator.
Cache-first; no NPS fetch.

Footprint (ML, provisional match, low confidence) matches the text
plan remarkably: nave x -4.52..4.71, y -8.34..3.08; wider sacristy
across north end x -6.51..6.17, y 3.08..8.24; vestibule south
x -1.35..2.16, y -10.95..-8.34. Model rooted in those bounds
(vestibule recentered on nave axis). No Overture height; heights from
photo proportions. Flag: match is provisional/low-confidence in
manifest -- coordinator to confirm this polygon is the church (plan
agreement nave+sacristy+vestibule is strong evidence it is).

Evidence: 1916 wood-frame Craftsman church, clapboard alternating
narrow/wide exposure, exposed rafter tails, massive decorative braces
front gable end, front gable stucco relieved by stickwork, rectangular
plan north-south, front-facing (south) gable roof, sacristy across
north/rear end with low hipped roof attaching below gable peak, steep
three-sided hip (interior apse) interrupting sacristy roof center
against gable end, 1942 gable-front vestibule clapboard with matching
braces, stone-veneered concrete steps, brick chimney at northwest
intersection of gable/hip roofs, wooden cross on ridge near front
gable. Nave windows 1/1 double-hung (upper sash taller), three each
side, single windows flank entry. Sacristy small rectangular grouped
casements, battered jamb trim with wide head/sill boards (Egyptian).
Doors north and south sides; original front door pair gone (photo
shows double door in vestibule). Outhouse non-contributing, not modeled.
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
from manual_lib import Builder, write_model, ROOT, P

REF, GERS = "99000345", "68b4f542-be35-4651-bea3-11043b1cb300"
NX0, NX1, NY0, NY1 = -4.52, 4.71, -8.34, 3.08      # nave
SX0, SX1, SY0, SY1 = -6.51, 6.17, 3.08, 8.24       # sacristy
EAVE, RIDGE, FOUND = 4.15, 7.45, 0.55
SEAVE, SHIP = 3.05, 4.55
NOTE = ("Manual model from nomination Section 7 + photos; rooted in "
        "matched footprint bounds (nave/sacristy/vestibule plan "
        "agreement) but match is provisional/low-confidence -- "
        "coordinator confirm; no Overture height, nave eave 4.15m/"
        "ridge 7.45m + cross, sacristy hip 4.55m from photo proportions.")
REVIEW = {
 "iterations": 2,
 "photoPagesViewed": [1, 3, 5, 7, 9],
 "photoPagesZoomed": [1, 3, 5, 9],
 "renders": ["public/data/nrhp-enrich/manual-review/99000345-render1.png",
             "public/data/nrhp-enrich/manual-review/99000345-render2.png",
             "public/data/nrhp-enrich/manual-review/99000345-render2-rear.png"],
 "evidenceQuotes": [
  "wood frame church, built in 1916; decorative exterior elements are in the Craftsman Style",
  "walls are embellished with clapboards of alternating narrow and wide exposure. The rafter tails are exposed and massive, decorative braces appear in the front gable end",
  "front gable is stucco relieved by stickwork",
  "main body is rectangular in plan with a north-south orientation and a front-facing gable roof. A sacristy is located across the north end (rear)",
  "low hipped roof of the sacristy attaches to the main body below the peak of the gable. A steep three-sided hip which creates an interior apse interrupts the roof of the wing in the center against the gable end",
  "In 1942, a simple gable-front vestibule was added to protect the front doors. It is sided with clapboard and has matching braces",
  "Stone-veneered concrete steps lead to the front doors",
  "brick chimney projects at the northwest intersection of the gable and hip roofs. A wooden cross is mounted on the ridge near the front gable",
  "windows in the main body are one-over-one double-hung sash; each side of the church has three windows and single windows flank the entry",
  "sacristy windows are small rectangular casements grouped together; battered jamb trim terminating at wide head and sill boards give them an Egyptian appearance",
  "Doors are located on the north and south sides of the church"],
 "gaps": [
  "Match provisional/low-confidence in manifest; footprint plan (nave + wider north sacristy + south vestibule) agrees strongly with text/photos, so model is rooted in its bounds, but coordinator should confirm polygon identity before map placement.",
  "No Overture height and no dimensions in text; nave eave 4.15 m, ridge 7.45 m, sacristy eave 3.05 m/hip 4.55 m inferred from photo proportions (door/window scale). Vestibule recentered on nave axis (ML polygon offset east).",
  "Wall color light cream/white from B/W photos; roof asphalt gray (snow-covered in photos); stickwork/braces/battered trim simplified as geometry.",
  "Sacristy side grouped-casement counts from photos pp.3/5 (3-light groups); apse three-sided hip simplified; outhouse not modeled."]}

def grouped(B, a, b, t, cy_h0=1.85, cy_h1=2.65):
    """Sacristy 3-light grouped casement with battered/wide trim boards."""
    B.poly(a, b, t, 1.55, [(-.5, cy_h0 - .22), (.5, cy_h0 - .22),
           (.5, cy_h1 + .22), (-.5, cy_h1 + .22)], "trim", 0.055)
    for dt in (-0.48, 0.0, 0.48):
        n, L = B.outward(a, b)
        B.poly(a, b, t + dt / L, 0.40, [(-.5, cy_h0), (.5, cy_h0),
               (.5, cy_h1), (-.5, cy_h1)], "accent", 0.085)

def brace(B, x, y, sgn_x, sgn_y, h_top):
    """Massive diagonal gable brace as a sloped quad pair (simplified)."""
    B.box("trim", x - .09, x + .09, y - .09, y + .09, h_top - 1.05, h_top)
    # diagonal member in the facade plane
    a = [x, y]; b = [x + sgn_x * 0.001, y + sgn_y * 0.001]

def build():
    B = Builder([[SX0, NY0 - 2.6], [SX1, NY0 - 2.6], [SX1, SY1], [SX0, SY1]])
    cx = (NX0 + NX1) / 2
    # nave
    B.box("roof", NX0 - .05, NX1 + .05, NY0 - .05, NY1 + .05, 0, FOUND)
    B.box("wall", NX0, NX1, NY0, NY1, FOUND, EAVE)
    B.gable(NX0, NX1, NY0, NY1, EAVE, RIDGE, axis="y", over=0.42)
    # exposed rafter tails along eaves
    for i in range(11):
        y = NY0 + 0.5 + i * (NY1 - NY0 - 1.0) / 10
        for s in (-1, 1):
            x = cx + s * (NX1 - NX0) / 2
            B.box("trim", x + s * .10 - .30, x + s * .10 + .30, y - .05, y + .05,
                  EAVE - .28, EAVE - .14)
    # front gable stickwork: verticals + horizontal on stucco triangle
    front = ([NX0, NY0], [NX1, NY0])
    B.g.triangle("trim", P([NX0 + .55, NY0 - .03], EAVE + .05),
                 P([NX1 - .55, NY0 - .03], EAVE + .05), P([cx, NY0 - .03], RIDGE - .42))
    for dx in (-2.6, -1.3, 0, 1.3, 2.6):
        hh = RIDGE - .55 - abs(dx) * (RIDGE - EAVE) / ((NX1 - NX0) / 2)
        B.poly(front[0], front[1], (cx + dx - NX0) / (NX1 - NX0), 0.14,
               [(-.5, EAVE + .08), (.5, EAVE + .08), (.5, hh), (-.5, hh)], "wall", 0.09)
    B.poly(front[0], front[1], 0.5, 6.4, [(-.5, EAVE + .95), (.5, EAVE + .95),
           (.5, EAVE + 1.10), (-.5, EAVE + 1.10)], "wall", 0.09)
    # massive braces under front gable eaves + vestibule
    for s in (-1, 1):
        x = cx + s * 3.55
        B.box("trim", x - .10, x + .10, NY0 - .42, NY0 - .20, EAVE - .95, EAVE + .25)
        B.g.quad("trim", P([x, NY0 - .32], EAVE - .95), P([x + s * .85, NY0 - .32], EAVE + .18),
                 P([x + s * .85, NY0 - .14], EAVE + .18), P([x, NY0 - .14], EAVE - .95))
    # cross on ridge near front gable
    B.box("trim", cx - .07, cx + .07, NY0 + .28, NY0 + .42, RIDGE - .15, RIDGE + 1.55)
    B.box("trim", cx - .55, cx + .55, NY0 + .28, NY0 + .42, RIDGE + .95, RIDGE + 1.09)
    # nave side windows: 3 each side + flanking front singles
    east = ([NX1, NY0], [NX1, NY1]); west = ([NX0, NY1], [NX0, NY0])
    for cy in (-5.6, -2.6, 0.4):
        B.rect(east[0], east[1], (cy - NY0) / (NY1 - NY0), 0.92, 1.85, 3.65,
               "accent", mullions=0)
        B.rect(west[0], west[1], (NY1 - cy) / (NY1 - NY0), 0.92, 1.85, 3.65,
               "accent", mullions=0)
    for dx in (-3.05, 3.05):
        B.rect(front[0], front[1], (cx + dx - NX0) / (NX1 - NX0), 0.92, 1.85, 3.65,
               "accent", mullions=0)
    # sacristy across north end
    B.box("roof", SX0 - .05, SX1 + .05, SY0, SY1 + .05, 0, FOUND)
    B.box("wall", SX0, SX1, SY0, SY1, FOUND, SEAVE)
    B.hip(SX0, SX1, SY0 - 0.4, SY1, SEAVE, SHIP, 2.15, over=0.38)
    # steep three-sided apse hip against nave gable center
    for (x0, y0), (x1, y1) in [((cx - 2.1, SY0 + .2), (cx - .7, SY0 + 2.0)),
                               ((cx - .7, SY0 + 2.0), (cx + .7, SY0 + 2.0)),
                               ((cx + .7, SY0 + 2.0), (cx + 2.1, SY0 + .2))]:
        B.roof_quad("roof", ([x0, y0], SEAVE + .55), ([x1, y1], SEAVE + .55),
                    ([cx, NY1 + .15], 6.15), ([cx, NY1 + .15], 6.15))
    # chimney NW intersection
    B.chimney(NX0 + 0.35, NY1 + 0.15, 4.4, 7.60, w=0.68, mat="roof")
    # sacristy fenestration: north grouped either side of door; sides grouped
    north = ([SX1, SY1], [SX0, SY1])
    B.door(north[0], north[1], 0.5, w=1.0, h0=FOUND, h1=2.72, transom=False)
    for dx in (-3.6, 3.6):
        grouped(B, north[0], north[1], (SX1 - (cx + dx)) / (SX1 - SX0))
    grouped(B, [SX1, SY0], [SX1, SY1], 0.55)
    grouped(B, [SX0, SY1], [SX0, SY0], 0.45)
    # side doors (north/south sides of church): sacristy east/west ends
    B.door([SX1, SY0], [SX1, SY1], 0.14, w=0.95, h0=FOUND, h1=2.65, transom=False)
    # vestibule (1942) centered on nave axis
    VX0, VX1, VY0, VY1 = cx - 1.72, cx + 1.72, NY0 - 2.62, NY0
    B.box("roof", VX0 - .04, VX1 + .04, VY0 - .04, VY1, 0, FOUND + .18)
    B.box("wall", VX0, VX1, VY0, VY1, FOUND + .18, 3.02)
    B.gable(VX0, VX1, VY0, VY1, 3.02, 4.28, axis="y", over=0.34)
    vfront = ([VX0, VY0], [VX1, VY0])
    B.g.triangle("trim", P([VX0 + .35, VY0 - .03], 3.08),
                 P([VX1 - .35, VY0 - .03], 3.08), P([cx, VY0 - .03], 4.05))
    for s in (-1, 1):  # matching braces
        x = cx + s * 1.38
        B.box("trim", x - .08, x + .08, VY0 - .34, VY0 - .16, 2.25, 3.12)
        B.g.quad("trim", P([x, VY0 - .26], 2.25), P([x + s * .62, VY0 - .26], 3.08),
                 P([x + s * .62, VY0 - .10], 3.08), P([x, VY0 - .10], 2.25))
    B.rect(vfront[0], vfront[1], 0.5, 1.55, FOUND + .18, 2.82, "accent", mullions=1)
    # stone-veneered steps (dark stone = roof mat)
    for i in range(4):
        hh = (FOUND + .18) * (4 - i) / 4
        B.box("roof", cx - 1.05, cx + 1.05, VY0 - .32 - i * .34, VY0 - i * .34, 0, hh)
    return B

def main():
    result = write_model(REF, "St. Joseph's Catholic Church", GERS, build(),
                         [0.90, 0.87, 0.80, 1], [0.42, 0.42, 0.43, 1],
                         [0.15, 0.18, 0.20, 1], EAVE, RIDGE + 1.55, NOTE,
                         texture="clapboard")
    out = {"ref": REF, "name": "St. Joseph's Catholic Church", "manual": True,
           "method": "manual-bespoke", "script": f"models/montana/lake/99000345/sculpt.py",
           "model": f"public/models/montana/{REF}.gltf",
           "bytes": result["bytes"], "triangles": result["triangles"],
           "eaveHeightM": EAVE, "totalHeightM": RIDGE + 1.55, "heightNote": NOTE,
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
               "footprintMismatch": False,
               "review": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
               "reviewRenders": REVIEW["renders"],
               "script": f"models/montana/lake/99000345/sculpt.py"},
           "provenanceNote": "Manual bespoke model from NRHP nomination Section 7 + Photos PDF viewed, render-vs-photo review loop; rooted in matched footprint bounds, provisional match flagged. No generic generator, no photo textures. Coordinator merges manifest/by-GERS; GitHub later model+metadata/text only, no images."}
    p = ROOT / f"public/data/nrhp-enrich/manual-review/{REF}-result.json"
    p.write_text(json.dumps(out, indent=1))
    print(REF, result["bytes"], result["triangles"])

if __name__ == "__main__":
    main()
