#!/usr/bin/env python3
"""MANUAL bespoke model: First Baptist Church (91000369), Hardin.
Hand-built from nomination Section 7 + Photos PDF pp.1,3,5 (captions
pp.2,4,6), NOT the generic generator. Text: 1-story cruciform log
Craftsman/Rustic, cross-gabled wood-shingle roof, saddle-notched logs
with battered pier-like corner log-ends, vertical log-slab gable ends,
concrete foundation, central east entry (paired flush doors, 8-light
transom, handicap ramp), simple vertical-log steeple with flared
shingle roof on ridge near east end, 9-over-1 double-hung windows
simple wood trim, large river-cobble fireplace/chimney-mast centred on
south transept end, brick chimney at apse (west) end, low-pitched
broad gables, overhanging eaves exposed rafter ends.
Photos: p.1 north side (east gable+steeple left, 3 north nave windows,
door in re-entrant east of north transept, 3 windows north transept
gable end, light log-end corner stacks); p.3 east front (central
paired doors+transom, window each side, steeple+cross behind ridge,
transept roofs flanking); p.5 NW side view facing SE (north nave 3
windows, exposed rafter ends, horizontal log courses, east gable).
FOOTPRINT MISMATCH (flagged): OSM footprint 22.1x19.0m; north
transept step matches text/photo, but south wall runs flush at
y=-8.9 from west end to south transept (SW quadrant filled), whereas
cruciform text/photo imply nave south wall stepped in west of the
south transept. Sculpted cruciform per NRHP evidence within footprint
bbox; SW excess not modeled as church volume. ML height 5.31m and
generic total 16.1m rejected; eave 3.7/ridge 6.9/steeple cross 10.6m
inferred from photo proportions (door/window scale).
Plan: x=east, y=north. Nave x-10.4..11.35 y-5.7..6.5; transepts
x-3.95..3.9 y-8.9..10.0 (footprint edges).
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

REF, GERS = "91000369", "f5cabf53-a82d-4372-a2a8-9d1ebbdc057e"
EAVE, RIDGE, TOTAL = 3.7, 6.9, 10.6
NOTE = ("Manual model from nomination Section 7 + photos pp.1,3,5; "
        "cruciform log church sculpted within OSM footprint bbox, SW "
        "footprint excess flagged as mismatch (south wall flush in "
        "footprint vs stepped cruciform in text/photo); ML height "
        "5.31m/generic 16.1m rejected, eave 3.7m/ridge 6.9m/steeple "
        "cross 10.6m inferred from photo proportions.")
REVIEW = {
 "iterations": 2, "photoPagesViewed": [1, 2, 3, 4, 5, 6],
 "photoPagesZoomed": [1, 3, 5],
 "renders": [f"public/data/nrhp-enrich/manual-review/{REF}-render1.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2-east.png"],
 "evidenceQuotes": [
  "one-story, cruciform-shaped, log building built in the Craftsman style",
  "cross-gabled roof covered with wood shingles",
  "Logs have saddle notches and the sawn butt ends grow shorter to the tops of the walls lending a battered effect to each corner",
  "Gable ends are sheathed with vertical log slabs",
  "concrete handicap access ramp to its main entry, which is centrally-located at the east end",
  "entry consists of a pair of simple, flush wooden doors with an eight-light transom",
  "simple vertical log steeple with a flared wood shingle roof sets on the ridge of the roof near the east end",
  "Windows throughout have simple wood trim and 9-over-l double-hung wood sash units",
  "large river-cobble fireplace and chimney-mast centrally located on the end of the south transept and a brick chimney at the apse end",
  "low-pitched roof and broad gables, overhanging eaves with exposed rafter ends, and the battered, pier-like arrangement of log ends at the corners"],
 "gaps": [
  "FOOTPRINT MISMATCH: OSM footprint south wall flush y=-8.9 west of south transept (SW quadrant filled); text/photo cruciform implies stepped nave south wall. Sculpted cruciform within footprint bbox, SW excess omitted, flagged for coordinator/OSM review.",
  "South and west elevations not photographed; fenestration mirrored from north/east photos and text (south transept windows flank cobble chimney-mast), labeled inference.",
  "ML height 5.31 m rejected as ridge measure; heights inferred from photo proportions. Log color dark brown from B/W photos (stained logs), exact stain unknown.",
  "Battered corner log-ends simplified to light corner stacks; saddle notches and 9-over-1 muntin pattern simplified."]}

def vol(B, x0, x1, y0, y1, h0, h1, mat="wall", top=False):
    c = [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]
    ref = [(x0 + x1) / 2, (y0 + y1) / 2]
    for i in range(4):
        B.wall(c[i], c[(i + 1) % 4], h1, mat, h0, 0.0, ref)
    if top:
        B.g.quad(mat, P(c[0], h1), P(c[3], h1), P(c[2], h1), P(c[1], h1))

def gable(B, x0, x1, y0, y1, eave, ridge, axis, over=0.55):
    """axis x: ridge E-W, gables E/W. axis y: ridge N-S, gables N/S."""
    if axis == "x":
        yc = (y0 + y1) / 2
        for yy in (y0 - over, y1 + over):
            B.g.quad("roof", P([x0 - over, yy], eave), P([x1 + over, yy], eave),
                     P([x1 + over, yc], ridge), P([x0 - over, yc], ridge), u=5, v=2)
        for xx in (x0, x1):
            B.g.triangle("wall", P([xx, y0], eave), P([xx, y1], eave), P([xx, yc], ridge))
    else:
        xc = (x0 + x1) / 2
        for xx in (x0 - over, x1 + over):
            B.g.quad("roof", P([xx, y0 - over], eave), P([xx, y1 + over], eave),
                     P([xc, y1 + over], ridge), P([xc, y0 - over], ridge), u=5, v=2)
        for yy in (y0, y1):
            B.g.triangle("wall", P([x0, yy], eave), P([x1, yy], eave), P([xc, yy], ridge))

def win(B, a, b, ref, t, w=1.05, h0=1.15, h1=2.95):
    B.window(a, b, t, w, h0, h1, "accent", trim=True, mullions=2, transom=True, ref=ref)

def corner_stack(B, x, y):
    # battered pier-like log ends: light stacked blocks, narrowing upward
    for i in range(7):
        h = 0.35 + i * 0.48; s = 0.42 - i * 0.035
        vol(B, x - s / 2, x + s / 2, y - s / 2, y + s / 2, h - 0.2, h + 0.2, "trim", top=True)

def rafters(B, a, b, ref, eave=EAVE):
    n, L = B.outward(a, b, ref)
    count = max(3, int(L / 0.85))
    for i in range(count):
        B.rect(a, b, (i + 0.5) / count, 0.11, eave - 0.28, eave - 0.02, "trim", 0.34, ref)

def build():
    pts, _ = footprint(GERS)
    print(REF, "footprint pts", [[round(v, 2) for v in p] for p in pts])
    B = Builder(pts)
    # cruciform volumes: nave E-W + transept N-S (overlap at crossing)
    vol(B, -10.4, 11.35, -5.7, 6.5, 0, EAVE)
    vol(B, -3.95, 3.9, -8.9, 10.0, 0, EAVE)
    # concrete foundation bands
    vol(B, -10.52, 11.47, -5.82, 6.62, 0, 0.42, "trim")
    vol(B, -4.07, 4.02, -9.02, 10.12, 0, 0.42, "trim")
    # cross-gabled roofs (transept ridge slightly below nave ridge)
    gable(B, -10.4, 11.35, -5.7, 6.5, EAVE, RIDGE, "x")
    gable(B, -3.95, 3.9, -8.9, 10.0, EAVE, RIDGE - 0.25, "y")
    # exposed rafter ends under nave/transept eaves (photo p.5)
    rafters(B, [-10.4, 6.5], [11.35, 6.5], [0, 0])
    rafters(B, [11.35, -5.7], [-10.4, -5.7], [0, 0])
    rafters(B, [3.9, -8.9], [3.9, 10.0], [0, 0])
    rafters(B, [-3.95, 10.0], [-3.95, -8.9], [0, 0])
    # battered corner log-end stacks at all cruciform corners
    for (x, y) in [(11.35, 6.5), (11.35, -5.7), (-10.4, 6.5), (-10.4, -5.7),
                   (3.9, 10.0), (-3.95, 10.0), (3.9, -8.9), (-3.95, -8.9),
                   (3.9, 6.5), (-3.95, 6.5), (3.9, -5.7), (-3.95, -5.7)]:
        corner_stack(B, x, y)
    # --- steeple on ridge near east end: vertical log tower, flared
    # pyramid shingle roof, cross (photos pp.1,3)
    sx, sy = 8.6, 0.4
    vol(B, sx - 0.72, sx + 0.72, sy - 0.72, sy + 0.72, RIDGE - 1.1, 8.6, "wall", top=True)
    vol(B, sx - 0.84, sx + 0.84, sy - 0.84, sy + 0.84, 8.45, 8.66, "trim", top=True)
    # flared roof: two-stage pyramid
    for (h0, s0, h1, s1) in [(8.6, 1.18, 9.3, 0.68), (9.3, 0.68, 10.05, 0.06)]:
        c0 = [[sx - s0, sy - s0], [sx + s0, sy - s0], [sx + s0, sy + s0], [sx - s0, sy + s0]]
        c1 = [[sx - s1, sy - s1], [sx + s1, sy - s1], [sx + s1, sy + s1], [sx - s1, sy + s1]]
        for i in range(4):
            B.g.quad("roof", P(c0[i], h0), P(c0[(i + 1) % 4], h0),
                     P(c1[(i + 1) % 4], h1), P(c1[i], h1), u=2, v=1)
    vol(B, sx - 0.05, sx + 0.05, sy - 0.05, sy + 0.05, 10.0, TOTAL, "trim", top=True)
    vol(B, sx - 0.34, sx + 0.34, sy - 0.05, sy + 0.05, TOTAL - 0.42, TOTAL - 0.3, "trim", top=True)
    # small louver openings on steeple faces
    for (a, b) in [([sx - 0.72, sy + 0.72], [sx + 0.72, sy + 0.72]),
                   ([sx + 0.72, sy - 0.72], [sx + 0.72, sy + 0.72])]:
        B.rect(a, b, 0.5, 0.5, 7.6, 8.35, "accent", 0.06, [sx, sy])
    # --- river-cobble chimney-mast, centre of south transept end
    vol(B, -0.75, 0.75, -9.75, -8.85, 0, 6.15, "roof", top=True)
    vol(B, -0.88, 0.88, -9.88, -8.85, 5.95, 6.18, "trim", top=True)
    vol(B, -0.45, 0.45, -9.55, -8.95, 6.15, 6.85, "roof", top=True)
    # brick chimney at apse (west) end
    vol(B, -10.15, -9.35, 0.0, 0.8, RIDGE - 0.7, RIDGE + 0.75, "accent", top=True)
    # --- east front (photo p.3): paired doors + 8-light transom, win/side
    a, b, ref = [11.35, -5.7], [11.35, 6.5], [0, 0]
    B.door(a, b, 0.5, w=1.85, h0=0.42, h1=2.62, mat="accent", ref=ref, transom_h=0.5)
    for t in (0.22, 0.78):
        win(B, a, b, ref, t)
    # concrete ramp + steps to east entry
    B.steps(a, b, 0.5, w=2.6, top=0.42, nsteps=3, ref=ref)
    vol(B, 11.35, 14.6, -2.35, -1.25, 0, 0.22, "trim", top=True)  # ramp slab (approx)
    # --- north side (photos pp.1,5): 3 nave windows east of transept,
    # 2 west (apse, inferred), 3 on north transept gable end
    a, b, ref = [3.9, 6.5], [11.35, 6.5], [0, 0]
    for t in (0.22, 0.5, 0.78):
        win(B, a, b, ref, t)
    a, b = [-10.4, 6.5], [-3.95, 6.5]
    for t in (0.3, 0.7):
        win(B, a, b, ref, t)
    a, b = [-3.95, 10.0], [3.9, 10.0]
    for t in (0.22, 0.5, 0.78):
        win(B, a, b, ref, t)
    # door in re-entrant east side of north transept (photo p.1)
    a, b = [3.9, 6.5], [3.9, 10.0]
    B.door(a, b, 0.32, w=0.95, h0=0.3, h1=2.45, mat="accent", ref=ref)
    B.steps(a, b, 0.32, w=1.5, top=0.3, nsteps=2, ref=ref)
    a, b = [-3.95, 10.0], [-3.95, 6.5]
    win(B, a, b, ref, 0.5, w=0.9)
    # --- south side (inferred mirror; chimney-mast centre of end)
    a, b, ref = [11.35, -5.7], [3.9, -5.7], [0, 0]
    for t in (0.22, 0.5, 0.78):
        win(B, a, b, ref, t)
    a, b = [-3.95, -5.7], [-10.4, -5.7]
    for t in (0.3, 0.7):
        win(B, a, b, ref, t)
    a, b = [3.9, -8.9], [-3.95, -8.9]
    for t in (0.18, 0.82):  # flanking cobble chimney-mast
        win(B, a, b, ref, t)
    a, b = [3.9, -8.9], [3.9, -5.7]
    B.door(a, b, 0.68, w=0.95, h0=0.3, h1=2.45, mat="accent", ref=ref)
    # --- west apse gable end (inferred)
    a, b, ref = [-10.4, 6.5], [-10.4, -5.7], [0, 0]
    for t in (0.3, 0.7):
        win(B, a, b, ref, t)
    return B

def main():
    result = write_model(REF, "First Baptist Church", GERS, build(),
                         [0.36, 0.25, 0.17, 1], [0.30, 0.27, 0.24, 1],
                         [0.14, 0.17, 0.20, 1], EAVE, TOTAL, NOTE, texture="clapboard")
    out = {"ref": REF, "name": "First Baptist Church", "manual": True,
           "method": "manual-bespoke", "script": f"models/montana/big_horn/91000369/sculpt.py",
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
               "script": f"models/montana/big_horn/91000369/sculpt.py"},
           "provenanceNote": "Manual bespoke model from NRHP Section 7 + Photos PDF viewed, render-vs-photo loop; Overture footprint/GERS roots it. No generic generator, no photo textures. Coordinator merges manifest/by-GERS; no push."}
    (ROOT / f"public/data/nrhp-enrich/manual-review/{REF}-result.json").write_text(json.dumps(out, indent=1))
    print(REF, result["bytes"], result["triangles"])

if __name__ == "__main__":
    main()
