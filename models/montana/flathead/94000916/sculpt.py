#!/usr/bin/env python3
"""MANUAL bespoke model: Snyder House (94000916), 514 8th Ave. W.,
Kalispell. Built by hand from nomination Section 7 + Photos PDF
pp.1,3,5,7 viewed (pp.9,11 are garage/shed), NOT the generic
generator. Cache-first; no NPS fetch.

Footprint: OSM w879050922, approx 12.3x9.2 m rectangle rotated ~15 deg
(long axis ENE-WSW), west notch = enclosed rear porch. Model built in
local frame (x = front/east-ish along long axis, y = north-ish) at
footprint dimensions, then geometry rotated 15 deg to root it in the
footprint orientation. Front gable faces east-ish (+x local); bay
window on south (-y local) per text/photo p.1. ML height 5.06 m is
below the photographed ridge; eave/ridge from photo proportions.

Evidence: ca.1900 transitional Colonial Revival, rectangular plan,
almost-full front and rear porches, cross-gabled metal-covered roof
with returned eaves, wood clapboard, decorative shingles in gable ends
on all four sides and in gabled pediment over porch roof, wood 1/1
double-hung windows, first-floor front windows stained-glass transoms,
bay window on south, porch supports turned/fluted with scrollwork tops,
hipped porch roof with pediment, brick chimney center, original front
door with plaster swags above/below single pane. Rear porch enclosed
(1910-1927, replaced small rear wing), pediment over entrance, shallow
gabled rear wing. Photos: front paired upper gable windows, door
center flanked by large windows, porch columns + center steps; south
cross gable with paired upper windows and bay below near front; north
cross gable, two tall side windows; rear enclosed porch paired windows
flanking door, single upper rear-gable window, shingle triangle at peak.
Garage/shed non-contributing, not modeled.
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

REF, GERS = "94000916", "7a69305e-3db3-46a6-94ad-8c4775a88010"
MX0, MX1, Y = -4.20, 3.80, 4.60       # main block local
EAVE, RIDGE, FOUND = 3.65, 7.55, 0.55
ROT = math.radians(15.0)
NOTE = ("Manual model from nomination Section 7 + photos; built at "
        "footprint dims approx 12.3x9.2m incl. porches and rotated "
        "15deg to footprint orientation (front east-ish, bay south); "
        "ML height 5.06m below photographed ridge, eave 3.65m/ridge "
        "7.55m from photo proportions.")
REVIEW = {
 "iterations": 2,
 "photoPagesViewed": [1, 3, 5, 7, 9, 11],
 "photoPagesZoomed": [1, 3, 5, 7],
 "renders": ["public/data/nrhp-enrich/manual-review/94000916-render1.png",
             "public/data/nrhp-enrich/manual-review/94000916-render2.png",
             "public/data/nrhp-enrich/manual-review/94000916-render2-rear.png"],
 "evidenceQuotes": [
  "transitional Colonial Revival-style Snyder House has a rectangular plan with almost-full front and rear porches",
  "cross-gabled metal-covered roof has returned eaves",
  "siding is wood clapboard with decorative shingles in the gable ends on all four sides and in the gabled pediment over the porch roof",
  "windows are wood double-hung one-over-one-light units. Each of the first-floor front windows has a stained glass transom, and there is a bay window on the south",
  "porch supports are turned and fluted and have scrollwork at the tops, and the hipped porch has a pediment",
  "brick chimney is in the center of the house",
  "front door appears to be original; it has plaster swags above and below the single pane of glass",
  "rear porch between 1910 and 1927 replaced a small rear wing. That porch is now enclosed, but it still has a pediment over the entrance",
  "shallow-gabled rear wing on the house"],
 "gaps": [
  "Footprint is a rotated approx 12.3x9.2 m OSM rectangle with west notch; model built in local frame at those dimensions and rotated 15 degrees to match footprint orientation. Front assumed east-ish (+x local) from address/gable/bay-south evidence; coordinator should verify front direction against parcel/street before map placement.",
  "No dimensions/heights in text; ML height 5.06 m rejected as ridge height (photos show steep cross gables well above eave); eave 3.65 m, ridge 7.55 m inferred from photo proportions and door scale.",
  "Wall/roof colors from B/W photos only: mid warm-gray clapboard, dark metal roof; stained-glass transoms shown as accent band, swags/scrollwork simplified.",
  "North side fenestration partly inferred from photo p.5 + cross-gable symmetry; rear deck, garage and shed not modeled."]}

def shingle_gable(B, a, b, t, w, h0, h1):
    """Decorative-shingle triangle inset in a gable face."""
    B.poly(a, b, t, w, [(-.5, h0), (.5, h0), (0, h1)], "roof", 0.06)

def build():
    B = Builder([[MX0 - 1.9, -Y], [MX1 + 1.9, -Y], [MX1 + 1.9, Y], [MX0 - 1.9, Y]])
    B.box("roof", MX0 - .05, MX1 + .05, -Y - .05, Y + .05, 0, FOUND)  # concrete found.
    B.box("wall", MX0, MX1, -Y, Y, FOUND, EAVE)
    for a, b in [([MX0, -Y], [MX1, -Y]), ([MX1, -Y], [MX1, Y]),
                 ([MX1, Y], [MX0, Y]), ([MX0, Y], [MX0, -Y])]:
        B.strip(a, b, FOUND - .04, FOUND + .16, "accent", 0.08)  # dark water table (photo)
        B.strip(a, b, EAVE - .22, EAVE, "trim", 0.09)
    # main cross-gabled roof: ridge E-W + cross ridge N-S
    B.gable(MX0, MX1, -Y, Y, EAVE, RIDGE, axis="x", over=0.38)
    CX0, CX1 = -0.55, 2.95   # cross-gable volume
    B.gable(CX0, CX1, -Y, Y, EAVE + 0.02, RIDGE - 0.28, axis="y", over=0.34)
    # returned eaves: small horizontal returns at gable corners
    # returned eaves implied by gable overhang trim strips above
    B.chimney(0.55, 0, RIDGE - 0.8, RIDGE + 0.75, w=0.58, mat="roof")
    east = ([MX1, -Y], [MX1, Y]); west = ([MX0, Y], [MX0, -Y])
    south = ([MX0, -Y], [MX1, -Y]); north = ([MX1, Y], [MX0, Y])
    # shingle gable insets all four sides
    shingle_gable(B, east[0], east[1], 0.5, 3.4, 6.25, RIDGE - 0.22)
    shingle_gable(B, west[0], west[1], 0.5, 3.4, 6.25, RIDGE - 0.22)
    shingle_gable(B, south[0], south[1], (1.2 - MX0) / (MX1 - MX0), 2.0,
                  6.30, RIDGE - 0.52)
    shingle_gable(B, north[0], north[1], (MX1 - 1.2) / (MX1 - MX0), 2.0,
                  6.30, RIDGE - 0.52)
    # --- front (east) facade behind porch ---
    B.door(east[0], east[1], 0.5, w=1.02, h0=FOUND + 0.12, h1=2.85, transom=False)
    for cy in (-2.75, 2.75):
        t = (cy + Y) / (2 * Y)
        B.rect(east[0], east[1], t, 1.35, 1.35, 2.95, "accent", mullions=1)
        B.rect(east[0], east[1], t, 1.35, 2.98, 3.28, "accent", mullions=2)  # stained transom
    for cy in (-0.62, 0.62):  # paired upper gable windows
        B.rect(east[0], east[1], (cy + Y) / (2 * Y), 0.92, 4.50, 5.95,
               "accent", mullions=0)
    # --- south: bay near front, tall window west, paired cross-gable upper ---
    B.box("wall", 1.55, 3.35, -Y - 0.62, -Y, FOUND, 3.05)  # bay projection
    B.hip(1.55, 3.35, -Y - 0.62, -Y, 3.05, 3.55, 0.55, over=0.16)
    bayf = ([1.55, -Y - 0.62], [3.35, -Y - 0.62])
    for t in (0.22, 0.5, 0.78):
        B.rect(bayf[0], bayf[1], t, 0.52, 1.30, 2.85, "accent", mullions=0)
    B.rect(south[0], south[1], (-2.55 - MX0) / (MX1 - MX0), 0.95, 1.35, 2.95,
           "accent", mullions=0)
    B.rect(south[0], south[1], (-0.35 - MX0) / (MX1 - MX0), 0.85, 1.45, 2.90,
           "accent", mullions=0)
    for cx in (0.62, 1.78):
        B.rect(south[0], south[1], (cx - MX0) / (MX1 - MX0), 0.95, 4.45, 5.90,
               "accent", mullions=0)
    # --- north: two tall windows + paired cross-gable upper (photo p.5) ---
    for cx in (-2.55, 0.1):
        B.rect(north[0], north[1], (MX1 - cx) / (MX1 - MX0), 0.95, 1.35, 2.95,
               "accent", mullions=0)
    for cx in (0.62, 1.78):
        B.rect(north[0], north[1], (MX1 - cx) / (MX1 - MX0), 0.95, 4.45, 5.90,
               "accent", mullions=0)
    # --- rear gable single upper window (photo p.7, offset) ---
    B.rect(west[0], west[1], 0.42, 0.95, 4.35, 5.95, "accent", mullions=0)
    # --- front porch: almost-full, hipped roof + pediment, turned columns ---
    PX0, PX1 = MX1, MX1 + 1.95
    B.box("trim", PX0, PX1, -Y + .15, Y - .15, 0, FOUND + 0.12)   # deck
    for cy in (-Y + .45, -1.55, 1.55, Y - .45):
        B.column(PX1 - 0.22, cy, FOUND + 0.12, 3.02, r=0.085)
        B.box("trim", PX1 - .48, PX1 + .04, cy - .07, cy + .07, 2.68, 3.02)  # scroll bracket
    B.hip(PX0 - 0.1, PX1, -Y + .05, Y - .05, 3.06, 3.62, 1.35, over=0.22)
    # center pediment over entry
    B.gable(PX0 + 0.55, PX1 + 0.28, -1.55, 1.55, 3.30, 4.12, axis="x", over=0.10)
    shingle_gable(B, [PX1 + 0.38, -1.55], [PX1 + 0.38, 1.55], 0.5, 2.2, 3.42, 4.02)
    B.steps([PX1, Y - .15], [PX1, -Y + .15], 0.5, w=1.35, top=FOUND + 0.12, n=3)
    # porch side rails
    for cy in (-Y + .28, Y - .28):
        B.box("trim", PX0 + .15, PX1 - .15, cy - .05, cy + .05, 1.28, 1.40)
    # --- enclosed rear porch / shallow-gabled rear wing ---
    RX0, RX1, RY0, RY1 = MX0 - 1.95, MX0, -4.05, 2.55
    B.box("roof", RX0 - .04, RX1, RY0 - .04, RY1 + .04, 0, FOUND)
    B.box("wall", RX0, RX1, RY0, RY1, FOUND, 2.92)
    B.gable(RX0, RX1, RY0, RY1, 2.92, 3.78, axis="x", over=0.30)
    shingle_gable(B, [RX0, RY1], [RX0, RY0], 0.5, 3.4, 3.05, 3.68)
    rear = ([RX0, RY1], [RX0, RY0])  # t 0=north
    def rt(cy): return (RY1 - cy) / (RY1 - RY0)
    B.door(rear[0], rear[1], rt(-0.35), w=0.98, h0=FOUND + 0.10, h1=2.72,
           transom=False)
    for cy in (-2.35, -1.45, 0.75, 1.65):
        B.rect(rear[0], rear[1], rt(cy), 0.78, 1.30, 2.62, "accent", mullions=0)
    B.steps(rear[0], rear[1], rt(-0.35), w=1.25, top=FOUND + 0.10, n=3)
    for cy in (-1.05, 0.35):  # small entry rail posts (photo p.7)
        B.column(RX0 - 0.55, cy, FOUND, 1.55, r=0.05, square=True)
    # rear porch side windows
    B.rect([RX1, RY0], [RX0, RY0], 0.5, 0.95, 1.35, 2.60, "accent", mullions=0)
    B.rect([RX0, RY1], [RX1, RY1], 0.5, 0.95, 1.35, 2.60, "accent", mullions=0)
    # rotate geometry into footprint orientation
    cosr, sinr = math.cos(ROT), math.sin(ROT)
    for bucket in B.g.materials.values():
        pos, nor = bucket["positions"], bucket["normals"]
        for i in range(0, len(pos), 3):
            x, z = pos[i], pos[i + 2]      # glTF z = -y; rotate plan (x,y)
            y = -z
            pos[i] = x * cosr - y * sinr
            pos[i + 2] = -(x * sinr + y * cosr)
            nx, nz = nor[i], nor[i + 2]; ny = -nz
            nor[i] = nx * cosr - ny * sinr
            nor[i + 2] = -(nx * sinr + ny * cosr)
    return B

def main():
    result = write_model(REF, "Snyder House", GERS, build(),
                         [0.80, 0.74, 0.64, 1], [0.30, 0.30, 0.31, 1],
                         [0.16, 0.19, 0.22, 1], EAVE, RIDGE + 0.75, NOTE,
                         texture="clapboard")
    out = {"ref": REF, "name": "Snyder House", "manual": True,
           "method": "manual-bespoke", "script": f"models/montana/flathead/94000916/sculpt.py",
           "model": f"public/models/montana/{REF}.gltf",
           "bytes": result["bytes"], "triangles": result["triangles"],
           "eaveHeightM": EAVE, "totalHeightM": RIDGE + 0.75, "heightNote": NOTE,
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
               "script": f"models/montana/flathead/94000916/sculpt.py"},
           "provenanceNote": "Manual bespoke model from NRHP nomination Section 7 + Photos PDF viewed, render-vs-photo review loop; rooted in Overture footprint dimensions/orientation, front direction flagged for verification. No generic generator, no photo textures. Coordinator merges manifest/by-GERS; GitHub later model+metadata/text only, no images."}
    p = ROOT / f"public/data/nrhp-enrich/manual-review/{REF}-result.json"
    p.write_text(json.dumps(out, indent=1))
    print(REF, result["bytes"], result["triangles"])

if __name__ == "__main__":
    main()
