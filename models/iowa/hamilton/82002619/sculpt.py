#!/usr/bin/env python3
"""Webster City Post Office, Webster City (82002619). Evidence: 1909 Beaux-Arts, James Knox Taylor / Charles E. Atkinson; one-story, square in shape, SW corner Willson Ave & First St, set back both streets; cut-stone walls running bond, stone frieze/cornice/solid railing around Mansard roof, lucarnes in hipped mansard (asphalt, orig. slate), stepped window openings with carved scrolls, main entrance at diagonal cut at NE corner facing intersection with arched eagle plaque (nomination Section 7 via NPS indexed text; pdfhost 503, photos not viewed).
Match: Assumptive nearest 8.0 m NE of outline = exactly the diagonal NE entrance corner; outline 21.8x18.6 m square-ish one-story mass fits, north candidate 1321 m2 rejected as oversize neighbour. Rectangle has no diagonal NE cut, held wrong-shape; anchor unverified.
u east, v north (axis-aligned outline). Anchor = footprint ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage-5 fix (2026-12-31, photos now cached/viewed): true diagonal NE corner cut (polygon walls/bands), steep bell mansard with enlarged lucarnes behind stone railing, diagonal entrance with arch plaque/flanking windows/steps, rear south loading canopy on posts; footprint rectangle still lacks the cut, held wrong-shape."""
FOOTPRINTS=[
 {'gersId': '19604a2b-32c2-421c-b4b0-338186578151', 'version': 2, 'outline': [[-93.8197362, 42.4683454], [-93.8197361, 42.4681775], [-93.8194727, 42.4681776], [-93.8194728, 42.4683455], [-93.8197362, 42.4683454]]},
]
import math, sys
from pathlib import Path
REF="82002619"; NAME='Webster City Post Office'; GERS="19604a2b-32c2-421c-b4b0-338186578151"
ANG=0; EAVE=5.2; TOTAL=9.0
WALL=[0.78, 0.74, 0.66, 1]; ROOF=[0.32, 0.33, 0.35, 1]; ACCENT=[0.2, 0.26, 0.32, 1]; TEXTURE="stone"
ANCHOR=(-93.81960445,42.46826150)
WKB="010300000001000000050000003a96d28e767457c0b31df8bdf23b45407036678e767457c08d9c853ded3b4540c09d9f3d727457c0215c5c3eed3b45408afd0a3e727457c048ddcebef23b45403a96d28e767457c0b31df8bdf23b4540"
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

POLY=[(-10.9,-9.3),(10.9,-9.3),(10.9,4.6),(6.2,9.3),(-10.9,9.3)]  # NE corner cut on diagonal
def massing(s):
    s.prism(POLY,0,EAVE,mat="wall")                       # one-storey cut-stone block, diagonal NE
    s.B.mansard_poly([s.T(u,v) for u,v in POLY],EAVE,8.4,1.7,mat="roof",bell=True)  # steep mansard
    s.roof_hip(-9.0,9.0,-7.4,7.4,8.4,TOTAL,inset=3.0,over=0.1)  # shallow upper hip
    s.box(-8.0,8.0,-12.6,-9.3,3.9,4.15,"roof")            # rear (south) loading canopy
    for u in (-7.5,-3.75,0,3.75,7.5): s.column(u,-12.3,0,3.9,r=0.14)
def openings(s):
    N=((6.2,9.3),(-10.9,9.3)); E=((10.9,-9.3),(10.9,4.6))
    S=((-10.9,-9.3),(10.9,-9.3)); W=((-10.9,9.3),(-10.9,-9.3))
    for u in (-8.4,-5.2,-2.0,1.2,4.4): s.win(N,(6.2-u)/17.1,1.25,1.15,4.2)   # regular tall sash
    for v in (-6.8,-3.6,-0.4,2.8): s.win(E,(v+9.3)/13.9,1.25,1.15,4.2)
    for u in (-8.0,-4.8,4.8,8.0): s.win(S,(u+10.9)/21.8,1.25,1.15,4.2)
    s.win(S,0.5,2.6,0.1,3.4,"door")                       # loading door under canopy
    for v in (-6.4,-3.2,0.0,3.2,6.4): s.win(W,(9.3-v)/18.6,1.25,1.15,4.2)
    D=((6.2,9.3),(10.9,4.6))                              # diagonal NE entrance
    s.win(D,0.5,1.8,0.15,3.5,"door"); s.steps(D,0.5,w=3.2,top=0.5,n=3)
    s.win(D,0.5,1.2,3.8,4.7,"arch")                       # arched eagle plaque field
    for t in (0.15,0.85): s.win(D,t,1.0,1.15,4.0)         # flanking diagonal windows
    for u in (-6.0,-2.0,2.0): s.dormer(u,9.0,"N",5.55,w=1.5,h=1.9,depth=1.5)  # lucarnes
    for v in (-5.0,-1.0,3.0): s.dormer(10.6,v,"E",5.55,w=1.5,h=1.9,depth=1.5)
    for u in (-6.0,-2.0,2.0,6.0): s.dormer(u,-9.0,"S",5.55,w=1.5,h=1.9,depth=1.5)
    for v in (-5.0,0.0,5.0): s.dormer(-10.6,v,"W",5.55,w=1.5,h=1.9,depth=1.5)
def refinement(s):
    for i in range(len(POLY)):                            # bands follow diagonal cut
        p,q=POLY[i],POLY[(i+1)%len(POLY)]
        s.seg(p,q,0,0.95,mat="trim",off=0.10)             # stone foundation/waterline
        s.seg(p,q,4.45,4.85,mat="trim",off=0.11)          # frieze
        s.seg(p,q,4.85,EAVE,mat="trim",off=0.19)          # cornice
        s.seg(p,q,EAVE,5.62,mat="wall",off=0.10)          # solid stone railing
    s.chimney(0,0,8.3,9.6,w=1.0,mat="wall")

def build():
    s=_sculptor(); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 'Eave 5.2 m, total 9.0 m; held pending re-judge (stage 5).')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
                      extras={"held":True,"stage":5,"status":"held-pending-re-judge"}))
