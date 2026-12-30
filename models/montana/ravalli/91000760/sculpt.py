#!/usr/bin/env python3
"""MANUAL bespoke: Morr, Philip and Ella, House (91000760), Stevensville, c.1900.
Read nomination Section 7 + Photos PDF pp.1,3 viewed (captions pp.2,4:
p.1 west elevation, p.3 west+south elevations), cache-first, no NPS fetch.
Evidence: single-story vernacular pyramidal cottage, simple square mass,
steep pyramidal roof, narrow clapboard, cornerboards, cornice band,
central brick chimney, concrete foundation, 1-over-1 double-hung sash,
symmetrical west facade (centered glazed door, window each side),
hipped-roof front porch across front on wooden posts with solid
balustrade and latticework under porch, south elevation two symmetrical
windows, north windows irregular, east rear symmetrical with hipped-roof
porch across building enclosed early, small fixed window each side of
rear porch, center rear door. Photo p.1: solid porch railing panels,
lattice skirt, square posts, center steps, light siding, dark shingles.
FOOTPRINT FLAG: Overture polygon is 17.5 x 8.4 m rectangle (E-W long);
square mass (~8.4 m) + west porch + east enclosed porch account for
~12.8 m. The extra ~4.7 m E-W likely merges the contributing rear shed /
lot depth into one ML rectangle. Model is centered in the polygon and
does NOT stretch the cottage to fill it. Heights: Overture ML 4.66 m is
neither eave nor peak for this form; eave 3.5 m / pyramid peak 6.0 m /
chimney 7.0 m by photo proportion against door height, flagged.
Plan: x=east, y=north, footprint centroid origin; glTF [x,h,-y].
No generic generator, no photo textures.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
sys.path.insert(0, str((_REPO / 'pipeline')))
import build_nrhp_models as bm
import footprints
FOOTPRINTS=[
 {'gersId':'21aa64e9-eb9e-49cb-9765-7c0fb1ea19a0','version':2,
  'outline':[[-114.0947262,46.5065204],[-114.094725,46.5065961],[-114.0949529,46.5065978],[-114.0949541,46.5065222],[-114.0947262,46.5065204]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import plain_texture, P
from manual_common import Builder, footprint

ROOT = _REPO
REF, GERS = "91000760", "21aa64e9-eb9e-49cb-9765-7c0fb1ea19a0"
EAVE, PEAK = 3.5, 6.0

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g

    def box_walls(x0, x1, y0, y1, h0, h1, mat="wall"):
        ref = [(x0 + x1) / 2, (y0 + y1) / 2]
        for a, b in [([x0, y0], [x1, y0]), ([x1, y0], [x1, y1]),
                     ([x1, y1], [x0, y1]), ([x0, y1], [x0, y0])]:
            B.wall(a, b, h1, mat, h0, 0.0, ref)
        return ref

    def hip(x0, x1, y0, y1, eave, top, inset, over=0.4):
        x0 -= over; x1 += over; y0 -= over; y1 += over
        if (x1 - x0) >= (y1 - y0):
            ry = (y0 + y1) / 2; rx0, rx1 = x0 + inset, x1 - inset
            quads = [([x0, y0], [x1, y0], [rx1, ry], [rx0, ry]),
                     ([x1, y1], [x0, y1], [rx0, ry], [rx1, ry])]
            tris = [([x1, y0], [x1, y1], [rx1, ry]), ([x0, y1], [x0, y0], [rx0, ry])]
        else:
            rx = (x0 + x1) / 2; ry0, ry1 = y0 + inset, y1 - inset
            quads = [([x1, y0], [x1, y1], [rx, ry1], [rx, ry0]),
                     ([x0, y1], [x0, y0], [rx, ry0], [rx, ry1])]
            tris = [([x0, y1], [x1, y1], [rx, ry1]), ([x1, y0], [x0, y0], [rx, ry0])]
        for a, b, c, d in quads:
            g.quad("roof", P(a, eave), P(b, eave), P(c, top), P(d, top), u=4, v=2)
        for a, b, c in tris:
            g.triangle("roof", P(a, eave), P(b, eave), P(c, top))

    # --- square main mass: concrete foundation, clapboard, cornice band
    box_walls(-4.2, 4.2, -4.2, 4.2, 0, 0.45, "roof")          # concrete foundation
    refM = box_walls(-4.2, 4.2, -4.2, 4.2, 0.45, EAVE)
    faces = {"west": ([-4.2, 4.2], [-4.2, -4.2]), "east": ([4.2, -4.2], [4.2, 4.2]),
             "south": ([-4.2, -4.2], [4.2, -4.2]), "north": ([4.2, 4.2], [-4.2, 4.2])}
    for a, b in faces.values():
        B.strip(a, b, EAVE - 0.3, EAVE, "trim", 0.13, refM)   # cornice band
        for t in (0.015, 0.985):                               # cornerboards
            B.rect(a, b, t, 0.24, 0.45, EAVE - 0.3, "trim", 0.06, refM)
    # steep pyramidal roof (inset = half width -> true pyramid apex)
    hip(-4.2, 4.2, -4.2, 4.2, EAVE, PEAK, inset=4.55, over=0.45)
    # central brick chimney through apex (roof-mat = dark brick tone)
    g.box("roof", [0, PEAK + 0.18, 0], [0.58, 1.25, 0.58])
    g.box("trim", [0, PEAK + 0.82, 0], [0.74, 0.14, 0.74])

    def sash(a, b, t, ref=refM, w=0.95, h0=1.02, h1=2.62):
        B.window(a, b, t, w, h0, h1, ref=ref)
        B.rect(a, b, t, w, (h0 + h1) / 2 - 0.035, (h0 + h1) / 2 + 0.035,
               "trim", 0.09, ref)                              # 1-over-1 meeting rail

    w, s, n = faces["west"], faces["south"], faces["north"]
    # west facade: centered glazed door, window each side (behind porch)
    B.door(w[0], w[1], 0.5, w=1.0, h0=0.5, h1=2.6, ref=refM)
    sash(w[0], w[1], 0.22); sash(w[0], w[1], 0.78)
    sash(s[0], s[1], 0.3); sash(s[0], s[1], 0.7)               # south: two symmetrical
    sash(n[0], n[1], 0.32); sash(n[0], n[1], 0.62)             # north: irregular

    # --- west front porch: hipped roof, square posts, solid balustrade, lattice
    box_walls(-6.4, -4.2, -4.2, 4.2, 0, 0.42, "roof")          # porch floor/foundation
    # solid balustrade panels (front with center opening, both sides)
    for a, b in [([-6.4, 4.2], [-6.4, 0.75]), ([-6.4, -0.75], [-6.4, -4.2]),
                 ([-6.4, -4.2], [-4.2, -4.2]), ([-4.2, 4.2], [-6.4, 4.2])]:
        B.wall(a, b, 1.12, "wall", 0.42, 0.0, [-5.3, 0])
        B.strip(a, b, 1.12, 1.2, "trim", 0.07, [-5.3, 0])      # balustrade cap
        B.strip(a, b, 0.08, 0.4, "trim", 0.04, [-5.3, 0])      # lattice skirt (light, photo p.1)
    for a, b in [([-6.4, 4.2], [-6.4, 0.75]), ([-6.4, -0.75], [-6.4, -4.2])]:
        B.strip(a, b, 0.55, 1.05, "trim", 0.06, [-5.3, 0])      # solid balustrade panels (photo)
    for y in (-4.05, -0.85, 0.85, 4.05):                       # square wooden posts
        g.box("trim", [-6.32, 1.95, -y], [0.16, 1.55, 0.16])
    for x in (-5.3,):
        for y in (-4.05, 4.05):
            g.box("trim", [x, 1.95, -y], [0.16, 1.55, 0.16])
    hip(-6.4, -4.05, -4.2, 4.2, 2.88, 3.5, inset=1.05, over=0.35)  # hipped porch roof
    B.steps([-6.4, 4.2], [-6.4, -4.2], 0.5, w=1.5, top=0.42, nsteps=3, ref=[-5.3, 0])

    # --- east rear enclosed porch: hipped roof, center door, fixed window each side
    box_walls(4.2, 6.2, -4.2, 4.2, 0, 0.42, "roof")
    refE = box_walls(4.2, 6.2, -4.2, 4.2, 0.42, 2.55)
    hip(4.05, 6.2, -4.2, 4.2, 2.55, 3.25, inset=1.0, over=0.32)
    e = ([6.2, -4.2], [6.2, 4.2])
    B.door(e[0], e[1], 0.5, w=0.95, h0=0.45, h1=2.45, ref=refE)
    for t in (0.2, 0.8):                                       # small fixed single-pane
        B.window(e[0], e[1], t, 0.7, 1.35, 2.15, ref=refE)
    for a, b in [([4.2, -4.2], [6.2, -4.2]), ([6.2, 4.2], [4.2, 4.2])]:
        B.window(a, b, 0.5, 0.85, 1.2, 2.2, ref=refE)
    B.steps(e[0], e[1], 0.5, w=1.4, top=0.45, nsteps=3, ref=refE)
    return B

def main():
    B = build()
    bm.facade_texture = plain_texture("clapboard")
    bm.OUT = ROOT / "public/models/montana"
    model = {"slug": REF, "name": "Morr, Philip and Ella, House",
             "nrhpRef": REF, "buildingId": GERS, "photoTitle": "",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1,
             "wallColor": [0.90, 0.88, 0.82, 1],
             "roofColor": [0.32, 0.30, 0.29, 1],
             "accentColor": [0.16, 0.19, 0.22, 1],
             "eaveHeightM": EAVE, "totalHeightM": PEAK + 0.89,
             "heightNote": "Manual bespoke from S7+Photos pp.1,3. Square pyramidal cottage eave 3.5m peak 6.0m chimney 6.89m by photo proportion; Overture ML 4.66m rejected (neither eave nor peak). Footprint 17.5x8.4m over-long E-W vs ~12.8m house+porches, likely merges rear shed; model centered, not stretched (flagged). No generator, no photo textures."}
    print(bm.write_gltf(model, B.g, b""))

if __name__ == "__main__":
    main()
