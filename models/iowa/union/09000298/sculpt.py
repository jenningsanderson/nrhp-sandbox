#!/usr/bin/env python3
"""Iowana Hotel, 203 W. Montgomery St. Creston (09000298).
Evidence: 1919-20 six-storey brick Commercial Style hotel, main block 80x66 ft, two-storey 40x66 ft annex west, first floor entire property, upper floors set back at rear in L plan with NW light court, flat roof brick parapets cast-stone coping; south primary facade (Montgomery) and east secondary (Maple), base/body/cap: first-floor elliptical-arched openings (four south flanking centre entrance, four east, two annex south) with cast-stone medallions between, body nine bays south/eight east, second floor cast-stone sills/flat arches/keystones, floors 3-5 plain 1-over-1, sixth smaller brick-framed windows between stucco panels in modified entablature, cast-stone cornice only projection, centre entrance cast-stone surround + copper marquee on tension rods, plain north/west walls. Photos PDF is a 1-page not-digitized placeholder; form/figures in Text PDF used, labelled.
Match: Top candidate 9ce6c552 kept (point-in-footprint, score 90, L-shaped 353 m2 east/main fragment with NW notch matching light court) but it is one of several: west annex/main-west is separate footprint 03a6a95b and 31caa66a is a 1950 m2 whole-block merge. Model extends west over annex footprint area and caps depth to nomination; GERS anchor is east fragment vertex-mean, unverified.
u east, v north. Anchor = footprint ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '9ce6c552-d844-4285-8e4c-4c4dd37fb928', 'version': 1, 'outline': [[-94.3633923, 41.0588239], [-94.3634674, 41.0588243], [-94.3634699, 41.0586005], [-94.3633141, 41.0585995], [-94.3633111, 41.0588619], [-94.3633918, 41.0588624], [-94.3633923, 41.0588239]]},
]
import math, sys
from pathlib import Path
REF = "09000298"; NAME = "Iowana Hotel"
GERS = "9ce6c552-d844-4285-8e4c-4c4dd37fb928"
ANG = 0; EAVE = 19.8; TOTAL = 20.6
WALL = [0.5, 0.3, 0.22, 1]; ROOF = [0.3, 0.29, 0.28, 1]
ACCENT = [0.16, 0.2, 0.24, 1]; TEXTURE = "brick"
ANCHOR = (-94.36339110, 41.05876208)
WKB = "010300000001000000070000009107c7d1419757c0915ca38a87874440610ac50c439757c0e45afe8d8787444025654117439757c0be839f38808744403e6bc889409757c0ee073c30808744408631337d409757c07ebd67c9888744409d28aecf419757c0677b99cd888744409107c7d1419757c0915ca38a87874440"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,1.2]  # stage-5: fine panels, see _quad_poly
install_panelization(Builder,PANEL)

# Stage-5 systemic fix (2026-12-31): Builder.poly fan-triangulated regular
# rectangular windows from their centroid; the painter-sorted renderer then
# overdrew fan triangles with wall panels, leaving irregular cream
# fan-triangles. Emit 4-point outlines as one regular quad (2 triangles,
# shared diagonal), other outlines as offset-boosted fans, all proud of the
# 1.2 m wall panels so trim < accent < mullion ordering survives sorting.
# Materials keep explicit baseColorFactor (wall/roof/accent via ModelSpec,
# trim fixed in writer); accent stays dark glazing, trim only a frame border.
_orig_poly = Builder.poly
def _quad_poly(self, a, b, t, width, outline, mat, off=0.07):
    n, L = self.outward(a, b); d = [(b[0]-a[0])/L, (b[1]-a[1])/L]
    off = off*5.0 + 0.10
    cx = a[0] + (b[0]-a[0])*t + n[0]*off; cy = a[1] + (b[1]-a[1])*t + n[1]*off
    pts3 = [[cx + d[0]*u*width, h, -(cy + d[1]*u*width)] for u, h in outline]
    if len(pts3) == 4:
        self.g.quad(mat, *pts3, normal=[n[0], 0, -n[1]])
    else:
        cen = [sum(p[i] for p in pts3)/len(pts3) for i in range(3)]
        for i in range(len(pts3)):
            self.g.triangle(mat, cen, pts3[i], pts3[(i+1) % len(pts3)],
                            normal=[n[0], 0, -n[1]])
Builder.poly = _quad_poly
_orig_strip = Builder.strip
def _proud_strip(self, a, b, h0, h1, mat, off):
    # Bands/beltcourses likewise proud of wall panels (no cream triangles).
    return _orig_strip(self, a, b, h0, h1, mat, off*2.4 + 0.14)
Builder.strip = _proud_strip
def flat_roof(s, u0, u1, v0, v1, h0, h1):
    # Segmented flat roof: tiled slabs read flat, not one diagonal-split quad.
    nu = max(1, round((u1-u0)/3.0)); nv = max(1, round((v1-v0)/3.0))
    for i in range(nu):
        for j in range(nv):
            s.box(u0+(u1-u0)*i/nu, u0+(u1-u0)*(i+1)/nu,
                  v0+(v1-v0)*j/nv, v0+(v1-v0)*(j+1)/nv, h0, h1, "roof")
PTS = footprint_from_wkb(WKB, *ANCHOR)
_T0, _th = uv_transform(ANG)
def T(u, v): return _T0(u, v)
def _sculptor():
    s = UVSculptor(PTS, T, _th, gable_panel_step=0.8)
    s.B.c = s.T(-3.0, -10.0)  # stage-5: plan centre, so outward offsets point out
    return s
def massing(s):
    s.walls(-13.0,6.6,-18.0,-2.0,0,EAVE)  # main south leg, six storeys
    s.walls(-1.0,6.6,-2.0,6.4,0,EAVE)  # main east leg (upper L, NW light court open)
    s.walls(-13.0,-1.0,-2.0,6.4,0,7.4)  # NW first/mezzanine block below light court
    s.walls(-25.5,-13.0,-18.0,2.0,0,7.4)  # two-storey west annex 40x66 ft
    flat_roof(s,-13.0,6.6,-18.0,-2.0,EAVE,EAVE+0.3)  # flat roof south leg (light court open)
    flat_roof(s,-1.0,6.6,-2.0,6.4,EAVE,EAVE+0.3)  # flat roof east leg
    flat_roof(s,-25.5,-13.0,-18.0,2.0,7.4,7.65)  # annex flat roof
    s.box(-25.5,-13.0,-18.0,2.0,7.65,8.05,"wall")  # annex parapet

def openings(s):
    S=((-13.0,-18.0),(6.6,-18.0)); E=((6.6,-18.0),(6.6,6.4))
    for i in range(9):  # nine south bays, floors 2-6 (6th smaller)
        t=(i+0.5)/9
        if i!=4: s.win(S,t,1.05,4.6,6.9)
        for h0 in (8.1,11.3,14.5): s.win(S,t,1.0,h0,h0+2.1)
        s.win(S,t,0.9,17.6,19.2)
    for i in range(8):  # eight east bays
        t=(i+0.5)/8
        s.win(E,t,1.05,4.6,6.9)
        for h0 in (8.1,11.3,14.5): s.win(E,t,1.0,h0,h0+2.1)
        s.win(E,t,0.9,17.6,19.2)
    for u in (-10.5,-6.5,2.5,5.2):  # south first-floor elliptical arches
        s.win(S,(u+13)/19.6,2.2,0.7,4.1,"arch")
    for v in (-14.5,-9.5,-4.5,1.5):  # east first-floor elliptical arches
        s.win(E,(v+18)/24.4,2.2,0.7,4.1,"arch")
    AS=((-25.5,-18.0),(-13.0,-18.0))
    for t in (0.28,0.72):
        s.win(AS,t,2.4,0.7,4.1,"arch"); s.win(AS,t,1.1,5.0,7.0)
    s.win(S,0.5,1.9,0.15,3.9,"door")  # centre Montgomery entrance
    N=((6.6,6.4),(-13.0,6.4)); W=((-25.5,2.0),(-25.5,-18.0))
    for i in range(6):
        t=(i+0.5)/6
        for h0 in (1.2,4.8,8.1,11.3,14.5): s.win(N,t,0.95,h0,h0+1.9)
    for i in range(4):
        s.win(W,(i+0.5)/4,1.0,1.2,3.4); s.win(W,(i+0.5)/4,1.0,4.9,6.9)

def refinement(s):
    s.band(-13.0,6.6,-18.0,6.4,0,0.65,mat="trim",off=0.1)  # cast-stone watertable
    s.band(-13.0,6.6,-18.0,6.4,4.25,4.55,mat="trim",off=0.08)
    s.band(-13.0,6.6,-18.0,6.4,17.25,17.55,mat="trim",off=0.08)  # entablature architrave
    s.band(-13.0,6.6,-18.0,6.4,19.35,EAVE,mat="trim",off=0.18)  # cast-stone cornice
    s.band(-13.0,6.6,-18.0,6.4,TOTAL-0.2,TOTAL,mat="trim",off=0.09)  # parapet coping
    s.band(-25.5,-13.0,-18.0,2.0,4.25,4.55,mat="trim",off=0.08)
    s.band(-25.5,-13.0,-18.0,2.0,7.05,7.4,mat="trim",off=0.14)
    for u in (-8.5,-3.2,0.8,3.9): s.win(((-13.0,-18.0),(6.6,-18.0)),(u+13)/19.6,0.55,3.55,4.1,kind="disc",mat="trim")  # medallions
    s.box(-5.6,-1.2,-19.6,-18.0,3.95,4.25,"accent")  # copper marquee slab
    for u in (-5.35,-1.45):  # marquee tension rods up to facade
        s.box(u-0.045,u+0.045,-19.55,-19.46,4.25,6.6,"accent")
        s.box(u-0.045,u+0.045,-19.55,-18.05,6.5,6.6,"accent")
    for u in (-4.35,-2.45): s.box(u-0.22,u+0.22,-18.32,-18.0,0,4.35,"trim")  # entrance surround pilasters
    for i in range(10):  # sixth-floor stucco entablature panels, south
        u=-13.0+19.6*i/9; s.box(u-0.42,u+0.42,-18.22,-18.0,17.55,19.35,"trim")
    for i in range(9):  # sixth-floor stucco entablature panels, east
        v=-18.0+24.4*i/8; s.box(6.6,6.82,v-0.42,v+0.42,17.55,19.35,"trim")

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 19.8 m, total 20.6 m (nomination dimensions / photo proportion).")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-re-judge",
                              "heldReason": "pending-judge; footprint one-of-several (east L fragment only, annex separate footprint), Photos PDF not-digitized placeholder so detail from Text/figures; anchor unverified", "footprintProblem": "one-of-several"}))
