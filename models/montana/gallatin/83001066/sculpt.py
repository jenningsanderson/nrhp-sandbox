#!/usr/bin/env python3
"""MANUAL bespoke: Ketterer, Emil, House (83001066), Bozeman, 1900-03.
Read S7 + Photos pp.1,3,5 (captions 2,4,6: front looking NW, east
elevation looking west). Evidence: 2.5-storey, central near-square block,
projections east (front, gabled, oculus) and north; brick veneer American
bond on random-coursed cut stone foundation; 18in dentilled wooden frieze
at eave; hipped asphalt roof, 3 gable dormers (fluted pilasters, paired/
tripled casements, scalloped shingling); cream-white trim; open porch
Doric columns wraps SE corner, low pediment + open-railed 2nd-storey
balcony at main (east) entrance, second balcony south facade, brackets
north; shed lattice porch south side; large 1/1 double-hung windows,
large fixed stained-glass window east front; west elevation plain.
Photo shows 2 chimneys although text says built without hearth fireplaces.
FOOTPRINT FLAG (MAJOR): Overture/OSM polygon 13.8x34.4m is >2x house depth
N-S - merged with neighbouring Ketterer commercial building north along
Grand Ave. House sculpted ~14x13m in southern portion (35 N Grand, just
north of Main), northern footprint left empty; placement inferred, flagged.
Heights by photo proportion (eave 7.0, ridge 10.0, chimney 10.6);
manifest area-default 5.0/8.2 rejected as too low for 2.5 storeys.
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
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'362855c2-af1a-4924-8817-c06fd9371d3f','version':1,
  'outline':[[-111.0403625,45.6798712],[-111.0401883,45.6798703],[-111.0401848,45.6801807],[-111.040359,45.6801816],[-111.0403625,45.6798712]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "83001066", "362855c2-af1a-4924-8817-c06fd9371d3f"
EAVE = 7.0
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = (-1.0, -8.4)  # house centre (footprint centroid is in merged block)
    # main block x[-6.2,4.4] y[-15.4,-1.4]; east gable projection x[4.4,6.3] y[-5.6,-1.4]
    faces = {"east": ([4.4,-15.4],[4.4,-5.6]), "south": ([4.4,-15.4],[-6.2,-15.4]),
             "west": ([-6.2,-15.4],[-6.2,-1.4]), "north": ([-6.2,-1.4],[4.4,-1.4]),
             "projE": ([6.3,-5.6],[6.3,-1.4]), "projS": ([4.4,-5.6],[6.3,-5.6]),
             "projN": ([6.3,-1.4],[4.4,-1.4])}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 0.7, "trim", 0.08)          # cut stone foundation
        B.strip(seg[0], seg[1], 6.5, EAVE, "trim", 0.14)       # dentilled frieze band
        B.strip(seg[0], seg[1], 6.32, 6.5, "trim", 0.07)
    # dentils on east + south frieze
    for name in ("east","south","projE"):
        a, bb = faces[name]; L = abs(bb[0]-a[0]) + abs(bb[1]-a[1]); n = int(L/0.6)
        for i in range(n):
            B.rect(a, bb, (i+0.5)/n, 0.16, 6.58, 6.92, mat="trim", trim=False, mullions=0)
    # roofs: main hip + east gable projection (ridge E-W, oculus gable end)
    B.hip(-6.2, 4.4, -15.4, -1.4, EAVE, 10.0, 3.4, over=0.35)
    B.gable(4.2, 6.3, -5.6, -1.4, EAVE, 9.1, axis="x", over=0.3, gable_mat="wall")
    # scalloped-shingle gable triangle overlay + oculus (photo p.3)
    g.triangle("accent", P([6.36,-5.5],7.05), P([6.36,-1.5],7.05), P([6.36,-3.5],9.0))
    B.disc(faces["projE"][0], faces["projE"][1], 0.5, 0.85, 8.15, "accent", 0.1, ring=True)
    # dormers: east slope, south slope, north slope (3 per text)
    def dormer(cx, cy, facing):
        # facing: 'E','S','N' - box cheeks + gable cap + paired casements
        if facing == "E":
            B.box("trim", cx-0.9, cx+0.55, cy-1.25, cy+1.25, 7.45, 9.2)
            B.gable(cx-0.95, cx+0.6, cy-1.35, cy+1.35, 9.2, 9.95, axis="x", over=0.12, gable_mat="trim")
            seg = ([cx+0.55, cy-1.25], [cx+0.55, cy+1.25])
        elif facing == "S":
            B.box("trim", cx-1.25, cx+1.25, cy-0.55, cy+0.9, 7.45, 9.2)
            B.gable(cx-1.35, cx+1.35, cy-0.6, cy+0.95, 9.2, 9.95, axis="y", over=0.12, gable_mat="trim")
            seg = ([cx+1.25, cy-0.55], [cx-1.25, cy-0.55])
        else:
            B.box("trim", cx-1.25, cx+1.25, cy-0.9, cy+0.55, 7.45, 9.2)
            B.gable(cx-1.35, cx+1.35, cy-0.95, cy+0.6, 9.2, 9.95, axis="y", over=0.12, gable_mat="trim")
            seg = ([cx-1.25, cy+0.55], [cx+1.25, cy+0.55])
        for t in (0.32, 0.68):
            B.rect(seg[0], seg[1], t, 0.7, 7.8, 9.05, mullions=0)
        for t in (0.06, 0.94):  # fluted pilasters
            B.rect(seg[0], seg[1], t, 0.16, 7.6, 9.0, mat="trim", trim=False, mullions=0)
    dormer(2.6, -10.6, "E"); dormer(-1.0, -13.6, "S"); dormer(-1.0, -3.2, "N")
    # chimneys (photo p.1/p.3, despite no-hearth text)
    B.chimney(-3.4, -6.0, 8.6, 10.6, 0.75); B.chimney(-4.6, -12.2, 8.2, 10.3, 0.7)
    # windows helper: tall 1/1
    def win(seg, t, upper=True):
        h0, h1 = (4.25, 6.25) if upper else (1.35, 3.55)
        B.rect(seg[0], seg[1], t, 0.95, h0, h1, mullions=0)
    e = faces["east"]  # y -15.4..-5.6, entrance y=-8.4 (t=0.714)
    B.door(e[0], e[1], 0.714, w=1.15, h0=0.95, h1=3.35, transom=True)
    for t in (0.18, 0.42):
        win(e, t, False); win(e, t, True)
    B.door(e[0], e[1], 0.714, w=0.95, h0=3.95, h1=6.15, transom=False)  # balcony door
    pe = faces["projE"]
    for t in (0.32, 0.68): win(pe, t, True)
    B.rect(pe[0], pe[1], 0.5, 1.7, 1.25, 3.5, mullions=0)  # stained-glass fixed window
    B.rect(pe[0], pe[1], 0.5, 1.7, 3.05, 3.5, mat="trim", trim=False, mullions=1)
    s = faces["south"]  # x 4.4..-6.2
    for t in (0.22, 0.5, 0.78): win(s, t, True)
    for t in (0.35, 0.68): win(s, t, False)
    n = faces["north"]
    for t in (0.25, 0.55, 0.85): win(n, t, True); win(n, t, False)
    w = faces["west"]  # plain regular (text)
    for t in (0.25, 0.5, 0.75): win(w, t, True); win(w, t, False)
    win(faces["projS"], 0.5, True); win(faces["projN"], 0.5, True)
    # SE wrap porch: east slab + south slab, Doric columns, railings
    B.box("roof", 4.4, 6.55, -15.4, -5.6, 3.72, 3.92)
    B.box("roof", -1.5, 6.55, -17.05, -15.4, 3.72, 3.92)
    B.box("trim", 6.42, 6.58, -15.4, -5.6, 3.5, 3.74); B.box("trim", -1.5, 6.55, -17.1, -16.94, 3.5, 3.74)
    B.box("trim", 4.4, 6.55, -15.4, -5.6, 0.55, 0.85)   # porch deck east
    B.box("trim", -1.5, 6.55, -17.05, -15.4, 0.55, 0.85)
    for y in (-15.1, -12.6, -10.1, -7.6, -5.9):
        B.column(6.3, y, 0.85, 3.72, 0.13)
    for x in (-1.2, 1.3, 3.8):
        B.column(x, -16.8, 0.85, 3.72, 0.13)
    # porch railings (open-railed, photo): top rail + baluster hints
    B.box("trim", 6.22, 6.38, -15.2, -9.6, 1.55, 1.68); B.box("trim", 6.22, 6.38, -7.2, -5.8, 1.55, 1.68)
    B.box("trim", -1.4, 6.3, -16.88, -16.72, 1.55, 1.68)
    for i in range(14):
        B.box("trim", 6.26, 6.34, -15.1+i*0.4, -15.0+i*0.4, 0.9, 1.55)
    # low pediment over entrance on porch roof edge (east, y=-8.4)
    g.triangle("trim", P([6.58,-10.0],3.92), P([6.58,-6.8],3.92), P([6.58,-8.4],4.55))
    B.box("roof", 5.2, 6.55, -10.0, -6.8, 3.92, 4.02)
    B.steps(e[0], e[1], 0.714, w=1.9, top=0.85, n=4)
    # balconies: entrance (above porch) + south facade; brackets north
    def balcony(cx, cy, along_y):
        if along_y:
            B.box("trim", cx, cx+1.5, cy-1.5, cy+1.5, 3.92, 4.08)
            B.box("trim", cx+1.38, cx+1.5, cy-1.5, cy+1.5, 4.95, 5.08)
            for i in range(13):
                B.box("trim", cx+1.4, cx+1.48, cy-1.42+i*0.24, cy-1.34+i*0.24, 4.1, 4.95)
            for dy in (-1.5, 1.5):
                B.column(cx+1.44, cy+dy, 4.08, 5.25, 0.07)
        else:
            B.box("trim", cx-1.5, cx+1.5, cy-1.5, cy, 3.92, 4.08)
            B.box("trim", cx-1.5, cx+1.5, cy-1.5, cy-1.38, 4.95, 5.08)
            for i in range(13):
                B.box("trim", cx-1.42+i*0.24, cx-1.34+i*0.24, cy-1.48, cy-1.4, 4.1, 4.95)
            for dx in (-1.5, 1.5):
                B.column(cx+dx, cy-1.44, 4.08, 5.25, 0.07)
    balcony(4.4, -8.4, True); balcony(1.2, -15.4, False)
    for dx in (-0.9, 0.9):  # north balcony support brackets only (text)
        B.box("trim", -1.0+dx-0.09, -1.0+dx+0.09, -1.4, -0.55, 3.45, 3.85)
    # small shed lattice porch, south side west end
    B.box("roof", -5.9, -3.4, -16.9, -15.4, 2.95, 3.12)
    for x in (-5.7, -4.65, -3.6):
        B.column(x, -16.7, 0.4, 2.95, 0.08, square=True)
    B.box("trim", -5.85, -3.45, -16.85, -16.75, 0.4, 2.9)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Ketterer, Emil, House", GERS, B,
      [0.43,0.27,0.21,1], [0.32,0.29,0.27,1], [0.16,0.20,0.24,1], EAVE, 10.6,
      "Manual bespoke from S7+Photos pp.1,3,5 viewed. Brick veneer 2.5-storey, hip roof, east gable projection with oculus + stained glass, 3 dormers, dentilled frieze, SE wrap porch Doric columns, entrance+south balconies, 2 chimneys (photo). Eave 7.0/ridge 10.0/chimney 10.6 by photo proportion; area-default heights rejected. MAJOR footprint mismatch: 13.8x34.4m polygon merged with commercial block north; house in southern portion, placement inferred. No generator, no photo textures.",
      texture="brick")
