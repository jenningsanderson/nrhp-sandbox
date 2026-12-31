#!/usr/bin/env python3
"""Sherburne, Henry, House (72000087), The Hill (62 Deer St.), Portsmouth.
Evidence: NPS Text Section 7 + Photos viewed. 1766-70 2-story (2.5 with dormers) wood-frame Georgian, steep hipped roof, 3 front gabled dormers 6/6 sash, heavy block modilion cornice, 5-bay front, scrolled-pediment doorway (last in NH in situ) with fanlight, bay window inserted west end wall, internal chimneys behind ridge, rear ell, clapboard (photo light siding).
MATCH assumptive identity_held: generic NRHP point shared by all Hill houses; REJECTED candidate fbb0de7f 430m2 north across Deer St (wrong identity/size) and 1e08d645 89m2 office square. Chosen 656e0c33 158m2 (from county footprint pool, Whidden tranche candidates) at 62 Deer St geocode 43.07876,-70.76030 inside it, west side of Hill facing Deer/Russell, Overture height 8.76m matches hip total; area includes ell/merged edge, flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 37.5deg.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="72000087"; NAME="Sherburne, Henry, House"; GERS="656e0c33-b0cd-4e37-8cda-90cc459b8bfc"
ANG=37.5; EAVE=5.9; TOTAL=9.0
WALL=[0.89, 0.85, 0.77, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.45, 0.3, 0.25, 1]; TEXTURE="clapboard"
ANCHOR=(-70.76031041666667,43.0787316)
FOOTPRINTS=[
 {'gersId': '656e0c33-b0cd-4e37-8cda-90cc459b8bfc', 'version': 2, 'outline': [[-70.7604373, 43.0787504], [-70.760321, 43.0786463], [-70.7602528, 43.078687], [-70.7602954, 43.0787251], [-70.7602411, 43.0787574], [-70.7603149, 43.0788234], [-70.7604373, 43.0787504]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000268a3501abb051c001463c7e148a4540925d6919a9b051c0c839fb14118a4540512c5cfba7b051c068cf656a128a4540279309aea8b051c0eaef00aa138a4540ce6449caa7b051c0b4a8f4b8148a4540568ad3ffa8b051c06b949ae2168a4540268a3501abb051c001463c7e148a4540",-70.76031041666667,43.0787316)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.5,6.0,-4.2,4.3,0,EAVE)
    s.roof_hip(-6.5,6.0,-4.2,4.3,EAVE,TOTAL,3.4,over=0.4)
    s.walls(-4.5,1.5,4.3,7.8,0,4.6)
    s.roof_shed_v(-4.5,1.5,4.3,7.8,5.2,4.6,over=0.25)
    F=((-6.5,-4.2),(6.0,-4.2)); Bk=((6.0,4.3),(-6.5,4.3)); Lf=((-6.5,4.3),(-6.5,-4.2)); Rt=((6.0,-4.2),(6.0,4.3))
    for t in (0.12,0.31,0.69,0.88):
        s.win(F,t,0.95,1.0,3.0); s.win(F,t,0.95,3.8,5.5)
    s.win(F,0.5,1.25,0.35,3.2,'arch'); s.win(F,0.5,0.95,3.8,5.5)
    for t in (0.3,0.7):
        s.win(Bk,t,0.9,1.0,3.0); s.win(Bk,t,0.9,3.8,5.5)
        s.win(Rt,t,0.9,1.0,3.0); s.win(Rt,t,0.9,3.8,5.5)
    s.win(Lf,0.5,1.6,0.9,3.4)
    # stage-5: glazed gabled dormer fronts (correct 'S' face), bay glazing, modilions, scrolled pediment
    for u in (-4.0,-0.25,3.5): s.dormer(u,-4.05,'S',6.15,w=1.05,h=1.45,depth=1.55)
    s.chimney(-3.6,1.2,7.8,10.0,w=1.05,mat='accent'); s.chimney(3.2,1.2,7.8,10.0,w=1.05,mat='accent')
    s.band(-6.5,6.0,-4.2,4.3,5.55,5.9,mat='trim',off=0.11)
    s.band(-6.5,6.0,-4.2,4.3,0,0.5,mat='accent',off=0.05)
    s.brackets(F,5.55,n=14)  # heavy block modilion cornice
    s.win(F,0.5,1.05,3.28,3.95,'arch')  # fanlight over door
    for u in (-1.05,0.55): s.win(((-6.5,-4.32),(6.0,-4.32)),(u+6.5)/12.5,0.42,3.95,4.37,'disc',mat='trim')  # pediment scrolls
    s.box(-1.3,-0.45,-4.5,-4.2,4.3,4.48,mat='trim'); s.box(-0.05,0.8,-4.5,-4.2,4.3,4.48,mat='trim')  # broken scrolled pediment
    s.box(-7.05,-6.5,-1.1,1.1,0.7,3.5,mat='wall')  # west bay window, glazed below
    s.win(((-7.05,-1.1),(-7.05,1.1)),0.5,1.5,1.0,3.2); s.win(((-7.05,1.1),(-6.5,1.1)),0.5,0.4,1.0,3.2); s.win(((-6.5,-1.1),(-7.05,-1.1)),0.5,0.4,1.0,3.2)
    s.box(-7.15,-6.4,-1.25,1.25,3.5,3.68,mat='trim')
    s.steps(F,0.5,w=1.8,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.9/total 9.0m from 2-story+dormer photo proportion; Overture height 8.76m corroborates total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
