#!/usr/bin/env python3
"""Perry, Ivory, Homestead (83004061), Corner Valley and Dooe Rds., Dublin.
Evidence read/viewed: NPS nomination Text (Dublin MRA inventory form) + Photos PDF, cache-cheshire-7. Frame extended-plan clapboarded house: late-Georgian main block, standard 5-bay facade, 12/12 windows, central transomed doorway with pilasters and heavy cornice, 2 inside chimneys, slate roof; originally c.1767 1.5-story Cape, 2nd floor added c.1820; 1.5-story ell to rear converted from sheds. Facing west on corner lot. Photo 1 viewed: weathered clapboard 2-story main block, 5-bay front, lower ell extending right/rear.
MATCH: Chosen 30463735 v4 score5.2 dist34.8m area245.3m2; second candidate 7f450e9d 39.9m/91.8m2 rejected as too small for main+ell (likely outbuilding). 25-50m band, convergence: large L/stepped footprint fits extended-plan main-plus-rear-ell at Valley/Dooe corner. Assumptive identity_held. Anchor = footprint ring vertex-mean, never NRHP point [-71.99985492499997, 42.877244165000036].
Frame: u east, v north (ANG=0), explicit dimensions inside footprint outline.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83004061"; NAME="Perry, Ivory, Homestead"; GERS="30463735-2981-4ff5-b6c0-ba6e4ea5dd40"
ANG=0.0; EAVE=5.8; TOTAL=8.6
WALL=[0.84, 0.82, 0.76, 1]; ROOF=[0.36, 0.35, 0.34, 1]; ACCENT=[0.34, 0.21, 0.17, 1]; TEXTURE="clapboard"  # renovated pale clapboard, slate, brick chimneys/dark sash; TEXTURE="clapboard"
ANCHOR=(-72.0003461, 42.8774830)
FOOTPRINTS=[{'gersId': '30463735-2981-4ff5-b6c0-ba6e4ea5dd40', 'version': 4, 'outline': [[-72.0004859, 42.8775669], [-72.0004846, 42.8774863], [-72.0003172, 42.8774878], [-72.0003157, 42.8773934], [-72.0002352, 42.8773942], [-72.000238, 42.8775691], [-72.0004859, 42.8775669]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000fc2603f6070052c0abc6b71c54704540b4498ff0070052c0129898785170454015e86e32050052c0cad12d8551704540394b242c050052c0f65c4b6d4e704540b71380da030052c09c5901744e704540da8d3ee6030052c0763d2c2f54704540fc2603f6070052c0abc6b71c54704540",-72.0003461,42.8774830)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-10.8,1.8,0.8,9.0,0,EAVE)  # main block, 5-bay front south in model frame
    s.roof_gable(-10.8,1.8,0.8,9.0,EAVE,TOTAL,axis='u',over=0.35)
    # 1.5-story rear ell only, subordinate; the former SE shed range
    # (invented, likely a merged outbuilding) is removed
    s.walls(1.8,6.4,1.2,8.4,0,3.0)
    s.roof_gable(1.8,6.4,1.2,8.4,3.0,5.2,axis='v',over=0.3)
    F=((-10.8,0.8),(1.8,0.8))
    for u in (-9.3,-6.9,-2.1,0.3): s.win(F,(u+10.8)/12.6,0.95,0.95,2.85); s.win(F,(u+10.8)/12.6,0.95,3.7,5.5)
    s.win(F,(-4.5+10.8)/12.6,1.2,0.15,2.95,'door'); s.win(F,(-4.5+10.8)/12.6,0.95,3.7,5.5)
    W=((-10.8,9.0),(-10.8,0.8))
    for t in (0.3,0.7): s.win(W,t,0.9,1.0,2.8); s.win(W,t,0.9,3.7,5.4)
    Bk=((1.8,9.0),(-10.8,9.0))
    for u in (-8.5,-4.5,-0.5): s.win(Bk,(1.8-u)/12.6,0.9,1.0,2.8); s.win(Bk,(1.8-u)/12.6,0.9,3.7,5.4)
    EF=((1.8,1.2),(6.4,1.2))
    for u in (3.0,4.6): s.win(EF,(u-1.8)/4.6,0.8,0.9,2.45)
    EE=((6.4,8.4),(6.4,1.2))
    for t in (0.25,0.55,0.85): s.win(EE,t,0.8,0.9,2.45)
    s.chimney(-7.5,4.9,7.6,9.3,w=0.85,mat='accent'); s.chimney(-1.5,4.9,7.6,9.3,w=0.85,mat='accent')  # 2 inside brick chimneys
    s.band(-10.8,1.8,0.8,9.0,5.5,5.8,mat='trim',off=0.08)
    s.box(-5.35,-3.65,0.45,0.82,2.95,3.25,mat='trim')  # doorway cornice
    s.box(-5.3,-5.12,0.5,0.82,0.15,2.95,mat='trim'); s.box(-3.88,-3.7,0.5,0.82,0.15,2.95,mat='trim')  # pilasters
    s.steps(F,(-4.5+10.8)/12.6,w=1.9,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.8m/total 8.6m main (ell 3.4/6.0m) from 2-story form + photo; Overture height 6.15m not used as ridge.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
