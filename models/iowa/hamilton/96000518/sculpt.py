#!/usr/bin/env python3
"""Schultz Brothers Drug Store, Williams (96000518). Evidence: 1901 Late Victorian, E.D. Curtis builder; two-story brick building, commercial space first floor, two apartments second floor (nomination summaries; pdfhost 503, photos not viewed).
Match: Assumptive nearest 11.9 m; outline 20.1x6.8 m / 136 m2 is implausibly shallow for a two-story drug store + two apartments, and a 19.1x15.2 m / 283 m2 candidate sits directly south (12.6 m) which may be the main/rear mass. No reassignment without photo/street evidence: kept index GERS, modelled as footprint, held wrong-shape; anchor unverified.
u east, v north (axis-aligned outline). Anchor = footprint ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage-5 fix (2026-12-31, photos now cached/viewed): chamfered SE corner entrance with steps, east+south storefront glazing under striped awnings, regular upper windows, exterior south stair to upper door; adjacent 283 m2 south candidate checked in extract (separate mass across ~7 m gap, rejected), outline short of documented 80 ft, held wrong-shape."""
FOOTPRINTS=[
 {'gersId': 'baadd165-9e8b-41ed-bb29-7aa74eff2456', 'version': 2, 'outline': [[-93.5444965, 42.4887071], [-93.5444966, 42.4886459], [-93.5442532, 42.4886457], [-93.5442531, 42.488707], [-93.5444965, 42.4887071]]},
]
import math, sys
from pathlib import Path
REF="96000518"; NAME='Schultz Brothers Drug Store'; GERS="baadd165-9e8b-41ed-bb29-7aa74eff2456"
ANG=0; EAVE=7.4; TOTAL=8.3
WALL=[0.48, 0.27, 0.20, 1]; ROOF=[0.31, 0.3, 0.29, 1]; ACCENT=[0.22, 0.3, 0.36, 1]; TEXTURE="brick"
ANCHOR=(-93.54437485,42.48867643)
WKB="010300000001000000050000005512d907d96257c058e949f48d3e454020724408d96257c089e9e7f28b3e454093af5f0bd56257c05f6a3af18b3e4540c94ff40ad56257c0c32973f38d3e45405512d907d96257c058e949f48d3e4540"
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

POLY=[(-10.05,-3.4),(7.6,-3.4),(10.05,-0.95),(10.05,3.4),(-10.05,3.4)]  # SE chamfer
def massing(s):
    # Documented 25x80 ft: narrow east front, long south side. Adjacent 283 m2
    # candidate checked in extract: 20.0x15.6 m directly south across ~7 m gap,
    # a separate mass; current outline (21.3x7.6 m bbox) is the drug store.
    s.prism(POLY,0,EAVE,mat="wall",cap="roof")
    # striped awnings: alternating accent/trim sloped segments
    for i in range(6):                                    # east storefront awning
        v0=-0.8+i*0.68
        s.roof_shed_u(10.05,11.55,v0,v0+0.68,3.55,2.95,over=0.02,mat="accent" if i%2==0 else "trim")
    for i in range(6):                                    # south storefront awning
        u0=3.9+i*0.63
        s.roof_shed_v(u0,u0+0.63,-4.9,-3.4,2.95,3.55,over=0.02,mat="accent" if i%2==0 else "trim")
    s.B.roof_quad("accent",(s.T(7.6,-3.4),3.55),(s.T(10.05,-0.95),3.55),
                  (s.T(11.1,-0.5),2.95),(s.T(8.05,-4.45),2.95))  # chamfer awning
    for i in range(9):                                    # exterior stair, south wall
        s.box(1.4+i*0.34,1.74+i*0.34,-4.2,-3.45,0,0.4+i*0.38,"trim")
    s.box(4.5,5.6,-4.2,-3.45,3.55,3.75,"trim")            # stair landing
def openings(s):
    E=((10.05,-0.95),(10.05,3.4)); S=((-10.05,-3.4),(7.6,-3.4))
    N=((10.05,3.4),(-10.05,3.4)); W=((-10.05,3.4),(-10.05,-3.4))
    D=((7.6,-3.4),(10.05,-0.95))                          # chamfered corner entrance
    s.win(D,0.5,1.5,0.1,3.2,"door"); s.steps(D,0.5,w=2.2,top=0.25,n=2)
    for t in (0.28,0.72): s.win(E,t,1.7,0.55,3.3)         # east storefront glazing
    s.win(S,(5.8+10.05)/17.65,3.0,0.55,3.3)               # south storefront glazing
    for u in (-8.4,-5.6,-2.8,0.0,2.8,8.4):                # regular upper windows, south
        s.win(S,(u+10.05)/17.65,1.05,4.5,6.8)
    s.win(S,(5.05+10.05)/17.65,1.0,3.75,6.1,"door")       # upper door at stair landing
    for u in (-8.4,-5.6,-2.8,0.0,2.8,5.6,8.4): s.win(N,(10.05-u)/20.1,1.05,4.5,6.8)
    for u in (-6.0,0.0,6.0): s.win(N,(10.05-u)/20.1,1.05,1.0,3.1)
    for u in (-7.5,-4.0,-0.5): s.win(S,(u+10.05)/17.65,1.0,1.0,3.0)
    for t in (0.3,0.7): s.win(E,t,1.0,4.5,6.8); s.win(W,t,1.0,4.5,6.8)
def refinement(s):
    for i in range(len(POLY)):                            # bands follow chamfer
        p,q=POLY[i],POLY[(i+1)%len(POLY)]
        s.seg(p,q,3.55,3.9,mat="trim",off=0.10)           # sign band
        s.seg(p,q,6.95,7.22,mat="trim",off=0.15)          # corbelled cornice
        s.seg(p,q,EAVE,TOTAL,mat="wall",off=0.10)         # parapet
        s.seg(p,q,TOTAL-0.22,TOTAL,mat="trim",off=0.17)
    s.rail(((1.4,-4.2),(4.5,-4.2)),3.75,4.55,n=8)         # stair rail (landing level)

def build():
    s=_sculptor(); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 'Eave 7.4 m, total 8.3 m; held pending re-judge (stage 5).')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
                      extras={"held":True,"stage":5,"status":"held-pending-re-judge"}))
