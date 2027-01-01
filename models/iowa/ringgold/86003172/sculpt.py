#!/usr/bin/env python3
"""Shay, Lee, Farmhouse, Off CR P27 Maloy (86003172).
Evidence: 1919-20 Tudor Revival two-storey frame house, white narrow clapboard, red brick foundation, rectangular core 33x25 ft; two-storey solarium wing centred west, two-storey tower centred north rear, shallow two-storey east rear wing, main-floor east bay with balcony above, centred front portico with flanking cantilevered second-floor bays/wall dormers, massive tapered wooden piers grouped in threes, solid scrolled/angled brackets, full-length front pent roof, butt-flared bargeboards/boxed eaves on steep main gables, broad belt courses/water table/frieze, corner boards, four-vertical-light upper sash, sidelights flanking lower front windows and balcony door, two chimney stacks from plan centre (ridge and north rear). Photos viewed.
Match: Top candidate 007dec77 accepted: point-in-footprint, score 90, 147.6 m2, 16.6x9.4 m, consistent with core plus east/west wings; neighbouring 0df7536a/7047e1e2 are outbuildings/garage scale and position. Anchor unverified.
u east, v north. Anchor = footprint ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '007dec77-530e-4326-a2ac-d6b00b496490', 'version': 4, 'outline': [[-94.382605, 40.686825], [-94.382799, 40.686829], [-94.382802, 40.686748], [-94.382608, 40.686744], [-94.382605, 40.686825]]},
]
import math, sys
from pathlib import Path
REF = "86003172"; NAME = "Shay, Lee, Farmhouse"
GERS = "007dec77-530e-4326-a2ac-d6b00b496490"
ANG = 0; EAVE = 6.9; TOTAL = 9.7
WALL = [0.88, 0.86, 0.8, 1]; ROOF = [0.3, 0.29, 0.28, 1]
ACCENT = [0.2, 0.24, 0.28, 1]; TEXTURE = "clapboard"
ANCHOR = (-94.38270350, 40.68678650)
WKB = "010300000001000000050000004f92ae997c9857c0a089b0e1e9574440427c60c77f9857c0e2783e03ea574440fab5f5d37f9857c0f54bc45be757444008cc43a67c9857c0b35c363ae75744404f92ae997c9857c0a089b0e1e9574440"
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
    s.B.c = s.T(0, 0)  # stage-5: plan centre, so outward offsets point out
    return s
def massing(s):
    s.walls(-5.0,5.0,-3.8,3.8,0,EAVE)  # 33x25 ft core
    s.roof_gable(-5.0,5.0,-3.8,3.8,EAVE,TOTAL,axis="u",over=0.45)
    s.walls(-8.2,-5.0,-2.5,2.5,0,6.2)  # west two-storey solarium wing
    s.roof_gable(-8.2,-5.0,-2.5,2.5,6.2,8.4,axis="v",over=0.4)
    s.walls(5.0,7.8,-0.8,3.8,0,6.2)  # east shallow two-storey rear wing
    s.roof_gable(5.0,7.8,-0.8,3.8,6.2,8.2,axis="v",over=0.4)
    s.walls(-1.6,1.6,3.8,4.65,0,6.6)  # north rear tower (within outline)
    s.roof_gable(-1.6,1.6,3.8,4.65,6.6,8.0,axis="v",over=0.3)
    s.walls(5.0,7.0,-4.55,-3.8,0,3.4)  # east main-floor bay, balcony above
    s.box(4.9,7.1,-4.65,-3.7,3.4,3.6,"trim")
    for u in (-3.9,3.9):  # cantilevered second-floor front bays
        s.box(u-1.15,u+1.15,-4.65,-3.8,3.65,6.55,"wall")
        s.roof_shed_v(u-1.25,u+1.25,-4.75,-3.75,6.55,7.05,over=0.05)
    s.box(-5.2,5.2,-4.8,-3.75,3.35,3.6,"roof")  # full-length front pent roof
    s.roof_gable(-2.1,2.1,-5.5,-3.8,3.6,4.85,axis="v",over=0.25)  # gabled portico (stage-5)
    s.box(-2.25,2.25,-5.62,-5.38,3.35,3.62,"trim")  # portico entablature
    for u in (-1.85,-1.5,-1.15,1.15,1.5,1.85):  # massive tapered piers grouped in threes
        s.box(u-0.17,u+0.17,-5.42,-5.08,0,3.6,"trim")
    s.chimney(0,0,8.6,10.15,w=0.8); s.chimney(0,4.2,7.4,9.0,w=0.75)

def openings(s):
    S=((-5.0,-3.8),(5.0,-3.8)); N=((5.0,3.8),(-5.0,3.8))
    s.win(S,0.5,1.15,0.15,2.95,"door")
    for u in (-3.9,3.9):
        s.win(S,(u+5)/10,0.95,0.95,3.1)  # lower front window
        for du in (-0.72,0.72): s.win(S,(u+du+5)/10,0.34,0.95,3.1)  # sidelights
        for du in (-0.42,0.42):  # paired bay windows, regular rectangles
            s.win(((u-1.15,-4.65),(u+1.15,-4.65)),0.5+du/2.3,0.62,4.25,6.3)
    for u in (-2.6,2.6): s.win(N,(5-u)/10,1.0,1.0,3.1); s.win(N,(5-u)/10,1.0,4.3,6.4)
    W=((-8.2,2.5),(-8.2,-2.5))
    for v in (-1.5,0,1.5):
        s.win(W,(2.5-v)/5,1.05,0.95,3.1); s.win(W,(2.5-v)/5,1.05,4.0,5.95)  # solarium glazing bands
    E=((7.8,-0.8),(7.8,3.8))
    for v in (0.6,2.4): s.win(E,(v+0.8)/4.6,1.0,1.0,3.1); s.win(E,(v+0.8)/4.6,1.0,4.2,6.0)
    s.win(((5.0,-4.55),(7.0,-4.55)),0.5,1.4,0.95,3.1)  # east bay window
    s.win(((5.0,-3.8),(7.0,-3.8)),0.5,1.0,3.65,6.0,"door")  # balcony door
    s.win(((-1.6,4.65),(1.6,4.65)),0.5,0.95,0.2,2.7,"door")  # rear tower entrance
    s.rail(((5.0,-4.6),(7.0,-4.6)),3.6,4.45,n=7)

def refinement(s):
    s.band(-5.0,5.0,-3.8,3.8,0,0.75,mat="trim",off=0.09)  # brick foundation / water table
    s.band(-5.0,5.0,-3.8,3.8,6.35,6.9,mat="trim",off=0.1)  # frieze belt course
    s.band(-8.2,-5.0,-2.5,2.5,0,0.65,mat="trim",off=0.08)
    for u in (-4.9,-2.9,2.9,4.9):  # scrolled bay brackets, enlarged
        s.box(u-0.16,u+0.16,-4.68,-3.82,2.8,3.65,"trim")
        s.box(u-0.16,u+0.16,-4.68,-4.3,2.45,2.85,"trim")
    s.band(-5.0,5.0,-3.8,3.8,3.3,3.55,mat="trim",off=0.1)  # belt course
    for u in (-5.15,5.15): s.box(u-0.12,u+0.12,-3.95,3.95,6.55,7.0,"trim")  # bargeboard eaves trim
    for u in (-5.0,5.0): s.box(u-0.14,u+0.14,-3.95,-3.65,0,6.9,"trim")  # corner boards
    s.steps(((-2.1,-5.5),(2.1,-5.5)),0.5,w=2.4,top=0.45,n=3)

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 6.9 m, total 9.7 m (nomination dimensions / photo proportion).")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-re-judge",
                              "heldReason": "pending-judge; footprint matches core+wings but portico/bay/bracket detail is token at this scale; anchor unverified", "footprintProblem": "none"}))
