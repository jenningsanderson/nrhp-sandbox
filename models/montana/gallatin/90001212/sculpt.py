#!/usr/bin/env python3
"""MANUAL bespoke: Emerson School, Bozeman (90001212).
Section 7 + Photos PDF pp.1,3,5,7,9,11,13 viewed (captions 2,4,6,8,10,12,14).
Evidence: 1918 two-story earth-toned raked brick, square original plan,
flat built-up roof with smaller central gable, 1939 two-story west wing
(annex, PWA entrance north), crenelated parapet limestone coping, belt
courses 2nd-floor + 1st-floor sill, deep reveals, large windows limestone
sills, east primary entrance protruding, 3 segmental-arch double doorways
carved limestone architraves/quoining, EMERSON panel + 1918 shield/flag
holder in parapet, north entrance fanlight, south double doors.
Footprint OSM L: main x-20..33 y-29.3..23.7 (53m square), annex
x-51..-20 y7.1..23.7. ML height 7.4m is below photo door/window/parapet
proportions; parapet 9.0m, central gable ridge 11.2m inferred (flagged)."""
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
REF, GERS = "90001212", "af9a81af-c328-43b8-8c0f-498d423c316b"
EAVE, TOTAL = 9.0, 11.2
NOTE = ("Manual model from nomination Section 7 + photos pp.1-14; earth-toned "
        "brick school, crenelated parapet, triple-arch east entrance, central "
        "gable, 1939 west annex; parapet 9.0m/ridge 11.2m inferred from photo "
        "proportions (Overture ML height 7.4m too low for 2 tall stories+parapet).")
REVIEW = {"iterations": 2, "photoPagesViewed": [1,3,5,7,9,11,13],
 "captionPagesViewed": [2,4,6,8,10,12,14],
 "renders": [f"public/data/nrhp-enrich/manual-review/{REF}-render1.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2-south.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2-north.png"],
 "evidenceQuotes": [
  "Emerson School is a two-story brick building",
  "original portion of the building has a square floor plan, concrete foundation, a flat built-up roof with a smaller gable roof located directly in the center",
  "In 1939, a two-story wing was constructed on the west elevation",
  "exterior walls of the school are of raked, earth toned brick set in common bond",
  "Carved limestone was also used as coping for the slightly crenelated parapet, for belt courses at the second floor and first floor sill levels",
  "quoining surrounding the segmental arched entrances",
  "primary entrance on the east elevation facing Grand Ave. protrudes slightly from the building and is composed of three doorways",
  "name \"Emerson\" is inscribed in a stone panel set above the central archway",
  "carved stone shield with \"1918\" is set in the center of the parapet on the front facade",
  "north entrance features decorative detailing similar to the primary entrances, and a multi-light fanlight is set above the double wooden doors"],
 "gaps": ["Height inferred from photo proportions; Overture ML 7.4m kept only as lower bound (flagged override).",
  "Central gable size/axis not visible in photos; sized over auditorium core per text, axis E-W assumed.",
  "Window counts on west/rear elevations inferred from grouped classroom windows on photographed facades; 1980s replacement sash simplified to tall grouped units.",
  "Annex roof: photo p.13 shows sloped roof band behind parapet; modelled low gable set back from parapet.",
  "Text p.7 continuation says 'east wing, built in 1939' contradicting p.1 'west elevation' + footprint annex on west; west followed."]}

def build():
    pts, _ = footprint(GERS); B = Builder(pts)
    # main square + west annex, concrete foundation plinth
    B.box("trim", -20.2, 33.2, -29.5, 23.9, 0, 0.8)
    B.box("wall", -20, 33, -29.3, 23.7, 0.6, 8.55)
    for (x0,x1,y0,y1) in [(-20,33,23.25,23.7),(-20,33,-29.3,-28.85),
                          (32.55,33,-29.3,23.7),(-20,-19.55,-29.3,23.7)]:
        B.box("wall", x0, x1, y0, y1, 8.55, EAVE)  # parapet ring
    B.box("trim", -51.2, -19.8, 6.9, 23.9, 0, 0.8)
    B.box("wall", -51, -20, 7.1, 23.7, 0.6, 8.15)
    for (x0,x1,y0,y1) in [(-51,-20,23.25,23.7),(-51,-20,7.1,7.55),(-51,-50.55,7.1,23.7)]:
        B.box("wall", x0, x1, y0, y1, 8.15, 8.6)
    # flat roofs set below parapet + central gable + annex low gable
    B.box("roof", -19.4, 32.4, -28.7, 23.1, 8.55, 8.75)
    B.box("roof", -50.4, -20.6, 7.7, 23.1, 8.2, 8.38)
    B.box("wall", -6, 16, -10, 8, 8.6, 9.1)
    B.gable(-6, 16, -10, 8, 9.05, TOTAL, axis="x", over=0.25)
    B.gable(-48, -23, 9.5, 21.5, 8.35, 9.55, axis="x", over=0.2)
    B.chimney(-14.5, -19, 8.6, 10.4, w=1.3)  # cut-down smokestack
    # belt courses + coping on all main faces; annex belts
    faces = [([33,-29.3],[33,23.7]), ([33,23.7],[-20,23.7]),
             ([-20,-29.3],[33,-29.3]), ([-20,7.1],[-20,-29.3])]
    for a, b in faces:
        for h0, h1 in ((0.95,1.12),(4.55,4.78),(8.62,8.9)):
            B.strip(a, b, h0, h1, "trim", 0.09)
    annex_faces = [([-51,7.1],[-20,7.1]), ([-20,23.7],[-51,23.7]), ([-51,23.7],[-51,7.1])]
    for a, b in annex_faces:
        for h0, h1 in ((0.95,1.12),(4.55,4.78),(8.28,8.55)):
            B.strip(a, b, h0, h1, "trim", 0.09)
    # crenellations along east + south + north parapets (main)
    for (a, b) in faces[:3]:
        n = int(math.hypot(b[0]-a[0], b[1]-a[1]) / 2.6)
        for i in range(n):
            t = (i+0.5)/n
            B.poly(a, b, t, 1.15, [(-.5,8.9),(.5,8.9),(.5,9.32),(-.5,9.32)], "wall", 0.06)
            B.poly(a, b, t, 1.25, [(-.5,9.3),(.5,9.3),(.5,9.42),(-.5,9.42)], "trim", 0.07)
    # EAST primary facade: projecting entrance block, triple arches, steps
    B.box("wall", 33, 34.1, -9.6, 4.0, 0.6, 8.55)
    B.box("wall", 33, 34.1, -9.6, 4.0, 8.55, EAVE)
    ef = ([34.1,-9.6],[34.1,4.0])
    for t in (0.2, 0.5, 0.8):
        B.arch(ef[0], ef[1], t, 2.0, 1.0, 4.35, mat="accent", keystone=True)
        B.rect(ef[0], ef[1], t, 2.3, 5.0, 8.15, mullions=2)
    for t in (0.05, 0.35, 0.65, 0.95):  # quoin piers between arches
        B.poly(ef[0], ef[1], t, 0.55, [(-.5,0.9),(.5,0.9),(.5,4.6),(-.5,4.6)], "trim", 0.08)
    B.strip(ef[0], ef[1], 4.62, 4.95, "trim", 0.1)          # frieze band
    B.rect(ef[0], ef[1], 0.5, 3.4, 4.68, 4.92, mat="trim", trim=False, mullions=0)  # EMERSON panel
    B.disc(ef[0], ef[1], 0.5, 1.15, 8.85, "trim", 0.1, ring=True)  # 1918 shield
    B.steps(ef[0], ef[1], 0.5, w=12.5, top=1.0, n=6)
    # east flanking wings: tall windows both floors
    east = ([33,-29.3],[33,23.7])
    for yy in (-25.5,-20.5,-15.5, 8.5,13.5,18.5,22.0):
        t = (yy+29.3)/53.0
        B.rect(east[0], east[1], t, 1.9, 1.35, 4.1, mullions=1)
        B.rect(east[0], east[1], t, 1.9, 5.15, 8.15, mullions=1)
    # SOUTH facade (photo p.11): grouped windows + SE entrance arch
    south = ([-20,-29.3],[33,-29.3])
    for xx in (-14,-4,6,26):
        t = (xx+20)/53.0
        B.rect(south[0], south[1], t, 3.6, 1.35, 4.0, mullions=2)
        B.rect(south[0], south[1], t, 3.6, 5.15, 7.9, mullions=2)
    B.arch(south[0], south[1], (17+20)/53.0, 2.1, 0.75, 3.9, mat="accent", keystone=True)
    B.rect(south[0], south[1], (17+20)/53.0, 1.7, 5.15, 7.9, mullions=1)
    B.disc(south[0], south[1], (17+20)/53.0, 0.8, 4.45, "trim", 0.1, ring=True)
    B.steps(south[0], south[1], (17+20)/53.0, w=3.2, top=0.75, n=3)
    # NORTH facade: old NE doorway + grouped windows; annex PWA entrance+frieze
    north = ([33,23.7],[-20,23.7])
    B.arch(north[0], north[1], (33-27)/53.0, 2.0, 0.8, 4.1, mat="accent", keystone=True)
    B.steps(north[0], north[1], (33-27)/53.0, w=3.0, top=0.8, n=3)
    for xx in (20,10,0,-10):
        t = (33-xx)/53.0
        B.rect(north[0], north[1], t, 3.6, 1.35, 4.0, mullions=2)
        B.rect(north[0], north[1], t, 3.6, 5.15, 7.9, mullions=2)
    anorth = ([-20,23.7],[-51,23.7])
    B.arch(anorth[0], anorth[1], 0.42, 2.2, 0.8, 4.25, mat="accent", keystone=True)
    B.rect(anorth[0], anorth[1], 0.42, 3.6, 4.55, 5.35, mat="trim", trim=False, mullions=2)  # PWA frieze
    B.steps(anorth[0], anorth[1], 0.42, w=3.4, top=0.8, n=3)
    for t in (0.12, 0.72, 0.9):
        B.rect(anorth[0], anorth[1], t, 3.4, 1.35, 4.0, mullions=2)
        B.rect(anorth[0], anorth[1], t, 3.4, 5.15, 7.7, mullions=2)
    # ANNEX SOUTH (photo p.13): grouped classroom windows, basement lights
    asouth = ([-51,7.1],[-20,7.1])
    for i in range(6):
        t = 0.09 + i*0.165
        B.rect(asouth[0], asouth[1], t, 3.2, 5.0, 7.6, mullions=2)
        if i > 0:
            B.rect(asouth[0], asouth[1], t, 3.2, 1.5, 3.9, mullions=2)
    B.rect(asouth[0], asouth[1], 0.09, 1.6, 0.35, 1.05, mullions=1)
    # WEST faces
    west = ([-20,7.1],[-20,-29.3])
    for i in range(5):
        t = 0.12 + i*0.19
        B.rect(west[0], west[1], t, 3.4, 1.35, 4.0, mullions=2)
        B.rect(west[0], west[1], t, 3.4, 5.15, 7.9, mullions=2)
    awest = ([-51,23.7],[-51,7.1])
    for t in (0.3, 0.7):
        B.rect(awest[0], awest[1], t, 3.0, 1.35, 4.0, mullions=2)
        B.rect(awest[0], awest[1], t, 3.0, 5.15, 7.7, mullions=2)
    return B

def main():
    result = write_model(REF, "Emerson School", GERS, build(),
        [0.52,0.36,0.27,1], [0.30,0.29,0.28,1], [0.17,0.18,0.20,1],
        EAVE, TOTAL, NOTE, texture="brick")
    out = {"ref": REF, "name": "Emerson School", "manual": True,
     "method": "manual-bespoke", "script": f"models/montana/gallatin/90001212/sculpt.py",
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
       "scriptPath": f"models/montana/gallatin/90001212/sculpt.py",
       "reviewRenderPaths": REVIEW["renders"],
       "reviewPath": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
       "noPhotoTextures": True, "noGenericGenerator": True,
       "publishingNote": "GitHub later: model+metadata/text only, NO images (renders/photo side-by-sides stay local)."},
     "footprintMismatch": "Footprint L-shape followed exactly; height override: parapet 9.0m/central gable 11.2m inferred from photos vs Overture ML 7.4m."}
    (ROOT/f"public/data/nrhp-enrich/manual-review/{REF}-result.json").write_text(json.dumps(out, indent=1))
    print(REF, result)
if __name__ == "__main__": main()
