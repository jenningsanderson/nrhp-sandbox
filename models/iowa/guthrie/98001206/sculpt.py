#!/usr/bin/env python3
"""Cretsinger, John, House, Coon Rapids (98001206). Evidence: 1853 log cabin by Benjamin and Joseph Tuttle; original 1.5-story house 19x23 ft (5.8x7.0 m), lean-to kitchen 8x22 ft (2.4x6.7 m) added after 1867; wood/log walls, stone foundation, asphalt roof (nomination form categories via NPS indexed text; NPS pdfhost 503 on 2026-12-31, photos not viewed).
Match: NRHP point in footprint (score 90), but outline 12.4x11.9 m / 149.5 m2 is roughly double the documented cabin+lean-to plan (~55 m2); no candidate fits documented size. Kept GERS, modelled documented cabin mass centred on anchor inside outline, held too-big; anchor unverified.
u east, v north (axis-aligned outline). Anchor = footprint ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage-5 fix (2026-12-31, photos now cached/viewed): white weatherboard saltbox (steep front slope, long rear slope over north lean-to), small gabled entry hood on posts, modest ridge chimney, paired small gable windows; documented cabin mass kept centred, footprint still ~2.7x too-big, held."""
FOOTPRINTS=[
 {'gersId': '0b864e90-37fa-4d77-affc-a8407901ddb8', 'version': 2, 'outline': [[-94.71446, 41.812809], [-94.71461, 41.812809], [-94.71461, 41.812701], [-94.71446, 41.812701], [-94.71446, 41.812809]]},
]
import math, sys
from pathlib import Path
REF="98001206"; NAME='Cretsinger, John, House'; GERS="0b864e90-37fa-4d77-affc-a8407901ddb8"
ANG=0; EAVE=2.9; TOTAL=4.7
WALL=[0.88, 0.86, 0.80, 1]; ROOF=[0.25, 0.25, 0.26, 1]; ACCENT=[0.16, 0.18, 0.20, 1]; TEXTURE="wood"
ANCHOR=(-94.71453500,41.81275500)
WKB="0103000000010000000500000036936fb6b9ad57c07e7214200ae8444040d9942bbcad57c07e7214200ae8444040d9942bbcad57c097361c9606e8444036936fb6b9ad57c097361c9606e8444036936fb6b9ad57c07e7214200ae84440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
_T0,_th=uv_transform(ANG)
def T(u,v): return _T0(u,v)
def _sculptor():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0); return s

def massing(s):
    s.walls(-3.5,3.5,-2.9,1.0,0,EAVE)                     # white weatherboard cabin, south front
    s.walls(-3.35,3.35,1.0,3.4,0,2.1)                     # lean-to kitchen, north
    s.B.roof_quad("roof",(s.T(-3.85,-3.25),EAVE),(s.T(3.85,-3.25),EAVE),
                  (s.T(3.85,0.2),TOTAL),(s.T(-3.85,0.2),TOTAL))  # steep front saltbox slope
    s.B.roof_quad("roof",(s.T(3.85,0.2),TOTAL),(s.T(-3.85,0.2),TOTAL),
                  (s.T(-3.85,3.75),2.1),(s.T(3.85,3.75),2.1))   # long rear slope over lean-to
    for u in (-3.5,3.5):                                  # saltbox gable ends
        s.B.g.triangle("wall",P(s.T(u,-2.9),EAVE),P(s.T(u,0.2),TOTAL),P(s.T(u,3.4),2.1))
def openings(s):
    S=((-3.5,-2.9),(3.5,-2.9)); N=((3.35,3.4),(-3.35,3.4))
    E=((3.5,-2.9),(3.5,3.4)); W=((-3.5,3.4),(-3.5,-2.9))
    s.win(S,0.5,1.0,0.1,2.15,"door")
    for t in (0.18,0.82): s.win(S,t,0.85,0.95,2.1)        # regular front sash
    for t in (0.25,0.75): s.win(N,t,0.8,0.9,1.85)         # lean-to sash
    s.win(E,0.30,0.85,0.95,2.1); s.win(W,0.70,0.85,0.95,2.1)
    for t in (0.40,0.62):                                 # paired small gable windows (photo)
        s.win(E,t,0.55,3.25,3.9); s.win(W,1-t,0.55,3.25,3.9)
    s.roof_gable(-1.15,1.15,-4.15,-2.8,2.5,3.35,axis="v",over=0.12)  # gabled entry hood
    for u in (-0.95,0.95): s.column(u,-3.95,0,2.5,r=0.09)
    s.steps(S,0.5,w=1.8,top=0.18,n=2)
def refinement(s):
    s.band(-3.5,3.5,-2.9,1.0,0,0.4,mat="trim",off=0.07)   # stone foundation
    s.band(-3.35,3.35,1.0,3.4,0,0.4,mat="trim",off=0.07)
    s.chimney(-1.2,0.2,4.1,5.15,w=0.55,mat="accent")      # modest ridge chimney (photo)

def build():
    s=_sculptor(); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 'Eave 2.9 m, total 4.7 m; held pending re-judge (stage 5).')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
                      extras={"held":True,"stage":5,"status":"held-pending-re-judge"}))
