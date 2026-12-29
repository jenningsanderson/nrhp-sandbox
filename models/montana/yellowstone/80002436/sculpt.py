#!/usr/bin/env python3
"""MANUAL bespoke: Fire House No. 2, Billings (80002436).
Section 7 + Photos PDF pp.1,3,5,7,9 viewed (captions 2,4,6,8,10:
West, NorthWest, SouthWest elevations, cast-stone details).
Evidence: 1911, two story full basement red brick, Prairie commercial,
pressed tin cornice + cast stone ornament, bifolding garage doors
removed openings filled concrete block+windows, narrow double-hung sash
closely spaced front framed continuous panelled sill + paired-bracket
cornice, parapet stone cap perimeter as cornice, 2nd-floor windows in
groupings divided ornamental cast stone, same motif columns dividing
garage doors, overlaid stepped panels guttae clusters bottoms, open
garage + rear stables, side entrance southwest stair tower (photo p.3
shows canopied side door on north wall - discrepancy noted).
FOOTPRINT MISMATCH (major): Overture/OSM polygon is 6.5x6.9m - far too
small for 2 apparatus bays + 6 upper windows + garage/stable depth in
photos. Sculpted evidence form 12.0m front x 21.0m deep at footprint
centroid, axes from footprint (front plane NNE, depth ESE, rotate -58).
Height: parapet 8.4m/chimney 10.2m from photo proportions (manifest
area-default 5.0m rejected)."""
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
REF, GERS = "80002436", "a883e83d-249a-4357-93d2-39f04ceefc7f"
EAVE, TOTAL = 8.4, 10.2
NOTE = ("Manual model from nomination Section 7 + photos pp.1-10; red brick "
        "Prairie fire house, paired-bracket tin cornice, cast-stone stepped "
        "panels, infilled apparatus bays; FOOTPRINT MISMATCH: Overture "
        "6.5x6.9m polygon too small, evidence form 12x21m at centroid; "
        "parapet 8.4m/chimney 10.2m inferred.")
REVIEW = {"iterations": 2, "photoPagesViewed": [1,3,5,7,9],
 "captionPagesViewed": [2,4,6,8,10],
 "renders": [f"public/data/nrhp-enrich/manual-review/{REF}-render1.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2-sw.png"],
 "evidenceQuotes": [
  "two story, full basement, red brick building",
  "pressed tin cornice and cast stone ornament decorate the exterior",
  "removal of the front bifolding garage doors and the openings filled with concrete block and windows",
  "massing of narrow double hung sash windows on the front facade in a closely spaced pattern and framed by a continuous pannelled sill and paired-bracket cornice",
  "parapet above the cornice is capped with a stone edge that runs the perimeter of the building as does the cornice",
  "windows on the second floor levels are divided into groupings by an ornamental cast stone",
  "similar motif is used on the columns dividing the garage doors",
  "ornament is a series of overlaid and stepped panels that have clusters of guttae at the bottoms",
  "main floor of the station is an open garage with horse stables in the rear",
  "side entrance on the southwest side of the building that enters a stair tower to the upstairs"],
 "gaps": ["FOOTPRINT MISMATCH (major): Overture/OSM polygon 6.5x6.9m cannot contain photographed 2-bay front + long garage/stable block; evidence dimensions 12.0x21.0m estimated from bay/window scale, centroid+axes retained, provisional match needs re-join review.",
  "Height inferred from photo proportions; manifest area-default 5.0m rejected for 2-story apparatus building.",
  "Side-door side conflict: text southwest, photo p.3 (NW elevation) shows canopied door on north wall; modelled north per photo.",
  "Rear (east) elevation unseen; windows/chimney from p.5 roofline, fenestration inferred.",
  "Infilled bays modelled as boarded/block panels with windows per 1979 photos, not original bifolding doors."]}

def rotate(B, deg):
    th = math.radians(deg); c, s = math.cos(th), math.sin(th)
    for bucket in B.g.materials.values():
        for key in ("positions", "normals"):
            v = bucket[key]
            for i in range(0, len(v), 3):
                x, y = v[i], -v[i+2]
                v[i] = x*c - y*s; v[i+2] = -(x*s + y*c)

def stepped_panel(B, a, b, t, h0, h1):
    """Cast-stone overlaid stepped panel with guttae cluster (photos pp.7,9)."""
    B.poly(a, b, t, 0.62, [(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)], "trim", 0.16)
    B.poly(a, b, t, 0.95, [(-.5,h1-0.55),(.5,h1-0.55),(.5,h1-0.18),(-.5,h1-0.18)], "trim", 0.13)
    B.poly(a, b, t, 0.4, [(-.5,h0-0.42),(.5,h0-0.42),(.5,h0),(-.5,h0)], "trim", 0.18)
    for dt in (-0.14, 0, 0.14):
        B.poly(a, b, t+dt/12.0, 0.11, [(-.5,h0-0.68),(.5,h0-0.68),(.5,h0-0.42),(-.5,h0-0.42)], "trim", 0.18)

def build():
    pts, _ = footprint(GERS); B = Builder(pts)
    # evidence massing: depth x-10.5..10.5 (front west -x), width y-6..6
    B.box("trim", -10.65, 10.65, -6.15, 6.15, 0, 0.7)       # stone base
    B.box("wall", -10.5, 10.5, -6, 6, 0.55, 7.65)
    B.box("roof", -10.2, 10.2, -5.7, 5.7, 7.9, 8.08)        # flat roof
    # parapet + stone cap + projecting pressed-tin cornice, perimeter
    for (x0,x1,y0,y1) in [(-10.65,-10.2,-6.15,6.15),(10.2,10.65,-6.15,6.15),
                          (-10.65,10.65,5.7,6.15),(-10.65,10.65,-6.15,-5.7)]:
        B.box("wall", x0, x1, y0, y1, 7.65, EAVE)
        B.box("trim", x0-0.07, x1+0.07, y0-0.07, y1+0.07, EAVE-0.16, EAVE+0.02)
    faces = [([-10.5,-6],[-10.5,6]), ([-10.5,6],[10.5,6]),
             ([10.5,-6],[-10.5,-6]), ([10.5,6],[10.5,-6])]
    for a, b in faces:
        B.strip(a, b, 7.32, 7.68, "trim", 0.34)   # cornice fascia
        B.strip(a, b, 7.05, 7.32, "trim", 0.2)
        L = math.hypot(b[0]-a[0], b[1]-a[1]); n = int(L/1.55)
        for i in range(n):  # paired brackets under cornice
            t = (i+0.5)/n
            for dt in (-0.16/L, 0.16/L):
                B.poly(a, b, t+dt, 0.17, [(-.5,6.62),(.5,6.62),(.5,7.08),(-.5,7.08)], "trim", 0.24)
        B.strip(a, b, 4.42, 4.62, "trim", 0.1)    # floor belt
    # WEST front: 2 infilled apparatus bays, piers w/ stepped panels
    front = ([-10.5,-6],[-10.5,6])
    def ft(y): return (y+6)/12.0
    for yc in (-2.95, 2.95):
        B.poly(front[0], front[1], ft(yc), 4.1, [(-.5,0.35),(.5,0.35),(.5,4.05),(-.5,4.05)], "trim", 0.07)
        B.poly(front[0], front[1], ft(yc), 3.75, [(-.5,0.55),(.5,0.55),(.5,3.85),(-.5,3.85)], "trim", 0.1)  # boarded/block infill (1979 photo)
        B.rect(front[0], front[1], ft(yc-0.85), 1.35, 1.75, 3.15, mullions=1)
        B.rect(front[0], front[1], ft(yc+0.95), 1.1, 1.9, 3.15)
    for yc in (-5.45, 0, 5.45):
        stepped_panel(B, front[0], front[1], ft(yc), 3.35, 4.42)
        B.poly(front[0], front[1], ft(yc), 0.5, [(-.5,0.55),(.5,0.55),(.5,3.35),(-.5,3.35)], "trim", 0.09)
    # upper front: 6 narrow windows, continuous panelled sill, stone dividers
    B.strip(front[0], front[1], 4.78, 5.02, "trim", 0.14)
    for i, yc in enumerate((-4.35,-2.95,-1.15,1.15,2.95,4.35)):
        B.rect(front[0], front[1], ft(yc), 0.95, 5.05, 7.15)
    for yc in (-5.45,-2.05,0,2.05,5.45):
        stepped_panel(B, front[0], front[1], ft(yc), 5.35, 7.3)
    # NORTH side (photo p.3): upper windows, tall lower, canopied side door
    north = ([-10.5,6],[10.5,6])
    def nt(x): return (x+10.5)/21.0
    for x in (-7.5,-3.5,0.5,4.5,8.5):
        B.rect(north[0], north[1], nt(x), 1.0, 5.05, 7.15)
    for x in (-3.5,0.5,4.5,8.5):
        B.rect(north[0], north[1], nt(x), 0.95, 1.7, 3.9)
    B.door(north[0], north[1], nt(-8.6), w=1.0, h0=0.7, h1=3.0, transom=True)
    B.box("roof", -9.35, -7.85, 6.0, 6.85, 3.35, 3.5)  # door canopy
    B.steps(north[0], north[1], nt(-8.6), w=1.7, top=0.7, n=3)
    for x in (-6,2,7):
        B.rect(north[0], north[1], nt(x), 0.9, 0.2, 0.85)
    # SOUTH side (photo p.5)
    south = ([10.5,-6],[-10.5,-6])
    def st(x): return (10.5-x)/21.0
    for x in (-7.5,-3.5,0.5,4.5,8.5):
        B.rect(south[0], south[1], st(x), 1.0, 5.05, 7.15)
    for x in (-6.5,-2.5,1.5,5.5,9.0):
        B.rect(south[0], south[1], st(x), 0.95, 1.7, 3.9)
    for yc in (-5.45, 5.45):
        pass
    stepped_panel(B, south[0], south[1], st(-9.6), 5.35, 7.3)
    stepped_panel(B, north[0], north[1], nt(-9.6), 5.35, 7.3)
    # EAST rear + chimney (p.5 roofline)
    rear = ([10.5,6],[10.5,-6])
    for t in (0.25, 0.5, 0.75):
        B.rect(rear[0], rear[1], t, 1.0, 5.05, 7.15)
        B.rect(rear[0], rear[1], t, 0.95, 1.7, 3.9)
    B.chimney(8.6, -2.5, 8.0, TOTAL, w=1.0)
    rotate(B, -58)
    return B

def main():
    result = write_model(REF, "Fire House No. 2", GERS, build(),
        [0.55,0.26,0.20,1], [0.32,0.30,0.29,1], [0.15,0.18,0.22,1],
        EAVE, TOTAL, NOTE, texture="brick")
    out = {"ref": REF, "name": "Fire House No. 2", "manual": True,
     "method": "manual-bespoke", "script": f"models/montana/yellowstone/80002436/sculpt.py",
     "model": f"public/models/montana/{REF}.gltf", "bytes": result["bytes"],
     "triangles": result["triangles"], "eaveHeightM": EAVE, "totalHeightM": TOTAL,
     "iterations": REVIEW["iterations"],
     "review": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
     "renders": REVIEW["renders"], "gaps": REVIEW["gaps"],
     "materials": {"nrhpRef": REF,
       "npsTextPdfUrl": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/{REF}.pdf",
       "npsPhotosPdfUrl": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/{REF}.pdf",
       "nrhpAssetUrl": f"https://npgallery.nps.gov/AssetDetail/NRIS/{REF}",
       "textCache": f".cache-nrhp-text/{REF}.txt",
       "photosCache": f".cache-nrhp-photos/{REF}.pdf",
       "photoPagesViewed": REVIEW["photoPagesViewed"],
       "captionPagesViewed": REVIEW["captionPagesViewed"],
       "evidenceQuotes": REVIEW["evidenceQuotes"], "overtureRelease": "2026-11-18.0",
       "gersId": GERS,
       "footprintSource": "public/models/montana/manifest.json + .cache-nrhp-match/overture-montana.json",
       "scriptPath": f"models/montana/yellowstone/80002436/sculpt.py",
       "reviewRenderPaths": REVIEW["renders"],
       "reviewPath": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
       "noPhotoTextures": True, "noGenericGenerator": True,
       "publishingNote": "GitHub later: model+metadata/text only, NO images (renders/photo side-by-sides stay local)."},
     "footprintMismatch": "MAJOR: Overture/OSM footprint 6.5x6.9m is far too small for photographed building; sculpted evidence form 12.0x21.0m at footprint centroid with footprint axes, parapet 8.4m vs area-default 5.0m. Provisional match needs re-join review."}
    (ROOT/f"public/data/nrhp-enrich/manual-review/{REF}-result.json").write_text(json.dumps(out, indent=1))
    print(REF, result)
if __name__ == "__main__": main()
