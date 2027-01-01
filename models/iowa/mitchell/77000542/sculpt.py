#!/usr/bin/env python3
"""Mitchell County Courthouse, 500 State St., Osage (77000542).
Evidence: nomination Section 7 + Photos 1-2 viewed (from northeast; north
face). 1858-60 main block, brick common bond on stone basement, prostyle
temple form, tetrastyle Doric portico facing north: fluted attenuated
columns on unmolded circular plinths above stereobate, bulky splayed
capitals, coupled brackets in frieze, full entablature + raking cornice,
segmental attic window in tympanum; smaller distyle portico in-antis at
door with side/top lights; hallway 72 ft; brick pilasters divide side
elevations into 5 bays, entablature and coupled brackets carried around;
2/2 sash, triangular-headed stone lintels, tall narrow floor-length second
floor windows over shorter main-floor windows; square lantern above
pediment, well in front of front wall, low square drum, two bays per
elevation with engaged colonnettes, coupled brackets, Gothic lancet lights,
convex-profile hipped roof. 1879/1882 short two-bay two-storey east/west
wings, same materials/watertable, abbreviated cornice, hipped roofs, mass
diminutive vs main block; 1926 short rear (south) wing.
DEMOLISHED: historic courthouse vacated 2013 and razed; a larger 2015
replacement mimicking it (brick, portico, cupola, side extensions) stands
on the site facing South Fifth St. The matched Overture footprint
(4030ff90, name 'Mitchell County Courthouse', 990 m2, 31.8x37.3 m) is that
replacement, not the historic building. This model reconstructs the
historic form from nomination/photos at documented scale (main block
~14.6 m wide x 21.9 m/72 ft deep), rooted at the footprint anchor.
footprintProblem: demolished. u east, v north, portico north.
Anchor = footprint ring vertex-mean (closing vertex excluded).
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '4030ff90-4d1b-4b57-ae30-4e627acd1a43', 'version': 2, 'outline': [[-92.8136876, 43.2824727], [-92.8136904, 43.2827547], [-92.8139029, 43.2827535], [-92.8139032, 43.2827792], [-92.8140029, 43.2827787], [-92.8140027, 43.2827554], [-92.8140342, 43.2827552], [-92.8140333, 43.2826707], [-92.8140806, 43.2826705], [-92.8140794, 43.2825595], [-92.8140463, 43.2825597], [-92.8140453, 43.282465], [-92.8140058, 43.2824652], [-92.8140055, 43.2824421], [-92.813881, 43.2824428], [-92.8138813, 43.2824717], [-92.8136876, 43.2824727]]},
]
import math, sys
from pathlib import Path

REF = "77000542"; NAME = "Mitchell County Courthouse"
GERS = "4030ff90-4d1b-4b57-ae30-4e627acd1a43"
ANG = 0; EAVE = 9.0; TOTAL = 17.0
WALL = [0.52, 0.27, 0.20, 1]; ROOF = [0.38, 0.37, 0.36, 1]  # stage-5: darker roof, was flat pale grey
ACCENT = [0.14, 0.18, 0.24, 1]; TEXTURE = "brick"
ANCHOR = (-92.81395515, 43.2826122875)
WKB = "0103000000010000001100000049ca2775133457c0a441c01028a445406d44e680133457c028a5564e31a44540a76730fc163457c02eaa454431a44540068772fd163457c099fedb1b32a4454059969e9f183457c0b140aa1732a44540c4d6c79e183457c03ae2355431a44540d5b4e622193457c01063885231a44540b856201f193457c0ca04b28d2ea44540b75384e5193457c0a185048c2ea445403ad67be0193457c049d6e1e82aa4454082fba655193457c073558fea2aa445409a3d7551193457c0e0a128d027a445404770c8ab183457c00921d6d127a44540e75086aa183457c0bc410f1027a445407d7555a0163457c0ce7eee1527a44540dd9497a1163457c0d4c55c0828a4454049ca2775133457c0a441c01028a44540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
# Stage-5 fix: narrow vertical wall strips + column-sliced proud openings,
# so the centroid-sorted renderer draws openings in depth order instead of
# interleaving fan triangles as bow-tie shards (judge, stage 3).
_orig_wall,_orig_poly=Builder.wall,Builder.poly
def _strip_wall(self,a,b,h,mat="wall",h0=0.0,off=0.0):
    L=math.hypot(b[0]-a[0],b[1]-a[1]); n=max(1,math.ceil(L/0.5))
    for i in range(n):
        aa=[a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n]
        bb=[a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n]
        _orig_wall(self,aa,bb,h,mat,h0,off*1.8+0.03 if off else off)
def _clip(poly,u0,u1):
    def clip_edge(p,keep,inter):
        out=[]
        for i in range(len(p)):
            cur,prv=p[i],p[i-1]
            if keep(cur):
                if not keep(prv): out.append(inter(prv,cur))
                out.append(cur)
            elif keep(prv): out.append(inter(prv,cur))
        return out
    def inter_at(u):
        return lambda p,q:(u,p[1]+(q[1]-p[1])*(u-p[0])/((q[0]-p[0]) or 1e-9))
    return clip_edge(clip_edge(poly,lambda p:p[0]>=u0,inter_at(u0)),
                     lambda p:p[0]<=u1,inter_at(u1))
def _sliced_poly(self,a,b,t,width,outline,mat,off=0.07):
    n=max(1,math.ceil(width/0.22))
    for i in range(n):
        piece=_clip(list(outline),-0.5+i/n,-0.5+(i+1)/n)
        if len(piece)>=3:
            _orig_poly(self,a,b,t,width,piece,mat,off+0.18)
Builder.wall,Builder.poly=_strip_wall,_sliced_poly

PTS = footprint_from_wkb(WKB, *ANCHOR)
_T0, _th = uv_transform(ANG)
def T(u, v): return _T0(u, v)

def _sculptor():
    s = UVSculptor(PTS, T, _th, gable_panel_step=1.15)
    s.B.c = s.T(0, 0)
    return s

def massing(s):
    s.walls(-7.3, 7.3, -11.9, 10.0, 0, EAVE)                   # 1858-60 main block, 72 ft deep
    s.roof_gable(-7.3, 7.3, -11.9, 13.2, EAVE, 11.8, axis="v", over=0.5)  # temple roof + pediment
    # tetrastyle Doric portico, north
    s.box(-7.6, 7.6, 9.9, 13.3, 0, 0.9, "trim")                # stereobate
    for u in (-6.0, -2.0, 2.0, 6.0):
        s.column(u, 12.55, 0.9, 8.55, r=0.48)
        s.box(u - 0.55, u + 0.55, 12.0, 13.1, 8.55, EAVE, "trim")  # bulky capital/abacus
    s.box(-7.7, 7.7, 9.8, 13.35, EAVE, 9.65, "trim")           # full entablature
    # 1879/1882 two-bay two-storey side wings, diminutive, hipped
    for a, b in ((-13.6, -7.3), (7.3, 13.6)):
        s.walls(a, b, -9.0, 3.0, 0, 7.6)
        s.roof_hip(a, b, -9.0, 3.0, 7.6, 9.4, 2.6, over=0.45)
    s.walls(-3.6, 3.6, -15.6, -11.9, 0, 7.2)                   # 1926 rear (south) wing
    s.roof_hip(-3.6, 3.6, -15.6, -11.9, 7.2, 8.7, 1.7, over=0.4)
    # square lantern above pediment, in front of front wall
    s.box(-2.0, 2.0, 9.6, 13.6, 11.0, 12.1, "trim")            # low square drum
    s.walls(-1.8, 1.8, 9.8, 13.4, 12.1, 15.1, mat="trim")      # lantern stage
    s.roof_hip(-1.8, 1.8, 9.8, 13.4, 15.1, 16.35, 1.15, over=0.35)  # lantern cap, steep lower stage (convex profile)
    s.roof_hip(-1.05, 1.05, 10.55, 12.65, 16.35, TOTAL, 1.0, over=0.18)  # lantern cap, shallow upper stage

def openings(s):
    N = ((7.3, 10.0), (-7.3, 10.0))                            # north front wall
    for u in (-4.6, 0.0, 4.6):
        s.win(N, (7.3 - u) / 14.6, 1.1, 4.9, 8.3)              # tall floor-length upper
    for u in (-4.6, 4.6):
        s.win(N, (7.3 - u) / 14.6, 1.1, 1.7, 4.1)              # shorter main floor
    s.win(N, 0.5, 1.5, 0.9, 3.9, "door")                       # entrance, side/top lights
    for u in (-1.35, 1.35):                                    # distyle portico in-antis
        s.column(u, 10.75, 0.9, 4.35, r=0.20)
    s.box(-1.85, 1.85, 10.0, 11.15, 4.35, 4.75, "trim")
    s.steps(((7.3, 13.3), (-7.3, 13.3)), 0.5, w=3.2, top=0.9, n=4)
    s.win(((7.3, 13.2), (-7.3, 13.2)), 0.5, 1.7, 9.9, 11.1, "arch")  # segmental attic window
    for seg, sgn in ((((7.3, -11.9), (7.3, 10.0)), 1),        # east side, 5 bays
                     (((-7.3, 10.0), (-7.3, -11.9)), -1)):    # west side, 5 bays
        for v in (-9.2, -4.9, -0.6, 3.7, 7.6):
            t = (v + 11.9) / 21.9 if sgn > 0 else (10.0 - v) / 21.9
            s.win(seg, t, 1.05, 4.9, 8.3)
            s.win(seg, t, 1.05, 1.7, 4.1)
    S = ((-7.3, -11.9), (7.3, -11.9))                          # south rear, flanking wing
    for u in (-5.4, 5.4):
        s.win(S, (u + 7.3) / 14.6, 1.05, 4.9, 8.3)
        s.win(S, (u + 7.3) / 14.6, 1.05, 1.7, 4.1)
    for a, b in ((-13.6, -7.3), (7.3, 13.6)):                  # wing windows, two bays
        outer = ((b, -9.0), (b, 3.0)) if a > 0 else ((a, 3.0), (a, -9.0))
        for v in (-6.0, 0.0):
            t = (v + 9.0) / 12.0 if a > 0 else (3.0 - v) / 12.0
            s.win(outer, t, 1.0, 4.4, 7.0); s.win(outer, t, 1.0, 1.6, 3.9)
        for v, seg in ((3.0, ((b, 3.0), (a, 3.0))), (-9.0, ((a, -9.0), (b, -9.0)))):
            s.win(seg, 0.5, 1.0, 4.4, 7.0); s.win(seg, 0.5, 1.0, 1.6, 3.9)
    # lantern: two Gothic lancet bays per elevation
    for seg in (((1.8, 13.4), (-1.8, 13.4)), ((1.8, 9.8), (1.8, 13.4)),
                ((-1.8, 13.4), (-1.8, 9.8)), ((-1.8, 9.8), (1.8, 9.8))):
        for t in (0.27, 0.73):
            s.win(seg, t, 0.85, 12.45, 14.75, "gothic")

def refinement(s):
    s.band(-7.3, 7.3, -11.9, 10.0, 0, 0.95, mat="trim", off=0.10)      # stone basement/watertable
    s.band(-13.6, -7.3, -9.0, 3.0, 0, 0.95, mat="trim", off=0.08)
    s.band(7.3, 13.6, -9.0, 3.0, 0, 0.95, mat="trim", off=0.08)
    s.band(-7.3, 7.3, -11.9, 10.0, 8.35, EAVE, mat="trim", off=0.15)   # entablature carried around
    s.brackets(((7.3, -11.9), (7.3, 10.0)), EAVE, n=14)        # coupled brackets
    s.brackets(((-7.3, 10.0), (-7.3, -11.9)), EAVE, n=14)
    for v in (-11.4, -7.05, -2.75, 1.55, 5.65, 9.5):           # brick pilasters, 5 side bays
        s.box(7.3, 7.52, v - 0.28, v + 0.28, 0.95, 8.35, "wall")
        s.box(-7.52, -7.3, v - 0.28, v + 0.28, 0.95, 8.35, "wall")
    s.band(-1.8, 1.8, 9.8, 13.4, 14.8, 15.1, mat="trim", off=0.12)     # lantern entablature
    s.box(-7.7, 7.7, 13.28, 13.5, 8.55, EAVE, "trim")          # portico architrave, proud
    s.box(-7.7, 7.7, 13.28, 13.5, 9.35, 9.65, "trim")          # portico cornice, proud

def build():
    s = _sculptor(); massing(s)
    openings(s); refinement(s)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Historic (demolished) brick temple-form courthouse: main eave 9.0 m, pediment ridge 11.8 m, lantern top 17.0 m, wings 9.4 m (nomination 72 ft depth + photo proportion).")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=3, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-re-judge",
                              "heldReason": "DEMOLISHED historic reconstruction, held pending re-judge (stage-5 fix); footprintProblem: demolished (razed after 2013, matched footprint is larger 2015 replacement; do not present as extant, recommend leaveOffMap)"}))
