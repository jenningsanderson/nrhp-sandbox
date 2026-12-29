#!/usr/bin/env python3
"""MANUAL bespoke model: First United Methodist Church Parsonage
(03001329), Great Falls. Hand-built from nomination Section 7 +
Photos PDF exterior pp.1,3,5,7,13 (all 14 pp. viewed), NOT the
generic generator. Text: classic American Four-square, 2.5-story
frame, asphalt-shingle pyramidal roof, large gabled dormers on
west/north/south slopes (pair of 1-over-1 in each, gable returns),
corbelled boxed eave, slightly flared eaves, brick chimney south
slope, common-bond brick veneer 1st story / wood shingle 2nd story
+ dormers, cut stone water table, quoins + cut stone sills/lintels
1st story. West front: centred entrance, small gabled portico on
four squared slightly flared columns, 5 concrete steps, large
1-over-1 each side, awning window centred above door 2nd story,
1-over-1 at north/south sides. North: pair 1-over-1 east + 2
awnings west (1st), 2 centred awnings + large 1-over-1 east/west
(2nd). South: 2 awnings west + shortened kitchen window east w/
brick infill + retained stone lintel/sill, door off-centre east;
2nd: 1-over-1 west/east + lower offset window above door. East
rear: 1-story enclosed entry south side, narrow clapboard,
balustraded flat roof boxed eaves, centred door + awning east;
2 double-hung northern 2/3 (1st), single each side + 2 awnings
below dormer (2nd) [no east dormer in photos].
Photos: p.1 front view NE (west portico front, south side, dark
brick 1st/light shingle 2nd, dormers, church roof left background);
p.3 south view; p.5 back SE (south+east, enclosed entry w/ balcony
rail above, chimney); p.7 north view; p.13 1909 historic (original
full porch, since removed; church tower left).
FOOTPRINT MISMATCH (flagged, major): OSM footprint 46.3x35.9m is
the merged church complex, not the parsonage. Subject sculpted on
its SW sub-block x-7..1.5 y-11.15..-3.7 (8.5x7.5m) + rear entry
x1.5..4.8 at SE, matching text/photo proportions; north/east mass
is adjacent church/wing, not modeled. ML height 8.95m approx
pyramid mid-height; eave 6.5/apex 10.0/chimney 10.7m inferred.
Plan x=east y=north; west front x=-7.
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
from manual_common import Builder, footprint, P
from manual_lib import write_model, ROOT

REF, GERS = "03001329", "f3b1ecb1-4997-484c-baec-d8a6fc87ba61"
EAVE, TOTAL = 6.5, 10.7
NOTE = ("Manual model from nomination Section 7 + photos pp.1,3,5,7,13; "
        "OSM footprint is merged church complex 46x36m (flagged), "
        "parsonage sculpted on SW sub-block 8.5x7.5m + rear entry; "
        "eave 6.5m/pyramid apex 10.0m/chimney 10.7m inferred, ML "
        "8.95m approx mid-roof.")
REVIEW = {
 "iterations": 3, "photoPagesViewed": list(range(1, 15)),
 "photoPagesZoomed": [1, 3, 5, 7],
 "renders": [f"public/data/nrhp-enrich/manual-review/{REF}-render1.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2-north.png"],
 "evidenceQuotes": [
  "classic American Four-square design, featuring an asphalt-shingle, pyramidal roof with large gabled dormers protruding from each slope",
  "frame, two and a half story building rests on a cut stone and cinderblock foundation, with a cut stone water table",
  "roof features a corbelled, boxed eave",
  "Large gabled dormers appear on the west, north and south slopes. Within each dormer is a pair of wood-frame, one-over-one light double-hung windows",
  "original brick chimney protrudes from the south slope of the roof",
  "exterior walls of the residence are veneered with common-bond brick at the first story level, and wood shingle at the second story and on the dormers",
  "gable returns on the dormers, quions and cut stone sills and lintels at the first story level, and slightly flared eaves",
  "west (front) elevation features a centered entrance with a small, gabled portico supported by four, squared, slightly flared columns. Five concrete steps lead to the entrance",
  "north elevation features a pair of one-over-one light double hung windows on the east end and two one-light awnings to the west",
  "south elevation features two original awning windows to the west and a single, one-over-one light wood frame double-hung to the east",
  "original, wood-frame enclosed entry dominates the south side of the east (rear) elevation. The one-story entry is clad with narrow, horizontal clapboard. Its balustraded flat roof has boxed eaves",
  "Before 1950, the expansive front porch was removed, and a stoop with cement steps replaced the porch"],
 "gaps": [
  "FOOTPRINT MISMATCH (major): OSM footprint 46.3x35.9 m merges church complex; parsonage sculpted only on SW sub-block (x-7..1.5, y-11.15..-3.7) + SE rear entry. Adjacent church/wing mass omitted; coordinator should re-match/split footprint.",
  "East slope dormer: text says dormers each slope then lists west/north/south; photos p.5 show no east dormer (balcony over rear entry instead) — modeled without, flagged.",
  "Heights inferred from photo proportions; ML 8.95 m treated as mid-roof. Light-painted shingle 2nd story from B/W photos; original shingle color unknown.",
  "Quoins, corbelled eave, gable returns simplified; awning windows shown as small square lights per text/photos."]}

X0, X1, Y0, Y1 = -7.0, 1.5, -11.15, -3.7   # main block (S..N = Y0..Y1)
CX, CY = (X0 + X1) / 2, (Y0 + Y1) / 2
SPLIT, APEX = 3.15, 10.0

def vol(B, x0, x1, y0, y1, h0, h1, mat="wall", top=False):
    c = [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]
    ref = [(x0 + x1) / 2, (y0 + y1) / 2]
    for i in range(4):
        B.wall(c[i], c[(i + 1) % 4], h1, mat, h0, 0.0, ref)
    if top:
        B.g.quad(mat, P(c[0], h1), P(c[3], h1), P(c[2], h1), P(c[1], h1))

def win(B, a, b, t, w=1.0, h0=1.25, h1=2.75, ref=None):
    B.window(a, b, t, w, h0, h1, "accent", trim=True, mullions=0, ref=ref or [CX, CY])

def awning(B, a, b, t, h0=1.9, h1=2.65):
    B.window(a, b, t, 0.78, h0, h1, "accent", trim=True, mullions=0, ref=[CX, CY])

def dormer(B, side):
    """Large gabled dormer centred on W/N/S slope, pair of windows."""
    if side == "W":
        vol(B, X0 - 0.45, X0 + 2.1, CY - 1.35, CY + 1.35, 7.0, 8.15, "trim")
        # gable roof ridge E-W
        for yy in (CY - 1.6, CY + 1.6):
            B.g.quad("roof", P([X0 - 0.65, yy], 8.15), P([X0 + 2.2, yy], 8.15),
                     P([X0 + 2.2, CY], 9.15), P([X0 - 0.65, CY], 9.15), u=2, v=1)
        B.g.triangle("trim", P([X0 - 0.45, CY - 1.35], 8.15),
                     P([X0 - 0.45, CY + 1.35], 8.15), P([X0 - 0.45, CY], 9.15))
        a, b = [X0 - 0.45, CY - 1.35], [X0 - 0.45, CY + 1.35]
        for t in (0.32, 0.68):
            win(B, a, b, t, w=0.72, h0=7.05, h1=8.05)
    elif side in ("N", "S"):
        yy = Y1 if side == "N" else Y0
        sgn = 1 if side == "N" else -1
        vol(B, CX - 1.35, CX + 1.35, min(yy + sgn * 0.45, yy - sgn * 2.25), max(yy + sgn * 0.45, yy - sgn * 2.25),
            7.0, 8.15, "trim")
        for xx in (CX - 1.6, CX + 1.6):
            B.g.quad("roof", P([xx, yy + sgn * 0.65], 8.15), P([xx, yy - sgn * 2.3], 8.15),
                     P([CX, yy - sgn * 2.3], 9.15), P([CX, yy + sgn * 0.65], 9.15), u=2, v=1)
        B.g.triangle("trim", P([CX - 1.35, yy + sgn * 0.45], 8.15), P([CX + 1.35, yy + sgn * 0.45], 8.15),
                     P([CX, yy + sgn * 0.45], 9.15))
        a, b = [CX - 1.35, yy + sgn * 0.45], [CX + 1.35, yy + sgn * 0.45]
        if side == "S":
            a, b = b, a
        for t in (0.32, 0.68):
            win(B, a, b, t, w=0.72, h0=7.05, h1=8.05)

def build():
    pts, _ = footprint(GERS)
    print(REF, "footprint pts", [[round(v, 2) for v in p] for p in pts])
    B = Builder(pts)
    # main block: brick 1st story (wall), shingle 2nd (trim/light)
    vol(B, X0, X1, Y0, Y1, 0, SPLIT, "wall")
    vol(B, X0, X1, Y0, Y1, SPLIT, EAVE, "trim")
    # cut stone water table + foundation, belt course at split
    vol(B, X0 - 0.14, X1 + 0.14, Y0 - 0.14, Y1 + 0.14, 0, 0.55, "trim")
    vol(B, X0 - 0.1, X1 + 0.1, Y0 - 0.1, Y1 + 0.1, SPLIT - 0.12, SPLIT + 0.08, "trim")
    # quoins at 1st-story corners (alternating stone blocks)
    for (x, y) in [(X0, Y0), (X0, Y1), (X1, Y0), (X1, Y1)]:
        for i in range(5):
            s = 0.34 if i % 2 == 0 else 0.26
            vol(B, x - s / 2, x + s / 2, y - s / 2, y + s / 2,
                0.55 + i * 0.52, 1.02 + i * 0.52, "trim", top=True)
    # corbelled boxed eave + flared eave band
    vol(B, X0 - 0.42, X1 + 0.42, Y0 - 0.42, Y1 + 0.42, EAVE - 0.32, EAVE - 0.05, "trim")
    vol(B, X0 - 0.55, X1 + 0.55, Y0 - 0.55, Y1 + 0.55, EAVE - 0.08, EAVE + 0.08, "roof")
    # pyramidal roof (flared: two-stage)
    for (h0, ix0, iy0, h1, ix1, iy1) in [
            (EAVE, 0.42, 0.42, EAVE + 0.85, 0.85, 0.8),
            (EAVE + 0.85, 0.85, 0.8, APEX, 4.18, 3.68)]:
        c0 = [[X0 - ix0, Y0 - iy0], [X1 + ix0, Y0 - iy0], [X1 + ix0, Y1 + iy0], [X0 - ix0, Y1 + iy0]]
        c1 = [[X0 + ix1, Y0 + iy1], [X1 - ix1, Y0 + iy1], [X1 - ix1, Y1 - iy1], [X0 + ix1, Y1 - iy1]]
        # c1 for apex stage collapses near centre point
        for i in range(4):
            B.g.quad("roof", P(c0[i], h0), P(c0[(i + 1) % 4], h0),
                     P(c1[(i + 1) % 4], h1), P(c1[i], h1), u=4, v=2)
    for side in ("W", "N", "S"):
        dormer(B, side)
    # brick chimney, south slope
    vol(B, CX + 0.95, CX + 1.55, Y0 + 1.75, Y0 + 2.35, 8.3, TOTAL, "wall", top=True)
    vol(B, CX + 0.8, CX + 1.75, Y0 + 1.6, Y0 + 2.55, TOTAL - 0.2, TOTAL, "trim", top=True)

    # ---- west front (photo p.1): portico, door, windows
    a, b = [X0, Y0], [X0, Y1]
    B.door(a, b, 0.5, w=1.05, h0=0.85, h1=2.95, mat="accent", ref=[CX, CY])
    for t in (0.18, 0.82):
        win(B, a, b, t, w=1.15)
    awning(B, a, b, 0.5, h0=4.35, h1=5.1)          # centred above door, 2nd
    for t in (0.18, 0.82):
        win(B, a, b, t, w=1.0, h0=3.95, h1=5.65)
    # gabled portico: 4 squared flared columns, pediment, 5 steps
    for (px, py) in [(X0 - 1.55, CY - 1.15), (X0 - 1.55, CY + 1.15),
                     (X0 - 0.35, CY - 1.15), (X0 - 0.35, CY + 1.15)]:
        vol(B, px - 0.17, px + 0.17, py - 0.17, py + 0.17, 0.85, 3.35, "trim", top=True)
        vol(B, px - 0.24, px + 0.24, py - 0.24, py + 0.24, 0.85, 1.25, "trim", top=True)
    vol(B, X0 - 1.85, X0 + 0.05, CY - 1.5, CY + 1.5, 3.3, 3.52, "trim", top=True)
    for yy in (CY - 1.62, CY + 1.62):
        B.g.quad("roof", P([X0 - 1.95, yy], 3.52), P([X0 + 0.1, yy], 3.52),
                 P([X0 + 0.1, CY], 4.35), P([X0 - 1.95, CY], 4.35), u=2, v=1)
    B.g.triangle("trim", P([X0 - 1.85, CY - 1.5], 3.52),
                 P([X0 - 1.85, CY + 1.5], 3.52), P([X0 - 1.85, CY], 4.35))
    B.steps(a, b, 0.5, w=2.3, top=0.85, nsteps=5, ref=[CX, CY])
    vol(B, X0 - 1.85, X0, CY - 1.5, CY + 1.5, 0, 0.85, "trim")  # stoop base

    # ---- north elevation (photo p.7, text)
    a, b = [X0, Y1], [X1, Y1]
    for t in (0.68, 0.84):                          # pair east, 1st
        win(B, a, b, t, w=0.92)
    for t in (0.18, 0.36):                          # awnings west, 1st
        awning(B, a, b, t)
    for t in (0.16, 0.86):                          # large 1-over-1, 2nd
        win(B, a, b, t, w=1.0, h0=3.95, h1=5.65)
    for t in (0.44, 0.58):                          # centred awnings, 2nd
        awning(B, a, b, t, h0=4.5, h1=5.25)
    # ---- south elevation (photos pp.3,5, text)
    a, b = [X1, Y0], [X0, Y0]
    for t in (0.62, 0.82):                          # awnings west, 1st
        awning(B, a, b, t)
    win(B, a, b, 0.16, w=0.92, h0=1.85, h1=2.75)    # shortened kitchen win
    B.rect(a, b, 0.16, 1.3, 0.95, 1.8, "wall", 0.09, [CX, CY])  # brick infill
    B.door(a, b, 0.36, w=0.95, h0=0.55, h1=2.7, mat="accent", ref=[CX, CY])
    B.steps(a, b, 0.36, w=1.6, top=0.55, nsteps=3, ref=[CX, CY])
    for t in (0.14, 0.86):                          # 1-over-1 2nd
        win(B, a, b, t, w=1.0, h0=3.95, h1=5.65)
    win(B, a, b, 0.36, w=0.9, h0=3.65, h1=5.2)      # lower offset above door
    # ---- east rear + enclosed entry (photo p.5, text)
    a, b = [X1, Y1], [X1, Y0]
    for t in (0.18, 0.42):                          # 1st northern 2/3
        win(B, a, b, t, w=0.95)
    for t in (0.16, 0.84):
        win(B, a, b, t, w=0.95, h0=3.95, h1=5.65)
    for t in (0.44, 0.58):
        awning(B, a, b, t, h0=4.5, h1=5.25)
    # enclosed entry SE: clapboard, flat balustraded roof
    vol(B, X1, 4.8, Y0, -7.34, 0, 3.05, "trim")
    vol(B, X1 - 0.12, 4.92, Y0 - 0.12, -7.22, 3.05, 3.28, "roof", top=True)
    # balustrade around entry roof
    for (x0, x1, y0, y1) in [(4.68, 4.8, Y0, -7.34), (X1, 4.8, -7.46, -7.34),
                             (X1, 4.8, Y0, Y0 + 0.12)]:
        vol(B, x0, x1, y0, y1, 3.28, 3.95, "trim")
    a, b = [4.8, Y0], [4.8, -7.34]
    B.door(a, b, 0.5, w=0.95, h0=0.55, h1=2.65, mat="accent", ref=[CX, CY])
    B.steps(a, b, 0.5, w=1.6, top=0.55, nsteps=3, ref=[CX, CY])
    a, b = [4.8, -7.34], [X1, -7.34]
    awning(B, a, b, 0.5)
    return B

def main():
    result = write_model(REF, "First United Methodist Church Parsonage", GERS,
                         build(), [0.45, 0.28, 0.22, 1], [0.25, 0.23, 0.21, 1],
                         [0.15, 0.19, 0.23, 1], EAVE, TOTAL, NOTE, texture="brick")
    out = {"ref": REF, "name": "First United Methodist Church Parsonage",
           "manual": True, "method": "manual-bespoke",
           "script": f"models/montana/cascade/03001329/sculpt.py",
           "model": f"public/models/montana/{REF}.gltf",
           "bytes": result["bytes"], "triangles": result["triangles"],
           "eaveHeightM": EAVE, "totalHeightM": TOTAL, "heightNote": NOTE,
           "iterations": REVIEW["iterations"], "gaps": REVIEW["gaps"],
           "materials": {
               "nrhpAssetUrl": f"https://npgallery.nps.gov/AssetDetail/NRIS/{REF}",
               "textPdfUrl": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/{REF}.pdf",
               "photosPdfUrl": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/{REF}.pdf",
               "textCache": f".cache-nrhp-text/{REF}.txt (Section 7 read; cache-first, no NPS fetch)",
               "photosCache": f".cache-nrhp-photos/{REF}.pdf",
               "photoPagesViewed": REVIEW["photoPagesViewed"],
               "photoPagesZoomed": REVIEW["photoPagesZoomed"],
               "evidenceQuotes": REVIEW["evidenceQuotes"],
               "gersId": GERS,
               "review": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
               "reviewRenders": REVIEW["renders"],
               "script": f"models/montana/cascade/03001329/sculpt.py"},
           "provenanceNote": "Manual bespoke model from NRHP Section 7 + Photos PDF viewed, render-vs-photo loop; Overture footprint/GERS roots it. No generic generator, no photo textures. Coordinator merges manifest/by-GERS; no push."}
    (ROOT / f"public/data/nrhp-enrich/manual-review/{REF}-result.json").write_text(json.dumps(out, indent=1))
    print(REF, result["bytes"], result["triangles"])

if __name__ == "__main__":
    main()
