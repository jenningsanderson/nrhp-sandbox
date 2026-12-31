#!/usr/bin/env python3
"""Richardson, Luke, House (83004073), Hancock Rd. Dublin.
Evidence read/viewed: NPS nomination Text (Dublin MRA inventory description/history) + Photos PDF viewed in cache-cheshire-8. 1820 Greek Revival vernacular 2-story frame farmhouse, long narrow plan, gable end faces Hancock Rd, 6/6 windows, corner pilasters, small 1-story ell, later 1-story covered porch with railing along north and west sides, 1974 glass sunporch SW; separate 1912 barn/studio north not modelled. Photo: view from road facing south, gable front with 2 upper 6/6 + attic window, wraparound porch, chimney on rear slope.
MATCH: ASSUMPTIVE identity_held: nearest b115e5fe 195.8m2 dist11.0m score29.0, next candidate 89m rejected by distance; footprint size/porch-ell outline converges with house+porch+ell, barn separate north excluded. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 49.5deg from east, front facade at -v unless noted in build comments.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83004073"; NAME='Richardson, Luke, House'; GERS="b115e5fe-4714-4988-821a-360fa1e620c2"
ANG=49.5; EAVE=5.6; TOTAL=8.0
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.30, 0.21, 0.17, 1]; TEXTURE="clapboard"  # brick chimney + dark glass/sash; TEXTURE="clapboard"
ANCHOR=(-72.0119919,42.9097317)
FOOTPRINTS=[
 {'gersId': 'b115e5fe-4714-4988-821a-360fa1e620c2', 'version': 4, 'outline': [[-72.0121037, 42.9096575], [-72.0119117, 42.9096377], [-72.0118892, 42.9097543], [-72.0119539, 42.909761], [-72.0119467, 42.9097985], [-72.0120109, 42.9098051], [-72.012028, 42.9097165], [-72.0120911, 42.909723], [-72.0121037, 42.9096575]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000047ea984ec60052c0d3872ea86f744540257c4a29c30052c0b55a16026f7445403d4bebcac20052c09cf232d472744540d1634adac30052c09016670c73744540e37217bcc30052c095b9f9467474454084ac5dc9c40052c0f41d577e74744540b9a81611c50052c0d8101c9771744540a7c4bf19c60052c0a2b5a2cd7174454047ea984ec60052c0d3872ea86f744540",-72.0119919,42.9097317)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # long narrow plan (11x6.4m), gable end to road at +u
    s.walls(-5,6,-3.2,3.2,0,5.6)
    s.roof_gable(-5,6,-3.2,3.2,5.6,8.0,axis='u')
    s.walls(-9.5,-5,-2.6,2.6,0,2.9)  # small 1-story ell
    s.roof_gable(-9.5,-5,-2.6,2.6,2.9,4.4,axis='u')
    s.box(-5,7.4,-4.6,-3.2,0,0.35,mat='trim')  # porch deck, north/west side
    s.box(6,7.4,-3.2,3.2,0,0.35,mat='trim')  # porch deck gable front
    F=((6,-3.2),(6,3.2)); S=((-5,-3.2),(6,-3.2)); N=((6,3.2),(-5,3.2))
    for t in (0.32,0.68): s.win(F,t,0.9,3.4,5.1); s.win(F,t,0.9,0.9,2.6)
    s.win(F,0.5,0.7,6.2,7.3)  # attic gable window
    s.win(F,0.5,1.1,0.35,2.6,'door')
    for t in (0.2,0.45,0.7,0.9): s.win(S,t,0.9,3.4,5.1); s.win(N,t,0.9,3.4,5.1); s.win(S,t,0.9,0.9,2.6)
    for t in (0.3,0.7): s.win(((-9.5,-2.6),(-5,-2.6)),t,0.85,0.9,2.35)
    s.roof_shed_v(-5,7.4,-4.6,-3.2,2.7,3.15,over=0.15)
    s.roof_shed_u(6,7.4,-3.2,3.2,3.15,2.7,over=0.15)
    for u in (-4.5,-1,2.5,7.1): s.column(u,-4.4,0.35,2.7,0.09)
    for v in (-2.8,0,2.8): s.column(7.2,v,0.35,2.7,0.09)
    s.rail(((-5,-4.5),(7.4,-4.5)),0.35,1.15,n=16); s.rail(((7.3,-3.2),(7.3,3.2)),0.35,1.15,n=10)
    s.chimney(1.5,0,7.2,8.7,w=0.8,mat='accent')  # brick chimney
    for v in (-3.15,3.15): s.box(5.95,6.18,v-0.15,v+0.15,0.2,5.5,mat='trim')  # corner pilasters, gable front
    for v in (-3.15,3.15): s.box(-5.18,-4.95,v-0.15,v+0.15,0.2,5.5,mat='trim')
    s.band(-5,6,-3.2,3.2,5.3,5.6,mat='trim',off=0.07)  # Greek Revival entablature band
    # 1974 glass sunporch SW: glazed panels + white mullions/posts, low base,
    # flat cap -- not a solid dark box
    s.box(-8.6,-5.4,-4.9,-3.3,0,0.5,mat='trim')
    s.box(-8.6,-5.4,-4.92,-4.78,0.5,2.3,mat='accent')  # south glazing
    s.box(-8.62,-8.48,-4.9,-3.3,0.5,2.3,mat='accent')  # west glazing
    for u in (-8.55,-7.5,-6.45,-5.45): s.column(u,-4.85,0.5,2.35,r=0.07)
    for v in (-4.85,-4.1,-3.35): s.column(-8.55,v,0.5,2.35,r=0.07)
    s.box(-8.75,-5.25,-5.05,-3.15,2.3,2.5,mat='roof')  # sunporch cap
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.0m from nomination storeys + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
