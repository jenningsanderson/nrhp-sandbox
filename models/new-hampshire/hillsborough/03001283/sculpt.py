#!/usr/bin/env python3
"""Nichols, Marion, Summer Home (03001283), 56 Love Lane, Hollis.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (photo 1 viewed).
1935 eclectic Tudor/Craftsman/Colonial Revival 2-story L-plan main house: N-S main block, wing east from south end (kitchen/servants/garage), weathered wood shingles, brick first-floor entrance/bay areas, slate hipped roof, east main entrance near south end with cross gable + gabled porch, 3-sided leaded bay, recessed north porch with sleeping porch above, garage doors on north face of service wing, tall brick chimney at junction. Photo 1 viewed looking SW (servants wing left, family wing right).
MATCH: confident: score 52.9, 5.4m, OSM name 'Marion Nichols Summer Home' matches; L-plan outline matches nomination. Well house/billiard outbuilding separate, not modelled.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 76.3deg from east.
Heights eave 6.2m/total 8.6m estimated from story count + photo proportion.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="03001283"; NAME="Nichols, Marion, Summer Home"; GERS="2eecfca2-d308-4c16-a746-8b1a9ed6a1c7"
ANG=76.3; EAVE=6.2; TOTAL=8.6
WALL=[0.55, 0.47, 0.4, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.52, 0.3, 0.24, 1]; TEXTURE="shingle"
ANCHOR=(-71.600284525,42.73461755)
FOOTPRINTS=[
 {'gersId': '2eecfca2-d308-4c16-a746-8b1a9ed6a1c7', 'version': 1, 'outline': [[-71.6002341, 42.7348215], [-71.6003485, 42.7348419], [-71.6004599, 42.7345051], [-71.600317, 42.7344796], [-71.6002962, 42.7345425], [-71.6001745, 42.7345208], [-71.6001479, 42.7346011], [-71.6002981, 42.7346279], [-71.6002341, 42.7348215]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000006a5c493c6ae651c0e77283a10e5e4540f86c1d1c6ce651c0811da44c0f5e4540ce435cef6de651c0639f5b43045e4540e78efe976be651c022ca726d035e454070bac0406be651c0d482177d055e454029594e4269e651c0aa1d0fc7045e4540d6d0bcd268e651c0850daa68075e454076d6b8486be651c0559d7a49085e45406a5c493c6ae651c0e77283a10e5e4540",-71.600284525,42.73461755)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(0.8,22.9,1.3,11.0,0,6.2); s.roof_hip(0.8,22.9,1.3,11.0,6.2,8.6,4.2,over=0.4)
    s.walls(-15.5,0.8,1.3,11.0,0,5.8); s.roof_hip(-15.5,0.8,1.3,11.0,5.8,8.0,4.0,over=0.35)
    s.walls(-15.5,0.8,-11.3,1.3,0,5.8); s.roof_hip(-15.5,0.8,-11.3,1.3,5.8,8.0,5.2,over=0.35)
    E=((22.9,1.3),(0.8,1.3)); N=((22.9,11.0),(22.9,1.3)); G=((0.8,-11.3),(0.8,1.3))
    So=((-15.5,-11.3),(-15.5,11.0)); W=((22.9,11.0),(-15.5,11.0))
    s.win(E,0.9,1.2,0.1,2.7,'door')
    for t in (0.15,0.35,0.55,0.75):
        s.win(E,t,1.5,1.1,2.7); s.win(E,t,1.1,3.9,5.6)
    for t in (0.25,0.5,0.75):
        s.win(N,t,1.4,1.0,2.7); s.win(N,t,1.4,3.9,5.6); s.win(So,t,1.1,1.1,2.7); s.win(So,t,1.1,3.9,5.4)
    s.win(G,0.28,2.6,0.05,2.6,'door'); s.win(G,0.58,2.6,0.05,2.6,'door'); s.win(G,0.85,1.1,0.1,2.5,'door')
    for t in (0.15,0.35,0.55,0.75,0.9):
        s.win(W,t,1.2,1.1,2.7); s.win(W,t,1.1,3.9,5.5)
    s.band(0.8,22.9,1.3,11.0,3.05,3.3,mat='trim',off=0.08)
    s.band(0.8,7.0,1.3,11.0,0,3.05,mat='accent',off=0.04)  # brick first floor at entrance/bay end
    s.box(1.4,4.6,-0.6,1.3,2.95,3.25,mat='roof')
    s.column(1.8,-0.3,0,2.95,0.11); s.column(4.2,-0.3,0,2.95,0.11)
    s.roof_gable(1.4,4.6,1.3,5.5,6.2,8.1,axis='v',over=0.25)
    s.chimney(0.2,5.5,5.8,9.6,w=1.0,mat='accent')
    # three-sided leaded bay in brick (was a brick cylinder)
    s.prism([(4.7,1.3),(5.5,-0.5),(7.5,-0.5),(8.3,1.3)],0.3,3.05,mat='accent')
    s.prism([(4.6,1.35),(5.45,-0.65),(7.55,-0.65),(8.4,1.35)],3.05,3.3,mat='roof',cap='roof')
    for t in (0.3,0.7): s.win(((5.5,-0.5),(7.5,-0.5)),t,0.65,0.9,2.8)  # leaded lights
    s.win(((4.7,1.3),(5.5,-0.5)),0.5,0.55,0.9,2.8); s.win(((7.5,-0.5),(8.3,1.3)),0.5,0.55,0.9,2.8)
    # recessed north porch with enclosed sleeping porch above (was missing)
    s.box(22.9,25.0,3.2,9.8,0,0.4,mat='trim')
    for v in (3.6,6.5,9.4): s.column(24.7,v,0.4,3.0,0.13)
    s.rail(((24.7,3.6),(24.7,9.4)),0.4,1.25,n=10)
    s.walls(22.9,25.0,3.2,9.8,3.1,6.0); s.roof_hip(22.9,25.0,3.2,9.8,6.0,7.4,1.0,over=0.3)
    for t in (0.25,0.5,0.75): s.win(((25.0,3.2),(25.0,9.8)),t,1.0,3.7,5.6)
    s.win(((22.9,3.2),(25.0,3.2)),0.5,0.9,3.7,5.6); s.win(((25.0,9.8),(22.9,9.8)),0.5,0.9,3.7,5.6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 8.6m from nomination story count + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
