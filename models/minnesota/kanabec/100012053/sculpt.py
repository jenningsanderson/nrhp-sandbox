#!/usr/bin/env python3
"""Coin School (100012053), 805 Forest Avenue West, Mora.
Evidence: One-story frame schoolhouse, 1899 front-gabled one-room + 1911 side-gabled rear addition = T plan, cross-gabled; relocated 1995 to Kanabec History Center, facade now east; poured-concrete foundation; wood lap siding, corner boards; east shed-roof vestibule/coat/restroom with centered door, gabled wall-dormer hood with fanlight-like ornament, square fixed windows flanking; three-section belfry piercing main gable above vestibule, deck-on-hip caps, pyramidal convex top, open arched top section with bell+railing; south 1899 side six 1/1 double-hung + clerestory; 1911 south three square fixed + gable louver; west seven 1/1; north louver+attic door, shed vestibule in north ell; asphalt shingle roofs, boxed cornices. MN nomination Section 7 read (NPS not digitized).
MATCH: Score 90.0 point-in-footprint, 190.5m2, margin 90; T/notched outline 19.4x11.1m fits cross-gabled plan. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100012053"; NAME="Coin School"; GERS="0bb8ff91-2ad1-476b-a209-0025d92c2ae9"
ANG=0.0; EAVE=4.2; TOTAL=8.6
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.28, 0.27, 0.28, 1]; ACCENT=[0.2, 0.22, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-93.30811367,45.87376570)
FOOTPRINTS=[
 {'gersId': '0bb8ff91-2ad1-476b-a209-0025d92c2ae9', 'version': 2, 'outline': [[-93.3081333, 45.873746], [-93.3079794, 45.8737442], [-93.3079774, 45.8738245], [-93.3082278, 45.8738274], [-93.3082303, 45.8737266], [-93.3081338, 45.8737255], [-93.3081333, 45.873746]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000bf93bb74b85357c06281afe8d6ef4640deb53aefb55357c0eb0896d9d6ef46400e3ad7e6b55357c0c6f8307bd9ef4640f42d1801ba5357c0a3ac8493d9ef4640b988940bba5357c09852f245d6ef4640b372d476b85357c03317b83cd6ef4640bf93bb74b85357c06281afe8d6ef4640",-93.30811367,45.87376570)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-1.0,7.6,-4.0,4.4,0,EAVE)  # 1899 block
    s.roof_gable(-1.0,7.6,-4.0,4.4,EAVE,6.6,axis='u')
    s.walls(-9.3,-1.0,-4.4,6.8,0,EAVE)  # 1911 rear addition
    s.roof_gable(-9.3,-1.0,-4.4,6.8,EAVE,6.4,axis='v')
    s.walls(7.6,9.8,-2.6,2.6,0,3.1)  # east vestibule
    s.roof_shed_u(7.6,9.8,-2.6,2.6,4.0,3.1)
    # Stage 2: openings/features
    F=((9.8,-2.6),(9.8,2.6)); S1=((7.6,-4.0),(-1.0,-4.0)); S2=((-1.0,-4.4),(-9.3,-4.4)); W=((-9.3,-4.4),(-9.3,6.8)); N2=((-9.3,6.8),(-1.0,6.8)); N1=((-1.0,4.4),(7.6,4.4))
    s.win(F,0.5,1.05,0.15,2.5,'door')
    for t in (0.14,0.86): s.win(F,t,0.75,1.5,2.3)
    for i in range(6): s.win(S1,0.12+i*0.15,0.85,1.15,3.15)  # six 1/1 south 1899
    for t in (0.25,0.5,0.75): s.win(S2,t,0.8,1.6,2.45)  # three square fixed 1911 south
    for i in range(7): s.win(W,0.1+i*0.133,0.85,1.15,3.15)  # seven 1/1 west
    s.win(N1,0.35,0.85,1.15,3.15); s.win(N1,0.85,0.7,2.5,3.2)
    s.win(S2,0.5,0.6,4.9,5.7,'arch'); s.win(N2,0.5,0.6,4.9,5.7,'arch')  # gable louvers
    # Stage 3: materials/refinement
    # three-section belfry above vestibule piercing front gable
    s.box(6.4,8.0,-0.85,0.85,4.6,6.1,mat='wall'); s.pyramid(7.2,0,1.0,1.05,6.1,6.55)
    s.box(6.65,7.75,-0.6,0.6,6.45,7.35,mat='wall'); s.pyramid(7.2,0,0.75,0.8,7.35,7.7)
    s.box(6.85,7.55,-0.42,0.42,7.6,8.25,mat='accent')  # open bell stage (dark)
    s.pyramid(7.2,0,0.58,0.62,8.25,TOTAL)
    s.dormer(9.8,0,'E',3.05,w=1.2,h=0.8,depth=0.7)  # gabled hood over door
    s.band(-9.3,7.6,-4.4,4.4,3.95,4.2,mat='trim')
    s.box(-9.4,9.9,-4.5,6.9,-0.05,0.4,mat='accent')  # concrete foundation
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 8.6m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF / MN SHPO nomination")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
