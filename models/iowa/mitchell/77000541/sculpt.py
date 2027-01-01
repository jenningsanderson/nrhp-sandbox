#!/usr/bin/env python3
"""Cedar Valley Seminary, 200 North 7th St., Osage (77000541).
Evidence: nomination Section 7 + Photos 1-2 viewed (1881 view from southeast,
1976 view from northeast). 1869 two-storey educational building, 72x36 ft,
red brick common bond on cement-covered stone foundation, stuccoed 1922;
three bays wide, four deep, central pedimented entrance pavilion at front
(east short end, per photo captions); first-floor segmental-arched windows
(nine on south side, five added 1917) with ornamental wooden dripmolds,
keystones and pendants; taller second-floor round-headed windows (6/4 vs
4/4) with similar hoods; round-arched double main door with keystone and
oculus beneath gable end; low-pitched hip roof, composition shingle, paired
brackets beneath wide eaves, paneled frieze outlined by brick corbelling.
Original low square cupola and two brick chimneys long gone -- not modelled.
Match: top candidate 1d7246b0, point-in-footprint, 283.6 m2 rectangle
22.8x12.4 m vs documented 21.9x11.0 m, no pavilion projection.
footprintProblem: too-big. u east, v north, front east.
Anchor = footprint ring vertex-mean (closing vertex excluded).
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '1d7246b0-4db6-4924-8085-56aeafe2cd89', 'version': 4, 'outline': [[-92.813956, 43.285984], [-92.813675, 43.285984], [-92.813675, 43.286096], [-92.813956, 43.286096], [-92.813956, 43.285984]]},
]
import math, sys
from pathlib import Path

REF = "77000541"; NAME = "Cedar Valley Seminary"
GERS = "1d7246b0-4db6-4924-8085-56aeafe2cd89"
ANG = 0; EAVE = 8.2; TOTAL = 10.2
WALL = [0.86, 0.82, 0.74, 1]; ROOF = [0.30, 0.29, 0.28, 1]
ACCENT = [0.16, 0.20, 0.26, 1]; TEXTURE = "stucco"
ANCHOR = (-92.8138155, 43.28604)
WKB = "010300000001000000050000008318e8da173457c0f296ab1f9ba44540a9a44e40133457c0f296ab1f9ba44540a9a44e40133457c01ac231cb9ea445408318e8da173457c01ac231cb9ea445408318e8da173457c0f296ab1f9ba44540"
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
    s.walls(-11.39, 11.39, -6.19, 6.19, 0, EAVE)              # main block = outline
    s.roof_hip(-11.39, 11.39, -6.19, 6.19, EAVE, TOTAL, 5.2, over=0.65)  # low hip, wide eaves
    # central pedimented entrance pavilion, east front, projecting past outline
    s.walls(11.39, 13.35, -2.25, 2.25, 0, EAVE)               # pavilion projects clearly
    s.roof_gable(11.0, 13.35, -2.25, 2.25, EAVE, 10.45, axis="u", over=0.5)  # pediment raised to read
    s.box(11.39, 14.1, -2.7, 2.7, 0, 0.55, "trim")             # entrance platform

def openings(s):
    E = ((13.35, -2.25), (13.35, 2.25))                        # pavilion front
    s.win(E, 0.5, 1.9, 0.55, 3.55, "arch")                     # round-arched double door
    s.win(E, 0.5, 1.2, 6.35, 7.55, "disc")                     # oculus beneath gable, enlarged
    s.steps(((13.35, -2.25), (13.35, 2.25)), 0.5, w=2.9, top=0.55, n=3)
    EF = ((11.39, -6.19), (11.39, 6.19))                       # east front flanking bays
    for v in (-4.15, 4.15):
        s.win(EF, (v + 6.19) / 12.38, 1.15, 1.0, 3.45, "arch")
        s.win(EF, (v + 6.19) / 12.38, 1.15, 4.35, 7.55, "arch")  # taller round-headed upper
    for seg, sgn in (((( -11.39, 6.19), (11.39, 6.19)), 1),   # north long side (1976 photo)
                     (((11.39, -6.19), (-11.39, -6.19)), -1)):  # south long side (Section 7)
        for u in (-8.2, -2.75, 2.75, 8.2):                     # four deep, upper round heads
            t = (u + 11.39) / 22.78 if sgn > 0 else (11.39 - u) / 22.78
            s.win(seg, t, 1.15, 4.35, 7.55, "arch")
        for i in range(9):                                     # nine segmental first-floor
            u = -9.5 + i * 2.375
            t = (u + 11.39) / 22.78 if sgn > 0 else (11.39 - u) / 22.78
            s.win(seg, t, 0.95, 1.0, 3.3, "arch")
    W = ((-11.39, 6.19), (-11.39, -6.19))                      # west end
    for v in (-3.4, 3.4):
        s.win(W, (6.19 - v) / 12.38, 1.1, 1.0, 3.4, "arch")
        s.win(W, (6.19 - v) / 12.38, 1.1, 4.35, 7.55, "arch")

def refinement(s):
    s.band(-11.39, 11.39, -6.19, 6.19, 0, 0.65, mat="trim", off=0.09)      # stone foundation
    s.band(-11.39, 11.39, -6.19, 6.19, 7.55, EAVE, mat="trim", off=0.14)   # paneled frieze / corbelling
    s.brackets(((-11.39, 6.19), (11.39, 6.19)), EAVE, n=16)   # paired brackets, wide eaves
    s.brackets(((11.39, -6.19), (-11.39, -6.19)), EAVE, n=16)
    s.brackets(((11.39, 6.19), (11.39, -6.19)), EAVE, n=8)
    s.band(11.39, 13.35, -2.25, 2.25, 7.55, EAVE, mat="trim", off=0.2)  # pavilion entablature/frieze
    for v in (-2.25, 2.25): s.box(13.12, 13.52, v - 0.3, v + 0.3, 0.55, EAVE, "trim")  # pavilion corner pilasters
    s.box(13.3, 13.55, -2.45, 2.45, 3.62, 3.95, "trim")        # door lintel band

def build():
    s = _sculptor(); massing(s)
    openings(s); refinement(s)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Two-storey stuccoed brick seminary eave 8.2 m, low hip ridge 10.2 m, pedimented east pavilion 10.0 m (photo proportion; cupola/chimneys lost, not modelled).")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=3, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-re-judge",
                              "heldReason": "held pending re-judge (stage-5 fix); footprintProblem: too-big (22.8x12.4 m outline vs documented 21.9x11.0 m, pavilion absent and modelled projecting east)"}))
