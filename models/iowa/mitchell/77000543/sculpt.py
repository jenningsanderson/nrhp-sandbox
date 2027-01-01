#!/usr/bin/env python3
"""Union Presbyterian Church, NW of Stacyville (77000543).
Evidence: nomination Section 7 + Photos viewed (exterior toward southeast,
interior front). 1888 small 26x49 ft frame church on cement block
foundation; double-door Gothic entrance by cement steps, centred in a
projecting pavilion that once formed the base for a steeple (removed
1940s -- photo shows truncated tower with railed flat top and oculus);
side windows long, narrow, pointed Gothic; gable roof over main structure;
small hip-roofed addition (probably storage) set into the angle between
entrance pavilion and church proper (south angle, per photo). White
clapboard, dark roof, brick chimney through ridge near front (photo).
Front taken as west (pavilion projection in outline's west block, main
rectangle extending east; photo view toward southeast shows north side
with three lancets and west front).
Match: top candidate 9002d59d, point-in-footprint, 156.1 m2 ML outline
18.6x8.9 m with NW notch, merging pavilion + south-angle addition into
the south-west block and offsetting the pavilion south of centre.
footprintProblem: wrong-shape. u east, v north, front west.
Anchor = footprint ring vertex-mean (closing vertex excluded).
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '9002d59d-fc7d-4399-a2cb-388a1793c62e', 'version': 4, 'outline': [[-92.8101569, 43.4796835], [-92.8101564, 43.4796302], [-92.809927, 43.4796313], [-92.8099277, 43.4797111], [-92.8101223, 43.4797101], [-92.810122, 43.4796837], [-92.8101569, 43.4796835]]},
]
import math, sys
from pathlib import Path

REF = "77000543"; NAME = "Union Presbyterian Church"
GERS = "9002d59d-fc7d-4399-a2cb-388a1793c62e"
ANG = 0; EAVE = 5.2; TOTAL = 9.8
WALL = [0.92, 0.91, 0.87, 1]; ROOF = [0.22, 0.21, 0.20, 1]
ACCENT = [0.20, 0.28, 0.34, 1]; TEXTURE = "clapboard"
ANCHOR = (-92.81006871666666, 43.47967498333333)
WKB = "010300000001000000070000003d88539cd93357c02577d84466bd454049a93a9ad93357c04496bb8564bd45406f490ed8d53357c0a9d1f58e64bd4540f8e7fddad53357c09c035f2c67bd4540a910340bd93357c0cb87fb2367bd45404af1f109d93357c04ff6854666bd45403d88539cd93357c02577d84466bd4540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
# Stage-5: narrow vertical wall strips + proud window surrounds so the
# centroid-sorted renderer cannot overdraw openings as bow-tie shards.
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
    poly=clip_edge(poly,lambda p:p[0]>=u0,inter_at(u0))
    return clip_edge(poly,lambda p:p[0]<=u1,inter_at(u1))
def _proud_poly(self,a,b,t,width,outline,mat,off=0.07):
    # slice openings into narrow columns: centroid-sorted renderer then
    # draws each column in depth order instead of interleaving fan shards
    n=max(1,math.ceil(width/0.22))
    for i in range(n):
        piece=_clip(list(outline),-0.5+i/n,-0.5+(i+1)/n)
        if len(piece)>=3:
            _orig_poly(self,a,b,t,width,piece,mat,off+0.18)
Builder.wall,Builder.poly=_strip_wall,_proud_poly

PTS = footprint_from_wkb(WKB, *ANCHOR)
_T0, _th = uv_transform(ANG)
def T(u, v): return _T0(u, v)

def _sculptor():
    s = UVSculptor(PTS, T, _th, gable_panel_step=1.15)
    s.B.c = s.T(0, 0)
    return s

def massing(s):
    # main church 49x26 ft, centred v=-0.5 to sit in outline; front west
    s.walls(-4.3, 10.6, -4.45, 3.45, 0, EAVE)
    s.roof_gable(-4.3, 10.6, -4.45, 3.45, EAVE, 8.6, axis="u", over=0.4)
    # projecting entrance pavilion / truncated steeple base, west
    s.walls(-7.1, -4.3, -2.6, 1.6, 0, 8.9)
    s.box(-7.35, -4.05, -2.85, 1.85, 8.9, 9.25, "trim")        # flat cap where steeple was removed
    # small hip-roofed addition in south angle pavilion/church
    s.walls(-7.1, -4.3, -4.45, -2.6, 0, 3.4)
    s.roof_hip(-7.1, -4.3, -4.45, -2.6, 3.4, 4.6, 0.9, over=0.3)
    s.chimney(-1.2, -0.5, 6.5, 10.35, w=0.95, mat="roof")       # brick chimney through ridge, dark + taller (photo)

def openings(s):
    W = ((-7.1, 1.6), (-7.1, -2.6))                            # pavilion front
    s.win(W, 0.5, 1.7, 0.85, 3.9, "gothic")                    # Gothic double door
    s.win(W, 0.5, 1.2, 6.15, 7.35, "disc")                     # oculus in tower base, enlarged (photo)
    s.steps(((-7.1, 1.6), (-7.1, -2.6)), 0.5, w=2.4, top=0.85, n=4)  # cement steps
    for seg, sgn in ((((-4.3, 3.45), (10.6, 3.45)), 1),        # north side, 3 lancets (photo)
                     (((10.6, -4.45), (-4.3, -4.45)), -1)):    # south side, 3 lancets
        for u in (0.2, 3.6, 7.0):
            t = (u + 4.3) / 14.9 if sgn > 0 else (10.6 - u) / 14.9
            s.win(seg, t, 1.0, 1.9, 4.55, "gothic")            # long narrow pointed windows, widened
    E = ((10.6, -4.45), (10.6, 3.45))                          # east gable end
    s.win(E, 0.5, 0.9, 2.1, 4.6, "gothic")
    s.win(((-7.1, -4.45), (-4.3, -4.45)), 0.5, 0.8, 1.2, 2.7)  # addition window, south

def refinement(s):
    s.band(-4.3, 10.6, -4.45, 3.45, 0, 0.9, mat="trim", off=0.09)      # cement block foundation
    s.band(-7.1, -4.3, -2.6, 1.6, 0, 0.9, mat="trim", off=0.09)
    s.band(-7.1, -4.3, -2.6, 1.6, 8.45, 8.9, mat="trim", off=0.12)     # tower-base cornice
    s.rail(((-7.2, 1.7), (-7.2, -2.7)), 9.25, 9.68, n=7)               # railed flat top, scaled down (photo)
    s.rail(((-7.2, 1.7), (-4.2, 1.7)), 9.25, 9.68, n=5)
    s.rail(((-4.2, -2.7), (-7.2, -2.7)), 9.25, 9.68, n=5)

def build():
    s = _sculptor(); massing(s)
    openings(s); refinement(s)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "White frame Gothic church eave 5.2 m, gable ridge 8.6 m, truncated steeple-base tower 9.8 m with railed flat top (26x49 ft nomination + photo proportion).")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-re-judge",
                              "heldReason": "held pending re-judge (stage-5 fix); footprintProblem: wrong-shape (ML outline merges pavilion/south addition and offsets pavilion south; model centred per nomination/photo)"}))
