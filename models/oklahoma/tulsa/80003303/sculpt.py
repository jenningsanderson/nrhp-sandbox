#!/usr/bin/env python3
"""Mayo Hotel (80003303), 115 W. 5th St., Tulsa.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok7-3), except where noted. Mayo Hotel, 18-story Sullivanesque tower, brick shaft with paired windows/balconies, two-story Doric-columned stone base with arched openings + balustrade, ornate cornice/crown, flat roof; photos south/west + base detail.
MATCH: score 63.1 dist 1.9m area 1695 name exact height 76.8m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -66.8deg from east; model rect u[-27.87,18.53] v[-22.01,21.74] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80003303"; NAME='Mayo Hotel'; GERS="c3361543-0a31-4378-affe-a469919b360d"
ANG=-66.82; EAVE=62; TOTAL=70
U0,U1,V0,V1=-27.87,18.53,-22.01,21.74
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.84, 0.8, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-95.99221658,36.15102081)
FOOTPRINTS=[
 {'gersId': 'c3361543-0a31-4378-affe-a469919b360d', 'version': 4, 'outline': [[-95.9925637, 36.1511742], [-95.9923648, 36.1507964], [-95.9921868, 36.1508587], [-95.9921824, 36.1508504], [-95.9920941, 36.1508812], [-95.9920985, 36.1508895], [-95.9919176, 36.1509526], [-95.9921144, 36.151324], [-95.9922813, 36.1512676], [-95.9921564, 36.1510267], [-95.9922566, 36.1509929], [-95.9923824, 36.1512355], [-95.9925637, 36.1511742]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000098ace52986ff57c0de7f1aad59134240e76ca6e782ff57c0612de34b4d134240776110fd7fff57c096687f564f134240adea9bea7fff57c0554bdf104f1342407e8340787eff57c066ca3d135013424048fab48a7eff57c0a7e7dd5850134240ea14f5937bff57c0821f306a52134240017965cd7eff57c0ca8cb7955e134240acfb6c8981ff57c0e27899bc5c13424018a18e7d7fff57c052a9c8d7541342405f8fd32181ff57c0cfb63fbc531342401048783183ff57c0423f53af5b13424098ace52986ff57c0de7f1aad59134240",-95.99221658,36.15102081)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+4,U1-4,V0+4,V1-4,0,EAVE); s.box(U0+4,U1-4,V0+4,V1-4,EAVE,EAVE+0.7,mat='roof'); s.walls(U0,U1,V0,V1,0,9)
    [s.win(F,t,1.3,h,h+1.9) for t in (0.14,0.26,0.38,0.5,0.62,0.74,0.86) for h in range(11,60,3)]; [s.win(Rt,t,1.3,h,h+1.9) for t in (0.15,0.32,0.49,0.66,0.83) for h in range(11,60,3)]; [s.win(F,t,2.0,0.4,7.5,'arch') for t in (0.14,0.3,0.5,0.7,0.86)]
    [s.column(U0+(U1-U0)*t,V1+0.5,0,8.2,0.34,mat='trim') for t in (0.06,0.22,0.38,0.62,0.78,0.94)]; s.band(U0,U1,V0,V1,8.4,9.2,mat='trim',off=0.12); s.band(U0+4,U1-4,V0+4,V1-4,60.2,62.0,mat='trim',off=0.14); s.walls((U0+U1)/2-7,(U0+U1)/2+7,(V0+V1)/2-6,(V0+V1)/2+6,62,68)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 62m/total 70m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
