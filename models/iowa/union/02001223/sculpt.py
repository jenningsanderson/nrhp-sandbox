#!/usr/bin/env python3
"""Jefferson Elementary School, 501 North Cherry Creston (02001223).
Evidence: 1937 Moderne two-storey school on basement, flat roof, multi-coloured light brown brick, limestone belt-courses/copings forming continuous window lintels/sills, metal 1-over-1 windows with transoms in blocks of five; asymmetrical west front to Cherry St: community-room section + recessed classroom section joined by semi-circular entrance (tripartite door, transoms, flanking narrow windows, perpendicular community-room double door, balcony above with JEFFERSON inscribed south); south facade one-storey semi-circular kindergarten wall plus classroom window blocks; east classrooms + northern mechanical wing separated by large rounded-corner brick chimney with limestone; north mechanical/auditorium stage blank. Photos viewed.
Match: Top candidate 9a44313d accepted: point-in-footprint, score 90, 789.7 m2, 23.0x43.7 m stepped outline consistent with north community/mechanical block plus east classroom block; no additions/outbuildings per nomination. Anchor unverified.
u east, v north. Anchor = footprint ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '9a44313d-0981-4796-ba30-5ef61bf9ea0b', 'version': 4, 'outline': [[-94.3562573, 41.0624823], [-94.3563404, 41.062483], [-94.3563384, 41.0626084], [-94.3565288, 41.0626101], [-94.3565319, 41.062416], [-94.3565068, 41.0624158], [-94.3565077, 41.0623581], [-94.3564818, 41.0623579], [-94.3564841, 41.0622153], [-94.356401, 41.0622146], [-94.3564007, 41.0622328], [-94.356347, 41.0622323], [-94.3563467, 41.0622505], [-94.3562609, 41.0622498], [-94.3562573, 41.0624823]]},
]
import math, sys
from pathlib import Path
REF = "02001223"; NAME = "Jefferson Elementary School"
GERS = "9a44313d-0981-4796-ba30-5ef61bf9ea0b"
ANG = 0; EAVE = 8.2; TOTAL = 8.9
WALL = [0.62, 0.47, 0.34, 1]; ROOF = [0.34, 0.33, 0.32, 1]
ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "brick"
ANCHOR = (-94.35640954, 41.06236621)
WKB = "0103000000010000000f000000851d6bebcc9657c0188a856bff874440960ff747ce9657c02ac76471ff874440c693933fce9657c03a3a538d0388444042052c5ed19657c01cf3959b03884440c49e2c6bd19657c0a25f5b3ffd8744404eb3e501d19657c078e0ad3dfd8744406b11ac05d19657c00212a859fb874440a1270a99d09657c0d992fa57fb874440d1c2afa2d09657c0c967c3abf6874440c0d02346cf9657c0b72ae4a5f687444060b1e144cf9657c0875e903ef7874440c6c1a563ce9657c09fa05e3af787444067a26362ce9657c06fd40ad3f7874440fc9584facc9657c05d972bcdf7874440851d6bebcc9657c0188a856bff874440"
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
    s.B.c = s.T(1.0, 5.0)  # stage-5: plan centre, so outward offsets point out
    return s
def massing(s):
    s.walls(-10.3,6.0,5.5,26.9,0,8.6)  # north community-room / mechanical / stage block
    flat_roof(s,-10.3,6.0,5.5,26.9,8.6,8.9)  # flat roof, segmented
    s.walls(-6.3,12.8,-16.8,12.9,0,EAVE)  # east/south classroom block
    flat_roof(s,-6.3,12.8,-16.8,12.9,EAVE,EAVE+0.3)  # flat roof, segmented
    s.cyl(-8.2,1.5,3.1,0,EAVE,mat="wall",seg=16)  # semi-circular west entrance drum
    s.cyl(2.0,-15.2,4.2,0,4.3,mat="wall",seg=16)  # semi-circular kindergarten south wall
    s.box(7.6,9.6,7.6,9.8,0,10.4,"wall")  # large east chimney, rounded corners approximated

def openings(s):
    W=((-10.3,26.9),(-10.3,5.5)); E=((12.8,-16.8),(12.8,12.9)); S=((-6.3,-16.8),(12.8,-16.8))
    def block5(seg,t0,span):
        for i in range(5):
            t=t0+span*(i/4-0.5)
            s.win(seg,t,0.85,1.5,3.6); s.win(seg,t,0.85,5.0,7.1)
    for t0 in (0.22,0.52,0.82): block5(W,t0,0.16)  # west classroom/community blocks of five
    for t0 in (0.2,0.48,0.76): block5(E,t0,0.15)
    for t0 in (0.68,0.9): block5(S,t0,0.12)
    s.win(((-11.3,-0.4),(-11.3,3.4)),0.5,1.9,0.15,3.3,"door")  # tripartite entrance on drum west face
    for v in (-1.15,4.15): s.win(((-10.85,v-0.45),(-10.85,v+0.45)),0.5,0.55,1.2,3.3)  # drum flanking windows
    for u in (-0.6,2.0,4.6): s.win(((u-0.85,-19.15),(u+0.85,-19.15)),0.5,1.05,1.1,3.4)  # kindergarten drum windows
    s.win(((-10.3,5.5),(-5.2,5.5)),0.5,1.7,0.15,3.2,"door")  # community-room double door
    for v in (-13.5,-10.5):
        s.win(E,(v+16.8)/29.7,1.0,1.5,3.6)

def refinement(s):
    for (x0,x1,y0,y1,top) in ((-10.3,6.0,5.5,26.9,8.6),(-6.3,12.8,-16.8,12.9,EAVE)):
        s.band(x0,x1,y0,y1,0,0.65,mat="trim",off=0.09)
        s.band(x0,x1,y0,y1,1.35,1.55,mat="trim",off=0.13)  # limestone sill belt-course
        s.band(x0,x1,y0,y1,3.6,3.85,mat="trim",off=0.13)  # lintel belt-course
        s.band(x0,x1,y0,y1,4.85,5.05,mat="trim",off=0.08)
        s.band(x0,x1,y0,y1,7.1,7.35,mat="trim",off=0.08)
        s.band(x0,x1,y0,y1,top-0.35,top,mat="trim",off=0.12)  # coping
    s.band(7.6,9.6,7.6,9.8,9.7,10.4,mat="trim",off=0.1)  # chimney limestone cap band
    s.box(-11.5,-8.0,-0.6,3.6,4.15,4.4,"trim")  # entrance balcony slab
    s.box(-10.6,-7.6,-0.85,-0.55,4.4,5.15,"trim")  # JEFFERSON inscription plaque (south balcony)
    for i in range(9): s.box(-10.35+i*0.31,-10.18+i*0.31,-0.92,-0.82,4.62,4.95,"accent")  # inscription lettering ticks
    for cx,cy in ((7.6,7.6),(9.6,7.6),(7.6,9.8),(9.6,9.8)): s.cyl(cx,cy,0.34,0,10.4,mat="wall",seg=10)  # rounded chimney corners
    s.rail(((-11.45,-0.5),(-11.45,3.5)),4.4,5.25,n=9)
    s.steps(((-11.3,-0.5),(-11.3,3.5)),0.5,w=2.6,top=0.5,n=3)

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 8.2 m, total 8.9 m (nomination dimensions / photo proportion).")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-re-judge",
                              "heldReason": "pending-judge; stepped footprint matches plan but semi-circular entrance/kindergarten curves and five-window blocks are approximated; anchor unverified", "footprintProblem": "none"}))
