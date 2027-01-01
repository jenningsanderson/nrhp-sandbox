#!/usr/bin/env python3
"""Christ Church--Episcopal (85001761), 310 13th St., N., Benson.
Evidence: 1879 Early Gothic Revival church 20x56 ft, gray board-and-batten, steep gabled roofs, pointed-arch stained/leaded windows, three-bay nave, small gabled apse, intersecting transepts, 56ft square entrance tower at east end (after 1966 move/180-degree turn) with flared second story, pyramidal shingled spire with flared belfry openings + cross, tripartite west apse window. Photos viewed.
MATCH: GERS f76b5d94-a877-4a4e-bdf4-e0df3fc4d582 v4 score 35.6 dist 4.4m area 270.6m2 sources ['Microsoft ML Buildings'] evidence ['dist 4.4m']. awaiting judge; footprint 270m2 inflated/merged vs 20x56ft church; documented dims modelled within it
Anchor = footprint ring vertex-mean (-95.59914549,45.31575375), never NRHP point [-95.59933798099996, 45.31574614200008].
Frame: u at -18.4deg, modelled bounds u -8.5..8.5 v -3..3 m in footprint frame.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001761"; NAME="Christ Church--Episcopal"; GERS="f76b5d94-a877-4a4e-bdf4-e0df3fc4d582"
ANG=-18.4; EAVE=4.5; TOTAL=17.1
U0,U1,V0,V1=-8.5,8.5,-3,3
WALL=[0.62, 0.62, 0.6, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.4, 0.36, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-95.59914549,45.31575375)
FOOTPRINTS=[{'gersId': 'f76b5d94-a877-4a4e-bdf4-e0df3fc4d582', 'version': 4, 'outline': [[-95.5991051, 45.3156918], [-95.5990304, 45.3156742], [-95.5989782, 45.3157834], [-95.5991349, 45.3158204], [-95.5991377, 45.3158146], [-95.5992895, 45.3158504], [-95.5993211, 45.3157843], [-95.5991606, 45.3157464], [-95.5991854, 45.3156947], [-95.599112, 45.3156773], [-95.5991051, 45.3156918]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000007ad7eabc57e657c0c54ec29668a84640d4539a8356e657c071981e0368a846401601a9a855e657c052cf27976ba846401a59e83958e657c06fb488cd6ca846403ed3a64558e657c0b74ce19c6ca8464084d558c25ae657c0da3631c96da846406013e3465be657c08d8bb49e6ba846405083b3a558e657c035eac6606aa84640674fb80d59e657c0a10216af68a8464009a9dbd957e657c077cb1f1d68a846407ad7eabc57e657c0c54ec29668a84640",-95.59914549,45.31575375)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,8.2,axis='u',over=0.35)
    s.walls(-7.2,-4.2,-6,6,0,4.2); s.roof_gable(-7.2,-4.2,-6,6,4.2,7.6,axis='v',over=0.3)
    s.walls(-10.2,U0,-2,2,0,3.8); s.roof_gable(-10.2,U0+0.5,-2,2,3.8,6.2,axis='u',over=0.25)
    s.walls(U1,11.6,-2.6,2.6,0,9.8); s.pyramid(10.05,0,2.05,3.05,9.8,16.4)
    # Stage 2: openings/features
    S=((U1,V0),(U0,V0)); N=((U0,V1),(U1,V1))
    for t in (0.3,0.55,0.8):
        s.win(S,t,1.0,1.4,4.0,'gothic'); s.win(N,t,1.0,1.4,4.0,'gothic')
    s.win(((11.6,2.6),(11.6,-2.6)),0.5,1.35,0.25,3.4,'gothic')
    s.win(((11.6,2.6),(11.6,-2.6)),0.5,1.0,5.6,8.6,'gothic')
    s.win(((U1,2.6),(11.6,2.6)),0.5,0.95,5.6,8.6,'gothic')
    s.win(((-10.2,2),(-10.2,-2)),0.5,1.8,1.5,4.4,'gothic')
    for seg in (((-7.2,-6),(-4.2,-6)),((-4.2,6),(-7.2,6))):
        s.win(seg,0.5,1.25,1.5,4.2,'gothic')
    # Stage 3: materials/refinement
    s.band(U1,11.6,-2.6,2.6,5.0,5.45,mat='trim',off=0.1)
    s.band(U1,11.6,-2.6,2.6,9.25,9.8,mat='trim',off=0.09)
    s.column(10.05,0,16.2,17.5,0.05,mat='trim')
    s.box(9.6,10.5,-0.06,0.06,16.95,17.08,mat='trim')
    s.chimney(-1,0,7.4,9.4,0.6)
    s.steps(((11.6,2.6),(11.6,-2.6)),0.5,w=2.2,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.5m, ridge 8.2m, tower/spire total 17.1m = documented 56ft tower.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
