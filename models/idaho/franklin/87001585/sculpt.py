#!/usr/bin/env python3
"""Franklin County Courthouse (87001585), 39 W. Oneida, Preston, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche1-5).
1939 WPA Art Deco courthouse, detached rectangular plan on raised basement, three stories, concrete with white paint/sand veneer, flat roof, front (south) eleven bays: centered entrance flanked by five window bays each side, wider corner bays with windows behind concrete grillwork, multi-light industrial steel sash separated by fluted outset concrete pilasters, inset third story with several round windows, grand concrete steps from both sides to landing then wide steps to single front door. Photo 1 (south front) viewed.
MATCH: Chosen 0449e750 named 'Franklin County Sheriff' (courthouse/sheriff complex), corrected score 54.2, dist 3.2 m, area 604.2 m2, 36.4x25.4 m incl. north-east wing; margin over next candidate (19.4).
Anchor = footprint ring vertex-mean, never NRHP point. Frame ANG=0: u=east, v=north (m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87001585"; NAME="Franklin County Courthouse"; GERS="0449e750-4b70-44f2-b06c-01510411a665"
ANG=0.0; EAVE=11.0; TOTAL=13.5
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.5, 0.48, 0.45, 1]; ACCENT=[0.65, 0.6, 0.52, 1]; TEXTURE="stucco"
ANCHOR=(-111.87819705, 42.095934167)
FOOTPRINTS=[
 {'gersId': "0449e750-4b70-44f2-b06c-01510411a665", 'version': 1, 'outline': [[-111.8779682, 42.09583], [-111.8779697, 42.0959756], [-111.8780539, 42.0959752], [-111.8780548, 42.0960578], [-111.8781787, 42.0960571], [-111.8781778, 42.0959668], [-111.8782807, 42.0959662], [-111.8782803, 42.0959323], [-111.8784087, 42.0959316], [-111.8784078, 42.0958443], [-111.8782921, 42.0958449], [-111.8782919, 42.0958282], [-111.8779682, 42.09583]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000647b88a130f85bc0e3fc4d28440c45404018d3a730f85bc0649bafed480c45400428fc0832f85bc0109d54ea480c45402286c20c32f85bc04ac33a9f4b0c4540ce226f1434f85bc039865b994b0c4540b0c4a81034f85bc03ac0dda3480c454050cd40c035f85bc0bd42d59e480c4540264e93be35f85bc0a6907582470c454066c11fd937f85bc09453967c470c4540496359d537f85bc0070143a0440c4540737511f035f85bc0847e4ba5440c4540deb53aef35f85bc06c843419440c4540647b88a130f85bc0e3fc4d28440c4540",-111.87819705,42.095934167)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-17.48,18.9,-11.71,13.67
SEG_S=((U0,V0),(U1,V0)); SEG_N=((U1,V1),(U0,V1)); SEG_E=((U1,V0),(U1,V1)); SEG_W=((U0,V1),(U0,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,3.6,0,9.2)
    s.walls(1.5,11.8,3.6,V1,0,9.2)
    s.walls(U0+3.2,U1-3.2,V0+2.6,3.6,9.2,EAVE)
    s.box(U0,U1,V0,3.6,9.05,9.35,mat="roof")
    s.box(1.5,11.8,3.6,V1,9.05,9.35,mat="roof")
    s.box(U0+3.2,U1-3.2,V0+2.6,3.6,EAVE-0.15,EAVE+0.15,mat="roof")
    for i in range(11):
        t=(i+0.5)/11
        if i!=5:
            s.win(SEG_S,t,1.55,2.2,5.1); s.win(SEG_S,t,1.55,5.9,8.6)
    s.win(SEG_S,0.5,1.9,1.35,4.6,"door")
    for i in range(7): s.win(((U0+3.2,V0+2.6),(U1-3.2,V0+2.6)),(i+0.5)/7,0.85,9.75,10.6,"disc")
    for t in (0.2,0.4,0.6,0.8):
        s.win(SEG_E,t,1.4,2.2,5.1); s.win(SEG_E,t,1.4,5.9,8.6)
        s.win(SEG_W,t,1.4,2.2,5.1); s.win(SEG_W,t,1.4,5.9,8.6)
    for t in (0.25,0.5,0.75):
        s.win(((1.5,V1),(11.8,V1)),t,1.4,2.2,5.1); s.win(((1.5,V1),(11.8,V1)),t,1.4,5.9,8.6)
    s.band(U0,U1,V0,3.6,0,1.35,mat="accent",off=0.09)
    s.band(U0,U1,V0,3.6,8.75,9.2,mat="trim",off=0.1)
    for i in range(12):
        u=U0+(U1-U0)*i/11; s.box(u-0.28,u+0.28,V0-0.22,V0+0.02,1.35,9.2,mat="trim")
    s.box(-3.4,3.4,V0-2.6,V0,0,1.35,mat="accent")
    s.steps(SEG_S,0.5,w=5.2,top=1.35,n=6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 13.5m from nomination form, story count and photo proportion; Overture height not available.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
