#!/usr/bin/env python3
"""MANUAL bespoke model: Electric Building (02000105), Billings.
Built by hand from nomination Section 7 + Photos PDF pp.1,3,5,7
(viewed; further pages are interiors/details), NOT the generic
generator. Text: five-story commercial block, eclectic early Modern,
50 ft wide x 140 ft deep, rectangular plan, floors inset at sides on
floors 2-5 for light wells, roof single-sloped front to back w/
elevator penthouse + two towers, concrete frame, brick side/rear
walls, west primary facade terra cotta-faced concrete block, facade
in three parts: flanking vertical bays edged with tapering columns,
single window each floor + additional unit at cornice, translucent
(milk) glass panels surrounding/between window units; centre four
windows across each floor with Ionic-capped columns between and
indirect lighting below, banded by indirect lighting, cornice on
gothic arches above illuminated letters, decorative parapet, centred
flagpole on ornamental base; base altered: painted aluminium
storefront, wood doors, retractable canopy; side/rear single-pane
wire-glass industrial windows; rear (east) alley, metal fire escape.
Photos: p.1 west facade straight-on (light terra cotta, 4x4 centre
windows floors 2-5, narrow flanking bay 1 window/floor + small top
unit, vertical-slot milk-glass panels under each window, arched
arcade cornice, THE MONTANA POWER CO lettering band, capped corner
towers slightly above parapet, central crest, dark storefront canopy
w/ brewpub sign); p.3 NW oblique (brick north side, large industrial
windows near front, light-well inset); p.5 rear (large industrial
grid windows, fire escape, painted brick); p.7 SW oblique.
Footprint (OSM) is a NE-SW rectangle ~36x17 m vs text 42.7x15.2 m:
shorter/wider than text, flagged; facade at SW short end, rear NE.
No Overture height; 5 floors -> parapet ~18.6 m inferred.
Local: u=SW facade(-) to NE rear(+), v=NW(-) to SE(+) along facade.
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

REF, GERS = "02000105", "5ef1fcb5-83e2-4baf-b086-e92db5cebe57"
EAVE, TOTAL = 18.6, 20.4
NOTE = ("Manual model from nomination Section 7 + photos pp.1,3,5,7; "
        "footprint ~36x17m vs text 140x50ft (42.7x15.2m) flagged, "
        "facade SW end, no Overture height, parapet 18.6m/towers "
        "20.4m inferred for 5 floors + photo proportions.")
REVIEW = {
 "iterations": 2, "photoPagesViewed": [1, 2, 3, 4, 5, 6, 7, 8],
 "photoPagesZoomed": [1, 3, 5, 7],
 "renders": [f"public/data/nrhp-enrich/manual-review/{REF}-render1.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2-rear.png"],
 "evidenceQuotes": [
  "five-story commercial block of eclectic early Modern design",
  "building is 50' wide and 140' deep with five full floors",
  "plan is rectangular with the floors inset at the sides on floors two through five, to provide light wells",
  "roof is single sloped from front to back with an elevator penthouse and two towers",
  "brick side and rear walls. The west (primary) facade is finished with terra cotta-faced concrete block",
  "front facade is broken into three parts with flanking vertical elements that are reflected in the lower bay and extend above the main roofline terminating in capped towers",
  "These bays have a single window at each floor and an additional unit at the cornice. Surrounding the window units and between the units are translucent glass panels",
  "center section of the building has four windows across each floor with Ionic capped columns between and indirect lighting below",
  "capped with a cornice supported on gothic arches above the illuminated letters",
  "building is capped with a decorative parapet and centered flagpole on an ornamental base",
  "panels were made of translucent milk glass",
  "ground floor is fully spanned by a non-original storefront",
  "windows are single-pane wire glass units in industrial frames at the sides and rear",
  "rear of the building (east) faces onto an alley. A metal fire escape is located off the alley on the east side"],
 "gaps": [
  "Footprint-vs-text mismatch flagged: OSM footprint ~36x17 m vs text 42.7x15.2 m; modeled within footprint, facade bay rhythm from photo p.1.",
  "No Overture height; floor/parapet/tower heights inferred. Lettering (THE MONTANA POWER CO) shown as band, not text geometry; milk-glass panels as pale slot panels, indirect lighting not emissive.",
  "Side light-well insets simplified to stepped upper-floor massing; rear fire escape simplified to platforms/ladder; rooftop mechanicals/antennae omitted except penthouse + flagpole."]}

U, V, O = (0.83, 0.55), (0.55, -0.83), (0.0, 0.0)
def T(u, v): return [O[0] + u * U[0] + v * V[0], O[1] + u * U[1] + v * V[1]]

def vol(B, u0, u1, v0, v1, h0, h1, mat="wall", top=True):
    c = [T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)]
    ref = T((u0 + u1) / 2, (v0 + v1) / 2)
    for i in range(4):
        B.wall(c[i], c[(i + 1) % 4], h1, mat, h0, 0.0, ref)
    if top:
        B.g.quad(mat, P(c[0], h1), P(c[3], h1), P(c[2], h1), P(c[1], h1))

def face(u0, v0, u1, v1, ref_uv=(0, 0)):
    return T(u0, v0), T(u1, v1), T(*ref_uv)

FLOORS = [(5.0, 7.3), (8.3, 10.6), (11.6, 13.9), (14.9, 17.2)]  # floors 2-5 windows

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts)
    # massing: ground full; upper front/rear full width, middle inset (light wells)
    vol(B, -18, 18, -8.2, 8.2, 0, 4.2)
    vol(B, -18, -7, -8.2, 8.2, 4.2, EAVE)
    vol(B, 7, 18, -8.2, 8.2, 4.2, EAVE - 0.7)
    vol(B, -7, 7, -6.7, 6.7, 4.2, EAVE - 0.35)
    # single-slope roof front(high) to back: sloped slab + parapets
    B.g.quad("roof", P(T(-18, -8.2), EAVE), P(T(-18, 8.2), EAVE),
             P(T(18, 8.2), EAVE - 0.7), P(T(18, -8.2), EAVE - 0.7), u=5, v=3)
    vol(B, 4, 9, -3, 3, EAVE - 0.4, EAVE + 1.7, "wall")       # elevator penthouse
    vol(B, 3.8, 9.2, -3.2, 3.2, EAVE + 1.7, EAVE + 1.9, "roof")
    # capped corner towers at facade corners
    for v in (-7.55, 7.55):
        vol(B, -18.25, -16.1, v - 0.72, v + 0.72, 4.2, TOTAL - 0.45, "wall", top=False)
        vol(B, -18.45, -15.9, v - 0.92, v + 0.92, TOTAL - 0.45, TOTAL, "trim")
    # decorative parapet + central crest + flagpole (facade)
    seg = face(-18.1, -8.2, -18.1, 8.2)
    a, b, ref = seg
    B.strip(a, b, EAVE - 0.15, EAVE + 0.55, "trim", 0.10, ref)
    vol(B, -18.35, -17.7, -1.5, 1.5, EAVE + 0.55, EAVE + 1.55, "trim")
    c = T(-17.9, 0)
    B.g.cylinder("accent", [c[0], EAVE + 1.5, -c[1]], 0.05, 3.4, segments=6)

    # ---- west facade (u=-18, v -8.2..8.2; t=(v+8.2)/16.4)
    fac = face(-18, -8.2, -18, 8.2)
    a, b, ref = fac
    def tf(v): return (v + 8.2) / 16.4
    # flanking bays: 1 window/floor + small cornice unit + milk panels
    for v in (-6.05, 6.05):
        for h0, h1 in FLOORS:
            B.window(a, b, tf(v), 1.05, h0, h1, "accent", trim=True, mullions=0, ref=ref)
            for dv in (-0.42, 0, 0.42):  # vertical-slot milk glass below
                B.rect(a, b, tf(v + dv), 0.20, h0 - 0.95, h0 - 0.18, "trim", 0.06, ref)
        B.window(a, b, tf(v), 0.85, 17.75, 18.95, "accent", trim=True, mullions=0, ref=ref)
        # tapering edge columns (pilaster strips)
        for dv in (-1.25, 1.25):
            B.rect(a, b, tf(v + dv), 0.42, 4.2, EAVE + 0.4, "trim", 0.10, ref)
    # centre: 4 windows/floor, Ionic columns between, milk panels below
    for v in (-3.9, -1.3, 1.3, 3.9):
        for h0, h1 in FLOORS:
            B.window(a, b, tf(v), 1.55, h0, h1, "accent", trim=True, mullions=1, ref=ref)
            for dv in (-0.55, -0.18, 0.18, 0.55):
                B.rect(a, b, tf(v + dv), 0.20, h0 - 0.95, h0 - 0.18, "trim", 0.06, ref)
    for v in (-5.2, -2.6, 0, 2.6, 5.2):  # Ionic-capped columns
        B.rect(a, b, tf(v), 0.45, 4.2, 17.55, "wall", 0.13, ref)
        B.rect(a, b, tf(v), 0.72, 17.15, 17.55, "trim", 0.16, ref)
    # lettering band + gothic-arch cornice arcade
    B.strip(a, b, 17.55, 18.15, "wall", 0.14, ref)
    for i in range(15):  # letter blocks (not text geometry)
        B.rect(a, b, 0.16 + i * 0.045, 0.34, 17.68, 18.02, "accent", 0.17, ref)
    for i in range(11):  # small arches of cornice
        B.arch(a, b, 0.20 + i * 0.06, 0.62, 18.22, 18.90, "accent", trim=True, ref=ref)
    B.strip(a, b, 18.95, 19.25, "trim", 0.20, ref)
    # storefront + canopy
    B.rect(a, b, 0.5, 15.6, 0.25, 3.55, "accent", 0.10, ref)
    for v in (-6, -3, 0, 3, 6):
        B.rect(a, b, tf(v), 0.18, 0.25, 3.55, "trim", 0.14, ref)
    for v in (-4.5, 0, 4.5):  # doors
        B.door(a, b, tf(v), w=1.3, h0=0.15, h1=2.9, mat="accent", ref=ref)
    vol(B, -20.1, -18.0, -8.0, 8.0, 3.55, 4.15, "accent")     # canopy
    seg2 = face(-20.1, -8, -20.1, 8)
    aa, bb, rr = seg2
    B.disc(aa, bb, 0.5, 1.7, 4.35, "trim", 0.08, ref=rr)      # round sign disc

    # ---- sides: industrial windows front/rear sections + light-well walls
    for sgn in (-1, 1):
        v = 8.2 * sgn
        for (u0, u1) in [(-17, -8), (8, 17)]:
            seg = face(u0, v, u1, v) if sgn > 0 else face(u1, v, u0, v)
            aa, bb, rr = seg
            for t in (0.28, 0.72):
                for h0, h1 in FLOORS:
                    B.window(aa, bb, t, 2.1, h0, h1, "accent", trim=True, mullions=2, transom=True, ref=rr)
            B.window(aa, bb, 0.5, 2.4, 0.7, 3.3, "accent", trim=True, mullions=2, ref=rr)
        # light-well inset wall windows
        v2 = 6.7 * sgn
        seg = face(-6, v2, 6, v2) if sgn > 0 else face(6, v2, -6, v2)
        aa, bb, rr = seg
        for t in (0.2, 0.5, 0.8):
            for h0, h1 in FLOORS:
                B.window(aa, bb, t, 1.7, h0, h1, "accent", trim=True, mullions=1, ref=rr)
    # ---- rear (u=18): industrial grid windows + fire escape + door
    rear = face(18, 8.2, 18, -8.2)
    a, b, ref = rear
    def tr(v): return (8.2 - v) / 16.4
    for v in (-5.6, -1.9, 1.9, 5.6):
        for h0, h1 in FLOORS:
            B.window(a, b, tr(v), 2.3, h0 - 0.25, h1 + 0.25, "accent", trim=True, mullions=2, transom=True, ref=ref)
    B.door(a, b, tr(0), w=1.2, h0=0.15, h1=2.7, mat="accent", ref=ref)
    # fire escape: platforms + rails + ladder at v=0.6
    for h in (4.6, 7.9, 11.2, 14.5):
        vol(B, 18.0, 19.15, -0.7, 1.9, h, h + 0.14, "accent")
        seg = face(19.15, -0.7, 19.15, 1.9, (10, 0))
        aa, bb, rr = seg
        B.strip(aa, bb, h + 0.95, h + 1.05, "accent", 0.03, rr)
        for t in (0.08, 0.36, 0.64, 0.92):
            B.rect(aa, bb, t, 0.07, h + 0.14, h + 0.95, "accent", 0.03, rr)
    vol(B, 18.75, 18.95, 0.35, 0.85, 0.4, 15.6, "accent", top=False)  # ladder
    return B

def main():
    result = write_model(REF, "Electric Building", GERS, build(),
                         [0.82, 0.78, 0.70, 1], [0.38, 0.37, 0.36, 1],
                         [0.13, 0.16, 0.20, 1], EAVE, TOTAL, NOTE, texture="ashlar")
    out = {"ref": REF, "name": "Electric Building", "manual": True,
           "method": "manual-bespoke", "script": f"models/montana/yellowstone/02000105/sculpt.py",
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
               "script": f"models/montana/yellowstone/02000105/sculpt.py"},
           "provenanceNote": "Manual bespoke model from NRHP Section 7 + Photos PDF viewed, render-vs-photo loop; Overture footprint/GERS roots it. No generic generator, no photo textures. Coordinator merges manifest/by-GERS; no push."}
    (ROOT / f"public/data/nrhp-enrich/manual-review/{REF}-result.json").write_text(json.dumps(out, indent=1))
    print(REF, result["bytes"], result["triangles"])

if __name__ == "__main__":
    main()
