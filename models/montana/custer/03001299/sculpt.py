#!/usr/bin/env python3
"""MANUAL bespoke model: Thomas and Beulah Shore House (03001299),
602 S. Strevell Ave., Miles City. Built by hand from nomination
Section 7 + Photos PDF pp.1,3,5,7,9,11,13,15,17,19 viewed (odd pp.),
NOT the generic generator. Cache-first; no NPS fetch.

FOOTPRINT MISMATCH: matched Overture/OSM w1415928058 is a 7.78x13.93 m
rectangle, long axis N-S, class=garage, ML height 2.72 m. The documented
house is oriented east-west, faces west, with long north/south elevations
(tripled windows + entry + single window + east enclosed porch on the
south, photo p.11) -- it cannot fit the matched polygon as oriented.
Model uses the footprint dimensions transposed (13.93 E-W x 7.78 N-S,
front porch + main block + east enclosed porch) in documented
orientation, centered at origin; must NOT be map-placed on the matched
polygon until coordinator verifies/rematches (it may be the garage).

Evidence: 1914 Bungalow, 1.5 story, rectangular plan, hipped asphalt
roof, interior brick chimney corbelled cap, raised concrete foundation/
daylight basement, clapboard, wood water table, wide fascia, flared
overhanging eaves, exposed scrolled rafter ends. Clipped-gable dormers
N/S/E + two on west slope flanking porch; dormer 2-lite casements,
clipped top corners. Clipped-gable porch center third of west front,
5 concrete steps, concrete pad, X-braced banisters, heavy brackets,
Craftsman door (3 elongated lites + 3 small) flanked by multi-lite
sidelights with board-and-batten kickplates; tripled 4/4 double-hung
either side of porch. North: ribbon of 3 small 4-lite casements west
(shutters), centered 4-lite casement, 3-lite modern casement east
(shutters). South: tripled 4/4 west, entry slightly west of center
under clipped-gable bracketed hood (4 steps), single 6/6 east with
shutters. East shed-roof enclosed porch: half-walls clapboard, ribbons
of 1/1 double-hung (8 east, 3 south, none north), 2 east doors.
Shed/garage are separate contributing buildings, not modeled.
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

REF, GERS = "03001299", "8284c81f-307b-4778-929b-dc14030a3113"
# transposed footprint dims; x east (front west -x), y north
X0, X1, Y = -6.95, 6.95, 3.89          # total incl. porches
MX0, MX1 = -5.30, 4.00                  # main block
EAVE, RIDGE, FOUND = 3.85, 6.55, 0.78
NOTE = ("Manual model from nomination Section 7 + photos; FOOTPRINT "
        "MISMATCH: matched Overture/OSM w1415928058 is 7.78x13.93m "
        "long-axis N-S, class garage, ML height 2.72m, while documented "
        "house is E-W oriented facing west with long N/S elevations -- "
        "model uses footprint dimensions transposed in documented "
        "orientation, centered at origin, do not map-place on matched "
        "polygon until rematched; eave 3.85m/ridge 6.55m from 1.5 "
        "stories + photo proportions.")
REVIEW = {
 "iterations": 3,
 "photoPagesViewed": [1, 3, 5, 7, 9, 11, 13, 15, 17, 19],
 "photoPagesZoomed": [1, 5, 11],
 "renders": ["public/data/nrhp-enrich/manual-review/03001299-render1.png",
             "public/data/nrhp-enrich/manual-review/03001299-render2.png",
             "public/data/nrhp-enrich/manual-review/03001299-render2-south.png",
             "public/data/nrhp-enrich/manual-review/03001299-render3.png"],
 "evidenceQuotes": [
  "residence is a 1 1/2-story building constructed in the Bungalow style. It is oriented east and west and faces west onto Strevell Avenue",
  "hipped roof covers a rectangular plan",
  "interior brick chimney with a corbelled cap",
  "raised concrete foundation with a daylight basement",
  "walls of the dwelling are sheathed in clapboard siding with a wood water table",
  "overhanging eaves are flared and supported by exposed rafters with decorative scrolled ends",
  "Single dormers on the north, south, and east slopes of the roof have clipped gable roofs",
  "west (front) slope features two dormers, one on either side of the porch",
  "clipped gable-roofed porch dominates the center third of the west (front) elevation",
  "x-braced banisters constructed of dimensional lumber",
  "Craftsman-style door has three elongated, fixed lites surmounted by three small fixed lites",
  "door is flanked by multi-lite sidelights with vertical board and batten kickplates",
  "Tripled four-over-four double-hung windows are located on the west elevation, on either side of the entry porch",
  "north elevation: three-lite modern casement window to the east, original four-lite casement centered, ribbon of three small four-lite casements to the west",
  "south elevation: tripled four-over-four double-hung window to the west, entry slightly west of center sheltered by a clipped-gable roof hood, single six-over-six double-hung window to the east",
  "shed-roofed enclosed porch covers the east (rear) elevation; ribbons of 1/1 double-hung windows; three across the south elevation of the porch, eight across the east; north elevation no fenestration"],
 "gaps": [
  "FOOTPRINT MISMATCH: matched Overture/OSM w1415928058 polygon 7.78x13.93 m, long axis N-S, class garage, ML height 2.72 m; documented house oriented E-W facing west with long north/south elevations (photo p.11 south: triple+entry+single+east-porch triple). Model built in documented orientation using footprint dimensions transposed (13.93 E-W incl. front/east porches x 7.78 N-S), centered at origin; must not be map-placed on matched polygon/centroid until coordinator rematches (polygon may be the detached garage).",
  "No dimensions/heights in text; eave 3.85 m, ridge 6.55 m, porch/main/east-porch split inferred from 1.5 stories, 5 porch steps and photo proportions.",
  "Wall color white/cream from B/W photos (clapboard, no color in text); shutters dark as photographed; asphalt roof dark gray.",
  "Scrolled rafter ends, dormer clipped pane corners and X-bracing simplified as geometry; shed and garage (separate contributing buildings) not modeled."]}

def triple(B, a, b, t, w=1.85, h0=1.55, h1=3.15, shutters=False):
    B.rect(a, b, t, w, h0, h1, "accent", mullions=2)
    if shutters:
        n, L = B.outward(a, b)
        for s in (-1, 1):
            B.poly(a, b, t + s * (w / 2 + 0.17) / L, 0.32,
                   [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], "accent", 0.06)

def dormer(B, cx, cy, facing):
    """Clipped-gable dormer facing N/S/E/W ('n','s','e','w')."""
    w, d, h0, h1 = 1.30, 1.05, 4.15, 5.02
    if facing in "ns":
        s = 1 if facing == "n" else -1
        B.box("wall", cx - w/2, cx + w/2, cy - d/2, cy + d/2, h0 - 0.7, h1)
        a, b = [cx - w/2, cy + s*d/2], [cx + w/2, cy + s*d/2]
        if s < 0: a, b = b, a
        # clipped-corner 2-lite casement
        B.poly(a, b, 0.5, 0.95, [(-.5, 4.32), (.5, 4.32), (.5, 4.78),
               (.32, 4.92), (-.32, 4.92), (-.5, 4.78)], "accent", 0.07)
        B.poly(a, b, 0.5, 0.07, [(-.5, 4.32), (.5, 4.32), (.5, 4.88), (-.5, 4.88)], "trim", 0.09)
        B.hip(cx - w/2, cx + w/2, cy - d/2, cy + d/2, h1, h1 + 0.42, 0.40, over=0.16)
    else:
        s = 1 if facing == "e" else -1
        B.box("wall", cx - d/2, cx + d/2, cy - w/2, cy + w/2, h0 - 0.7, h1)
        a, b = [cx + s*d/2, cy - w/2], [cx + s*d/2, cy + w/2]
        if s < 0: a, b = b, a
        B.poly(a, b, 0.5, 0.95, [(-.5, 4.32), (.5, 4.32), (.5, 4.78),
               (.32, 4.92), (-.32, 4.92), (-.5, 4.78)], "accent", 0.07)
        B.poly(a, b, 0.5, 0.07, [(-.5, 4.32), (.5, 4.32), (.5, 4.88), (-.5, 4.88)], "trim", 0.09)
        B.hip(cx - d/2, cx + d/2, cy - w/2, cy + w/2, h1, h1 + 0.42, 0.40, over=0.16)

def build():
    B = Builder([[X0, -Y], [X1, -Y], [X1, Y], [X0, Y]])
    # foundation + main walls + water table + fascia
    B.box("roof", MX0 - .06, MX1 + .06, -Y - .06, Y + .06, 0, FOUND)
    B.box("wall", MX0, MX1, -Y, Y, FOUND, EAVE)
    for a, b in [([MX0, -Y], [MX1, -Y]), ([MX1, -Y], [MX1, Y]),
                 ([MX1, Y], [MX0, Y]), ([MX0, Y], [MX0, -Y])]:
        B.strip(a, b, FOUND - .06, FOUND + .14, "trim", 0.09)   # water table
        B.strip(a, b, EAVE - .28, EAVE, "trim", 0.10)           # wide fascia
        B.strip(a, b, 0.18, 0.62, "accent", 0.10) if False else None
    # basement casements N/S
    for a, b in [([MX0, Y], [MX1, Y]), ([MX1, -Y], [MX0, -Y])]:
        for t in (0.22, 0.55, 0.85):
            B.rect(a, b, t, 0.75, 0.22, 0.62, "accent", mullions=0)
    # flared eave band + hipped roof + exposed rafter tails
    B.hip(MX0, MX1, -Y, Y, EAVE - 0.10, EAVE + 0.34, 0.62, over=0.46)
    B.hip(MX0, MX1, -Y, Y, EAVE + 0.24, RIDGE, 3.05, over=0.24)
    for i in range(13):
        x = MX0 + 0.4 + i * (MX1 - MX0 - 0.8) / 12
        for s in (-1, 1):
            B.box("trim", x - .05, x + .05, s * (Y + .18) - .28, s * (Y + .18) + .28,
                  EAVE - .30, EAVE - .16)
    B.chimney(-2.1, 0, RIDGE - 0.7, RIDGE + 0.80, w=0.52, mat="roof")
    # dormers: N, S, E, two W flanking porch
    dormer(B, -0.4, Y - 1.05, "n"); dormer(B, -1.1, -Y + 1.05, "s")
    dormer(B, MX1 - 1.0, 0, "e")
    dormer(B, MX0 + 1.0, 2.55, "w"); dormer(B, MX0 + 1.0, -2.55, "w")
    # --- west front ---
    west = ([MX0, Y], [MX0, -Y])  # t: 0=north .. 1=south
    for cy in (2.55, -2.55):
        triple(B, west[0], west[1], (Y - cy) / (2 * Y))
    # entry door + sidelights (behind porch)
    B.rect(west[0], west[1], 0.5, 1.05, FOUND, 2.95, "accent", mullions=2)
    for cy in (0.88, -0.88):
        B.rect(west[0], west[1], (Y - cy) / (2 * Y), 0.52, FOUND, 2.95,
               "accent", mullions=0)
        B.poly(west[0], west[1], (Y - cy) / (2 * Y), 0.52,
               [(-.5, FOUND), (.5, FOUND), (.5, 1.45), (-.5, 1.45)], "trim", 0.09)
    # front porch: pad, posts, brackets, X-railing, clipped-gable roof, steps
    PX0 = X0 + 0.15
    B.box("trim", PX0, MX0, -1.45, 1.45, 0, FOUND)              # concrete pad
    for cy in (-1.32, 1.32):
        B.column(PX0 + 0.18, cy, FOUND, 3.15, r=0.11, square=True)
        B.box("trim", PX0 + 0.02, PX0 + 0.55, cy - .07, cy + .07, 2.78, 3.15)  # bracket
    for cy in (-1.32, 1.32):  # side X-rails
        a, b = [PX0 + 0.18, cy], [MX0, cy]
        for sgn in (1, -1):
            B.poly(a, b, 0.5, 1.45, [(-.5, FOUND + .12 if sgn > 0 else FOUND + .72),
                   (.5, FOUND + .72 if sgn > 0 else FOUND + .12),
                   (.5, (FOUND + .80) if sgn > 0 else FOUND + .20),
                   (-.5, (FOUND + .20) if sgn > 0 else FOUND + .80)], "trim", 0.05)
    a, b = [PX0 + 0.18, -1.32], [PX0 + 0.18, 1.32]  # front X-rails flanking steps
    for t in (0.18, 0.82):
        for sgn in (1, -1):
            B.poly(a, b, t, 0.85, [(-.5, FOUND + .12 if sgn > 0 else FOUND + .72),
                   (.5, FOUND + .72 if sgn > 0 else FOUND + .12),
                   (.5, (FOUND + .80) if sgn > 0 else FOUND + .20),
                   (-.5, (FOUND + .20) if sgn > 0 else FOUND + .80)], "trim", 0.05)
    B.box("trim", PX0 + .05, PX0 + .30, -1.45, 1.45, FOUND + .72, FOUND + .84)
    # porch clipped-gable roof (ridge E-W, clipped west end via hip)
    B.hip(PX0 - 0.15, MX0 + 0.35, -1.62, 1.62, 3.18, 3.92, 0.80, over=0.12)
    B.g.triangle("wall", P([PX0 + 0.02, -1.45], 3.18), P([PX0 + 0.02, 1.45], 3.18),
                 P([PX0 + 0.02, 0], 3.92))
    B.steps([PX0, 1.45], [PX0, -1.45], 0.5, w=1.25, top=FOUND, n=5)
    # --- north elevation ---
    north = ([MX1, Y], [MX0, Y])  # t 0=east
    def tx(x): return (MX1 - x) / (MX1 - MX0)
    triple(B, north[0], north[1], tx(-4.15), w=1.50, h0=2.05, h1=2.88, shutters=True)
    B.rect(north[0], north[1], tx(-0.55), 0.85, 1.85, 2.95, "accent", mullions=1)
    triple(B, north[0], north[1], tx(2.75), w=1.45, h0=2.05, h1=2.88, shutters=True)
    # --- south elevation ---
    south = ([MX0, -Y], [MX1, -Y])
    def sx(x): return (x - MX0) / (MX1 - MX0)
    triple(B, south[0], south[1], sx(-3.95))
    B.door(south[0], south[1], sx(-1.15), w=0.98, h0=FOUND, h1=2.85, transom=False)
    B.hip(-2.05, -0.25, -Y - 0.95, -Y + 0.25, 3.12, 3.62, 0.45, over=0.10)  # hood
    for dx in (-1.85, -0.45):
        B.box("trim", dx - .06, dx + .06, -Y - .82, -Y - .55, 2.72, 3.12)
    B.steps(south[0], south[1], sx(-1.15), w=1.15, top=FOUND, n=4)
    B.rect(south[0], south[1], sx(1.55), 0.92, 1.55, 3.15, "accent", mullions=0)
    for s in (-1, 1):
        B.poly(south[0], south[1], sx(1.55 + s * 0.66), 0.34,
               [(-.5, 1.55), (.5, 1.55), (.5, 3.15), (-.5, 3.15)], "accent", 0.06)
    # --- east enclosed porch ---
    EX0, EX1 = MX1, X1 - 0.1
    B.box("roof", EX0, EX1, -Y + .15, Y - .15, 0, 0.62)          # raised conc. wall
    B.box("wall", EX0, EX1, -Y + .15, Y - .15, 0.62, 1.62)       # half-wall
    B.box("wall", EX0, EX1, Y - .32, Y - .15, 1.62, 3.05)        # north blank upper
    B.roof_quad("roof", ([EX1 + .25, -Y], 2.88), ([EX1 + .25, Y], 2.88),
                ([EX0 - .2, Y], 3.80), ([EX0 - .2, -Y], 3.80))   # shed roof
    east = ([EX1, -Y + .15], [EX1, Y - .15])
    for i in range(8):  # 8 ribbon windows east (2 later altered, kept rhythm)
        cy = -3.05 + i * 0.87
        if i in (3, 6): continue  # east doors interrupt rhythm
        B.rect(east[0], east[1], (cy + Y - .15) / (2 * Y - .3), 0.68,
               1.68, 2.68, "accent", mullions=0)
    B.door(east[0], east[1], ( -0.45 + Y - .15) / (2 * Y - .3), w=0.92,
           h0=0.62, h1=2.72, transom=False)
    B.steps(east[0], east[1], (-0.45 + Y - .15) / (2 * Y - .3), w=1.1, top=0.62, n=4)
    B.door(east[0], east[1], (3.05 + Y - .15) / (2 * Y - .3), w=0.92,
           h0=0.05, h1=2.30, transom=False)
    sp = ([EX0, -Y + .15], [EX1, -Y + .15])
    for i in range(3):
        B.rect(sp[0], sp[1], 0.22 + i * 0.28, 0.68, 1.68, 2.68, "accent", mullions=0)
    return B

def main():
    result = write_model(REF, "Shore, Thomas and Beulah, House", GERS, build(),
                         [0.92, 0.90, 0.84, 1], [0.30, 0.29, 0.27, 1],
                         [0.13, 0.15, 0.14, 1], EAVE, RIDGE + 0.85, NOTE,
                         texture="clapboard")
    out = {"ref": REF, "name": "Shore, Thomas and Beulah, House", "manual": True,
           "method": "manual-bespoke", "script": f"models/montana/custer/03001299/sculpt.py",
           "model": f"public/models/montana/{REF}.gltf",
           "bytes": result["bytes"], "triangles": result["triangles"],
           "eaveHeightM": EAVE, "totalHeightM": RIDGE + 0.85, "heightNote": NOTE,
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
               "script": f"models/montana/custer/03001299/sculpt.py"},
           "provenanceNote": "Manual bespoke model from NRHP nomination Section 7 + Photos PDF viewed, render-vs-photo review loop; footprint mismatch flagged, model in documented orientation with transposed footprint dimensions, NOT rooted in matched polygon as oriented. No generic generator, no photo textures. Coordinator merges manifest/by-GERS; GitHub later model+metadata/text only, no images."}
    p = ROOT / f"public/data/nrhp-enrich/manual-review/{REF}-result.json"
    p.write_text(json.dumps(out, indent=1))
    print(REF, result["bytes"], result["triangles"])

if __name__ == "__main__":
    main()
