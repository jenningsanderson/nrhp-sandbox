#!/usr/bin/env python3
"""Evidence: nomination Section 7 + Photos viewed (front south elevation;
side elevation with 4 tall windows, panels, rear chimney). One-story
buff-brick Neo-classical post office (1919) on raised basement, five-bayed
symmetrical front (south) around slightly projecting central salient, single
entry framed by reeded flat pilasters supporting wooden entablature and
semicircular-arched window, small 4/4 sash windows with roundel insets above
flanking entry, large 12/12 wing windows with flat arches and inset panels
above, plain frieze/dentils/projecting cornice, hipped red tile roof with
flat top (built-up tar), cast-concrete detailing/stairs, brick-faced basement
to concrete water table, original glass entry portico removed.
Match: top candidate 26368791 named 'US Post Office', point-in-footprint,
16.74 x 14.18 m, height 6.48 m. u east along front, v north into depth.
Sculpt origin = footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '26368791-7913-46a8-955d-cf9a18a89a7f', 'version': 2, 'outline': [[-108.0392968, 44.3815057], [-108.0395072, 44.381504], [-108.0395051, 44.3813757], [-108.0392947, 44.3813774], [-108.0392968, 44.3815057]]},
]
import math, sys
from pathlib import Path

REF = "87000779"; NAME = "US Post Office--Basin Main"
GERS = "26368791-7913-46a8-955d-cf9a18a89a7f"
ANG = -0.6; EAVE = 5.7; TOTAL = 7.3
WALL = [0.78, 0.68, 0.52, 1]; ROOF = [0.62, 0.3, 0.22, 1]  # palette in README
ACCENT = [0.22, 0.26, 0.3, 1]; TEXTURE = "brick"
ANCHOR = (-108.03940095, 44.3814407)
WKB = "0103000000010000000500000099b5b9d683025bc0695ec42dd530464038fd344987025bc087a5811fd53046409d21664087025bc09b7e3febd0304640fed9eacd83025bc07d3782f9d030464099b5b9d683025bc0695ec42dd5304640"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]
install_panelization(Builder,PANEL)

PTS = footprint_from_wkb(WKB, *ANCHOR)
_T0, _th = uv_transform(ANG)
def T(u, v): return _T0(u, v)

def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    s.B.c = s.T(0, 0)
    def strip(seg, t, w, h0, h1, mat="trim", off=0.16):
        s.B.poly(s.T(*seg[0]), s.T(*seg[1]), t, w, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], mat, off)
    # Stage 1 massing: raised-basement block, central salient, hipped flat-top roof
    s.walls(-8.37,8.37,-7.09,7.09,0,EAVE)
    s.box(-2.7,2.7,-7.42,-7.0,0,EAVE,"wall")               # projecting central salient
    s.roof_hip(-8.37,8.37,-7.09,7.09,EAVE,TOTAL,4.6,over=0.3)  # red tile hip
    s.box(-3.4,3.4,-1.6,1.6,TOTAL-0.12,TOTAL+0.02,"roof")  # flat tar top
    s.chimney(7.3,5.6,5.2,7.6,w=0.95,mat="wall")           # rear chimney (side photo)
    # Stage 2 openings/features
    front=((-8.37,-7.09),(8.37,-7.09)); sal=((-2.7,-7.42),(2.7,-7.42))
    rear=((8.37,7.09),(-8.37,7.09)); east=((8.37,-7.09),(8.37,7.09)); west=((-8.37,7.09),(-8.37,-7.09))
    s.win(sal,0.5,1.75,1.35,4.75,"arch")                   # semicircular-arched entry bay
    s.win(sal,0.5,1.15,1.35,3.55,"door")                   # single entry door + transom
    for d in (-1.12,1.12):                                 # reeded flat pilasters
        strip(sal,0.5+d/5.4,0.34,1.35,4.55,mat="trim",off=0.14)
    strip(sal,0.5,2.9,4.62,4.92,mat="trim",off=0.16)       # wooden entablature
    for d in (-1.95,1.95):                                 # small 4/4 windows + roundels
        s.win(sal,0.5+d/5.4,0.85,2.25,3.95)
        s.win(sal,0.5+d/5.4,0.62,4.35,4.97,"disc",mat="trim")
    for d in (-5.9,5.9):                                   # large 12/12 wing windows + panels
        s.win(front,0.5+d/16.74,1.55,1.95,4.35)
        strip(front,0.5+d/16.74,1.55,4.6,5.15,mat="trim",off=0.08)
        strip(front,0.5+d/16.74,1.85,1.72,1.9,mat="trim",off=0.12)
    s.steps(sal,0.5,w=2.7,top=1.35,n=6)                    # cast-concrete entry stairs
    for seg in (east,west):                                # 4 tall side windows + panels (photo)
        for v in (-4.6,-1.6,1.6,4.6):
            t=(v+7.09)/14.18 if seg is east else (7.09-v)/14.18
            s.win(seg,t,1.25,1.95,4.35)
            strip(seg,t,1.25,4.6,5.1,mat="trim",off=0.08)
    for d in (-5.2,0,5.2):                                 # rear windows (unevidenced, generic)
        s.win(rear,0.5+d/16.74,1.3,2.0,4.2)
    s.win(rear,0.82,1.3,0.7,2.9,"door")                    # rear service door (generic)
    for seg,ts in ((front,(0.14,0.86)),(east,(0.25,0.75)),(west,(0.25,0.75))):
        for t in ts:
            s.win(seg,t,1.15,0.35,1.05)                    # basement windows
    # Stage 3 materials/refinement: water table, frieze/dentils/cornice, lettering
    s.band(-8.37,8.37,-7.09,7.09,1.22,1.42,mat="trim",off=0.1)   # concrete water table
    s.band(-8.37,8.37,-7.09,7.09,0,0.35,mat="trim",off=0.06)     # basement base
    s.band(-8.37,8.37,-7.09,7.09,5.18,5.42,mat="wall",off=0.09)  # plain frieze
    front=((-8.37,-7.09),(8.37,-7.09))
    for i in range(28):                                    # dentils, front
        strip(front,(i+0.5)/28,0.18,5.42,5.58,mat="trim",off=0.13)
    s.band(-8.37,8.37,-7.09,7.09,5.58,5.78,mat="trim",off=0.16)  # projecting cornice
    for i in range(17):                                    # UNITED STATES POST OFFICE ticks
        strip(front,0.5+(i-8)*0.42/16.74,0.2,5.24,5.4,mat="accent",off=0.16)
    for d in (3.55,4.0,4.45,4.9):                          # BASIN WYOMING ticks right of entry
        strip(front,0.5+d/16.74,0.2,4.78,4.96,mat="accent",off=0.1)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "One story on raised basement: water table 1.35 m, cornice/eave 5.7 m, hipped red-tile roof flat top 7.3 m (Overture height 6.48 m between eave and top); photo proportion.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=3, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"stage": 3, "status": "pending-judge",
                              "heldReason": 'pending-judge; named point-in-footprint match; anchor unverified'}))
