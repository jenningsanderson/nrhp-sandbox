#!/usr/bin/env python3
"""Santa Clara Tithing Company (3105 Santa Clara Dr., Santa Clara).
Evidence: c.1902 one-story sandstone/limestone granary raised foundation, corrugated metal gable roof, 18x20 ft two levels, lower below grade stairwell south, single upper window south, basement windows E/W, upper door east ~2 ft above grade. Photo p.1 viewed (stone gable).
MATCH: Name exact, 1.8 m, score 88.2, 29 m2 (documented 18x20 ft=33 m2). Accepted. Duplicate candidate for Leavitt rejected there by named reassignment.
Frame u at ANG from east; anchor = footprint ring vertex-mean, never NRHP
point [-113.65569346799998, 37.13277324400008]. No procedural generator; explicit dimensions above.
Unseen elevations follow documented bay rhythm. Photos p.1 viewed."""
import math, sys
from pathlib import Path
REF="98001460"; NAME='Santa Clara Tithing Company'; GERS="ffd84317-fadb-4baa-b5ea-bb4538ce619a"
ANG=87.9; EAVE=3.2; TOTAL=5.2
WALL=[0.66, 0.54, 0.42, 1]; ROOF=[0.62, 0.62, 0.6, 1]; ACCENT=[0.08,0.12,0.16,1]; TEXTURE="ashlar"
ANCHOR=(-113.65565903, 37.13273235)
FOOTPRINTS=[
 {'gersId': 'ffd84317-fadb-4baa-b5ea-bb4538ce619a', 'version': 1, 'outline': [[-113.6556902, 37.1327083], [-113.6556301, 37.1327066], [-113.6556279, 37.1327564], [-113.6556879, 37.1327581], [-113.6556902, 37.1327083]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b15307d4f6695cc03134e895fc9042407c71f3d7f5695cc04f7ba587fc9042401736b9cef5695cc0d72a6629fe90424082b861caf6695cc0b9e3a837fe904240b15307d4f6695cc03134e895fc904240",-113.65565903,37.13273235)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
# documented building within trace (shrink fractions 0.97,0.97)
A0=CU-Wd*0.97/2; A1=CU+Wd*0.97/2; B0=CV-Dp*0.97/2; B1=CV+Dp*0.97/2
def build():
    if not getattr(Builder,'_wa2_panelized',False):
        install_panelization(Builder,[True,0.9]); Builder._wa2_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # Stage 1: footprint lock + massing/roof
    s.box(A0-0.15,A1+0.15,B0-0.15,B1+0.15,0,0.8,mat='trim')  # foundation
    s.walls(A0,A1,B0,B1,0.8,3.2)
    s.roof_gable(A0,A1,B0,B1,3.2,5.2,axis='u',over=0.5)
    # Stage 2: identity - openings, porch, signature features
    W(((A0,B1),(A1,B1)),[0.5],0.95,1.4,2.6,'rect')  # W windows
    W(((A0,B1),(A0,B0)),[0.5],0.95,1.4,2.6,'rect')  # S windows
    W(((A1,B0),(A1,B1)),[0.5],0.95,1.4,2.6,'rect')  # N windows
    W(((A1,B0),(A0,B0)),[0.5],1.1,0.8,2.4000000000000004,'door')  # front door(s) E
    # Stage 3: materials/refinement - trim bands, steps
    s.band(A0,A1,B0,B1,2.8800000000000003,3.2,mat='trim',off=0.09)  # eave cornice/frieze
    s.band(A0,A1,B0,B1,0.8,1.08,mat='trim',off=0.07)  # water table
    s.steps(((A1,B0),(A0,B0)),0.5,w=2.2,top=0.8,n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.2 m ridge 5.2 m from documented stories/photo proportions; Overture height None.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
