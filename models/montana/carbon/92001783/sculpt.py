#!/usr/bin/env python3
"""MANUAL bespoke model: Suydam, Hester E., Boarding House (92001783), Fromberg.

Hand-sculpted from nomination Section 7 + Photos PDF pp.1,3,5 viewed
(cache-first, no NPS fetch), NOT the generic generator. No photo textures.
Evidence: 1907 two-story hip-roofed block, narrow clapboard (white in
photos), concrete foundation, wide boxed eaves, gable-roofed WALL dormers
with scalloped-shingle gable ends and diamond sash over single light
(front dormer a pair; east photo p.3 shows TWO east dormers, contra the
text's simplified 'two smaller dormers on east and west' -- photo wins,
west mirrored and labeled inference), full-width south front porch
enclosed with clapboard + bands of fixed windows, hip porch roof with
gabled peak at center, multi-light door under gable, paneled east door
near north end, windows 1/1 and noticeably absent main level east wall,
1.5-story gabled north wing (drop siding, window in gable), shed-roofed
enclosed porch inset along east wall of wing with paneled door east.
Footprint (ML, 13.5x15.7m): main block south, wing offset west at north,
notch NE = yard/inset shed porch. Overture height 4.53m is eave-ish ML
value; 2-story eave set 6.0m, hip ridge 8.3m by photo proportion.
Plan: x=east, y=north, footprint centroid origin; glTF [x,h,-y].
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
 {'gersId':'a3f2ddab-8b07-417c-9649-4c4462e89423','version':4,
  'outline':[[-108.9094391,45.3921096],[-108.9094847,45.3921094],[-108.9094852,45.392161],[-108.9096112,45.3921605],[-108.90961,45.3920192],[-108.9094383,45.39202],[-108.9094391,45.3921096]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import footprint, plain_texture, P
from manual_common import Builder

ROOT = _REPO
REF, GERS = "92001783", "a3f2ddab-8b07-417c-9649-4c4462e89423"
EAVE, RIDGE = 6.0, 8.3

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    # volumes from footprint: main x[-6.2,7.3] y[-5.0,2.7]; porch y[-7.3,-5.0];
    # north wing x[-6.2,3.6] y[2.7,8.35]; shed porch x[3.6,5.9] y[3.4,8.35]
    def box_walls(x0, x1, y0, y1, h0, h1, mat="wall"):
        ref = [(x0 + x1) / 2, (y0 + y1) / 2]
        for a, b in [([x0, y0], [x1, y0]), ([x1, y0], [x1, y1]),
                     ([x1, y1], [x0, y1]), ([x0, y1], [x0, y0])]:
            B.wall(a, b, h1, mat, h0, 0.0, ref)
        return ref
    def hip(x0, x1, y0, y1, eave, top, inset, over=0.45):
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
    def diamond_win(a, b, t, w, h0, h1, ref):
        """Dormer window: diamond sash over single light (text+photo)."""
        B.window(a, b, t, w, h0, h1, ref=ref)
        mid = h0 + (h1 - h0) * 0.72
        B.poly_on_face(a, b, t, w * 0.62,
                       [(0, mid + (h1 - mid) * 0.8), (0.5, mid), (0, mid - (h1 - mid) * 0.8),
                        (-0.5, mid)], "trim", 0.095, ref)
        B.poly_on_face(a, b, t, w * 0.44,
                       [(0, mid + (h1 - mid) * 0.58), (0.5, mid), (0, mid - (h1 - mid) * 0.58),
                        (-0.5, mid)], "accent", 0.105, ref)
    def dormer(face, t, pair=False):
        """Gable wall dormer breaking the eave on face (a,b,ref)."""
        a, b, ref = face
        n, L = B.outward(a, b, ref)
        d = [(b[0] - a[0]) / L, (b[1] - a[1]) / L]
        cx = a[0] + (b[0] - a[0]) * t; cy = a[1] + (b[1] - a[1]) * t
        w = 2.3 if pair else 1.35
        # cheeks + front wall proud of main wall, from below eave to gable
        front_a = [cx - d[0] * w / 2 + n[0] * 0.32, cy - d[1] * w / 2 + n[1] * 0.32]
        front_b = [cx + d[0] * w / 2 + n[0] * 0.32, cy + d[1] * w / 2 + n[1] * 0.32]
        back_a = [cx - d[0] * w / 2 - n[0] * 1.5, cy - d[1] * w / 2 - n[1] * 1.5]
        back_b = [cx + d[0] * w / 2 - n[0] * 1.5, cy + d[1] * w / 2 - n[1] * 1.5]
        inner = [cx - n[0] * 0.5, cy - n[1] * 0.5]
        B.wall(front_a, front_b, 7.05, "wall", 4.55, 0.0, inner)
        B.wall(back_a, front_a, 7.05, "wall", 4.9, 0.0, [cx, cy])
        B.wall(front_b, back_b, 7.05, "wall", 4.9, 0.0, [cx, cy])
        # scalloped-shingle gable triangle (trim tone) + gable roof slopes
        apex_f = [cx + n[0] * 0.42, cy + n[1] * 0.42]
        apex_b = [cx - n[0] * 1.6, cy - n[1] * 1.6]
        g.triangle("trim", P(front_a, 7.05), P(front_b, 7.05), P(apex_f, 7.85))
        g.quad("roof", P(front_a, 7.05), P(apex_f, 7.85), P(apex_b, 7.85), P(back_a, 6.9), u=2, v=1)
        g.quad("roof", P(apex_f, 7.85), P(front_b, 7.05), P(back_b, 6.9), P(apex_b, 7.85), u=2, v=1)
        if pair:
            for s in (-0.25, 0.25):
                diamond_win(front_a, front_b, 0.5 + s, 0.78, 5.15, 6.85, inner)
        else:
            diamond_win(front_a, front_b, 0.5, 0.82, 5.15, 6.85, inner)

    # --- main block: concrete foundation, clapboard, boxed eave, hip roof
    box_walls(-6.2, 7.3, -5.0, 2.7, 0, 0.55, "roof")
    refM = box_walls(-6.2, 7.3, -5.0, 2.7, 0.55, EAVE)
    for a, b in [([-6.2, -5.0], [7.3, -5.0]), ([7.3, -5.0], [7.3, 2.7]),
                 ([7.3, 2.7], [-6.2, 2.7]), ([-6.2, 2.7], [-6.2, -5.0])]:
        B.strip(a, b, EAVE - 0.28, EAVE, "trim", 0.14, refM)  # boxed eave/frieze
    hip(-6.2, 7.3, -5.0, 2.7, EAVE, RIDGE, inset=3.4)
    g.box("roof", [-3.4, RIDGE + 0.55, 1.15], [0.62, 1.7, 0.62])  # chimney W of ridge
    g.box("trim", [-3.4, RIDGE + 1.42, 1.15], [0.78, 0.14, 0.78])

    south = ([-6.2, -5.0], [7.3, -5.0], refM)
    east = ([7.3, -5.0], [7.3, 2.7], refM)
    west = ([-6.2, 2.7], [-6.2, -5.0], refM)
    dormer(south, 0.5, pair=True)                 # prominent front dormer
    dormer(east, 0.30); dormer(east, 0.72)        # two east (photo p.3)
    dormer(west, 0.30); dormer(west, 0.72)        # west mirrored (inference)
    # main windows: south upper 4 (ground behind porch), west 2+2 inferred,
    # east main level blank per text; paneled east door near north end
    for t in (0.16, 0.84):  # flanking front dormer (photo p.1, hedge-obscured)
        B.window(south[0], south[1], t, 0.95, 3.7, 5.5, ref=refM)
    for t in (0.32, 0.68):  # west upper = dormer windows only, as east p.3
        B.window(west[0], west[1], t, 0.95, 1.15, 2.95, ref=refM)
    B.door(east[0], east[1], 0.88, w=0.95, h0=0.35, h1=2.5, ref=refM)
    B.steps(east[0], east[1], 0.88, w=1.3, top=0.35, nsteps=2, ref=refM)

    # --- enclosed full-width south porch: clapboard + bands of fixed windows
    box_walls(-6.2, 7.3, -7.3, -5.0, 0, 0.4, "roof")
    refP = box_walls(-6.2, 7.3, -7.3, -5.0, 0.4, 2.85)
    hip(-6.2, 7.3, -7.3, -5.0, 2.85, 3.45, inset=1.15, over=0.3)
    # center gabled peak over door
    g.triangle("trim", P([-0.85, -7.62], 2.85), P([1.95, -7.62], 2.85), P([0.55, -7.62], 3.72))
    g.quad("roof", P([-0.85, -7.62], 2.85), P([0.55, -7.62], 3.72), P([0.55, -5.2], 3.72), P([-0.85, -5.2], 3.1), u=2, v=1)
    g.quad("roof", P([0.55, -7.62], 3.72), P([1.95, -7.62], 2.85), P([1.95, -5.2], 3.1), P([0.55, -5.2], 3.72), u=2, v=1)
    ps = ([-6.2, -7.3], [7.3, -7.3])
    for t in (0.10, 0.24, 0.38, 0.68, 0.82, 0.94):  # fixed-window bands
        B.window(ps[0], ps[1], t, 1.55, 0.95, 2.55, mullions=2, ref=refP)
    B.door(ps[0], ps[1], 0.54, w=1.0, h0=0.3, h1=2.45, ref=refP)  # multi-light door
    for a, b in [([7.3, -7.3], [7.3, -5.0]), ([-6.2, -5.0], [-6.2, -7.3])]:
        B.window(a, b, 0.5, 1.7, 0.95, 2.55, mullions=2, ref=refP)  # end glass (p.3)
    B.steps(ps[0], ps[1], 0.54, w=1.5, top=0.3, nsteps=2, ref=refP)

    # --- 1.5-story gabled north wing (ridge N-S), drop siding
    box_walls(-6.2, 3.6, 2.7, 8.35, 0, 0.45, "roof")
    refW = box_walls(-6.2, 3.6, 2.7, 8.35, 0.45, 3.3)
    # gable roof: eaves E/W at 3.55, ridge x=-1.3 at 6.1, gables N/S
    g.quad("roof", P([3.95, 2.45], 3.3), P([3.95, 8.6], 3.3), P([-1.3, 8.6], 5.6), P([-1.3, 2.45], 5.6), u=4, v=2)
    g.quad("roof", P([-6.55, 8.6], 3.3), P([-6.55, 2.45], 3.3), P([-1.3, 2.45], 5.6), P([-1.3, 8.6], 5.6), u=4, v=2)
    g.triangle("wall", P([-6.2, 8.35], 3.3), P([3.6, 8.35], 3.3), P([-1.3, 8.35], 5.6))
    g.triangle("wall", P([3.6, 2.7], 3.3), P([-6.2, 2.7], 3.3), P([-1.3, 2.7], 5.6))
    B.window([-6.2, 8.35], [3.6, 8.35], 0.5, 0.9, 3.65, 4.95, ref=refW)  # gable window p.5
    B.window([-6.2, 8.35], [3.6, 8.35], 0.30, 0.95, 1.1, 2.7, ref=refW)
    for t in (0.3, 0.65):
        B.window([-6.2, 8.35], [-6.2, 2.7], t, 0.95, 1.1, 2.7, ref=refW)
    B.window([3.6, 2.7], [3.6, 8.35], 0.22, 0.9, 1.1, 2.6, ref=refW)

    # --- enclosed shed porch inset along east wall of wing
    refS = box_walls(3.6, 5.9, 3.4, 8.35, 0, 2.55)
    g.quad("roof", P([3.45, 3.25], 2.95), P([3.45, 8.5], 2.95), P([6.1, 8.5], 2.5), P([6.1, 3.25], 2.5), u=3, v=1)
    B.door([5.9, 3.4], [5.9, 8.35], 0.55, w=0.9, h0=0.25, h1=2.3, ref=refS)
    B.window([3.6, 8.35], [5.9, 8.35], 0.5, 1.5, 1.25, 2.15, mullions=1, ref=refS)  # p.5 horiz.
    return B

def main():
    B = build()
    bm.facade_texture = plain_texture("clapboard")
    bm.OUT = ROOT / "public/models/montana"
    model = {"slug": REF, "name": "Suydam, Hester E., Boarding House",
             "nrhpRef": REF, "buildingId": GERS, "photoTitle": "",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1,
             "wallColor": [0.92, 0.90, 0.84, 1],   # white clapboard (photos)
             "roofColor": [0.30, 0.29, 0.28, 1],   # asphalt shingle/foundation
             "accentColor": [0.16, 0.19, 0.22, 1],
             "eaveHeightM": EAVE, "totalHeightM": RIDGE + 1.5,
             "heightNote": "Manual model from nomination S7+photos pp.1,3,5; eave 6.0m/ridge 8.3m by photo proportion (Overture ML height 4.53m kept only as footprint source)."}
    print(bm.write_gltf(model, B.g, b""))

if __name__ == "__main__":
    main()
