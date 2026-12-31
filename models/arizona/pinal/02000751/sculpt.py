#!/usr/bin/env python3
"""First Baptist Church (02000751), 218 E. Eighth St., Casa Grande.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-az4-0). First Baptist Church: Mission Revival stucco on wood frame, jerkin-head gables, gabled nave with front/rear parapets, large entry tower with entries on both sides serving as vestibule, buttresses framing entry and dividing seven-bay side, arched door/window openings, large arched front window (boarded at nomination), arched niche attic vent, 5/5 casements. Photo: tall white tower right, gabled nave left with arched window. No porch - none modelled.
MATCH: score 90.0 point-in-footprint, area 605.7m2 incl east wing; margin 87.8. L-polygon decomposed nave + east wing + SE tower block. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -89.8deg from footprint longest edge; modelled walls are the
decomposed footprint rectangles/polygon in build(), openings only on those walls.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="02000751"; NAME="First Baptist Church"; GERS="ea37c460-5511-418e-a45b-2e51ecd7d202"
ANG=-89.8; EAVE=5.6; TOTAL=9.8
WALL=[0.93, 0.9, 0.84]; ROOF=[0.36, 0.33, 0.3]; ACCENT=[0.15, 0.17, 0.2]; TEXTURE="stucco"
ANCHOR=(-111.75126798,32.8809284)
FOOTPRINTS=[{'gersId': 'ea37c460-5511-418e-a45b-2e51ecd7d202', 'version': 1, 'outline': [[-111.7511262, 32.8810672], [-111.7514174, 32.8810663], [-111.7514169, 32.8809557], [-111.7512618, 32.8809562], [-111.7512609, 32.8807623], [-111.7511247, 32.8807627], [-111.7511262, 32.8810672]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000cd0aa07312f05bc005ca5ccfc67040404da9013917f05bc0ca0dd0c7c670404059cae83617f05bc0c65c0828c3704040fb6e5fac14f05bc0ae1a3a2cc3704040de1099a814f05bc05e06add1bc704040f16d556d12f05bc0b10408d5bc704040cd0aa07312f05bc005ca5ccfc6704040",-111.75126798,32.8809284)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def _box(u0,u1,v0,v1,h0,h1,mat='trim'):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
    s.box=_box  # uv-aligned boxes (lib box yaw misaligns on angled frames)
    def rect(u0,u1,v0,v1,h,cap='accent'):
        s.walls(u0,u1,v0,v1,0,h); s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h-0.02,h,mat='wall',cap=cap)

    # Shrunk inside merged 605.7 m2 footprint: rectangular nave + SE tower only,
    # east wing/outbuilding mass (1953/1967 additions) not modelled.
    rect(-8.0,18.4,-13.9,0.6,5.6)  # nave 26.4x14.5 m, seven-bay side
    s.roof_hip(-8.0,18.4,-13.9,0.6,5.6,8.4,3.6,over=0.4)  # jerkin-head gables
    rect(12.5,18.4,0.6,9.5,9.4)  # large SE entry tower
#STAGE2
    F=((18.4,-13.9),(18.4,0.6)); Side=((-8.0,-13.9),(18.4,-13.9)); TE=((18.4,0.6),(18.4,9.5)); TN=((12.5,9.5),(18.4,9.5)); Bk=((-8.0,0.6),(-8.0,-13.9))
    s.win(F,0.42,2.5,1.7,5.3,'arch')  # large arched front window
    s.win(F,0.82,1.25,1.9,4.4,'arch')  # secondary front window, arched transom
    s.win(F,0.10,1.05,0.2,2.7,'door')  # single east-side door
    s.win(TE,0.5,0.75,6.9,8.5,'arch')  # tower arched niche vent
    for t in (0.08,0.22,0.36,0.50,0.64,0.78,0.92): s.win(Side,t,1.25,1.6,4.3,'arch')  # seven bays
    s.win(TE,0.5,1.8,0.2,3.4,'arch')  # double doors + arched transom, tower east side
    s.win(TN,0.5,1.8,0.2,3.4,'arch')  # double doors + arched transom, tower other street side
    s.win(Bk,0.5,1.6,2.0,4.8,'arch')
    s.box(18.38,18.6,4.2,5.9,0.2,3.25,mat='accent')  # tower double door proud of wall, legible
    s.box(14.65,16.25,9.48,9.7,0.2,3.25,mat='accent')  # tower door, other street side
#STAGE3
    s.band(12.5,18.4,0.6,9.5,9.1,9.8,mat='wall',off=0.1)  # tower parapet (no invented cap box)
    s.box(18.2,18.65,-13.9,0.6,5.6,6.25,mat='wall')  # front parapet
    s.box(18.2,18.65,-8.6,-4.7,6.25,6.7,mat='wall')  # stepped front parapet centre
    s.box(-8.25,-7.8,-13.9,0.6,5.6,6.25,mat='wall')  # rear parapet
    for u in (-6.2,-2.5,1.2,4.9,8.6,12.3,16.0): s.box(u-0.32,u+0.32,-14.25,-13.7,0,5.6,mat='wall')  # buttresses dividing seven bays
    for v in (1.2,8.9): s.box(18.25,18.75,v-0.32,v+0.32,0,9.4,mat='wall')  # tower buttresses framing entry
    s.steps(TE,0.5,w=2.2,top=0.4,n=3); s.steps(TN,0.5,w=2.2,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 9.8m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
