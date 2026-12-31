#!/usr/bin/env python3
"""Colony's Block (83001134), 4--7 Central Square, Keene.
Evidence read/viewed: NPS nomination Text Section 7/inventory description + Photos PDF. Section 7 + Photo 1 viewed: 1870 five-story French Second Empire block, brick facade in three divisions (north 3-bay, recessed center 4-bay, south 3-bay), three shopfronts + upper-floor entrance, arched/pointed/flat windows with sandstone bands/caps/keystones differing per floor/division, slate Mansard roofs differing per division (north straight diamond-pattern, center recessed near-vertical plain with 3-part dormer, south curved/projecting), flat shed roof to rear, narrower rear with evenly spaced sash, party side walls.
MATCH: REJECTED top 5786c519 'Central Square Terrace' apartments 871.7m2 score115 point-in-footprint: 43.6m-deep east block behind Colony, wrong name/use/geometry. REJECTED 19188062 parking and a2dbcfff MoCo Arts by name/use. REASSIGNED e37679d9 v1 'Colony Block' floors=5 area314.9 dist46.6 name-sim0.92, facade ~16.5m on Central Square, depth ~20m - exact name/storeys/form convergence despite distance; identity_held assumptive. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 88.0deg, explicit extents in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='83001134'; NAME="Colony's Block"; GERS='e37679d9-af23-4f56-9bc2-a9c139b2f7d9'
ANG=88.0; EAVE=14.2; TOTAL=18.6
WALL=[0.5, 0.29, 0.23, 1]; ROOF=[0.28, 0.32, 0.38, 1]; ACCENT=[0.15, 0.18, 0.22, 1]; TEXTURE='brick'
ANCHOR=(-72.27778843333333, 42.93401415)
FOOTPRINTS=[
 {'gersId': 'e37679d9-af23-4f56-9bc2-a9c139b2f7d9', 'version': 1, 'outline': [[-72.2776944, 42.9339991], [-72.277674, 42.9340787], [-72.2779175, 42.9341189], [-72.2779599, 42.9339695], [-72.2777818, 42.933953], [-72.277703, 42.9339657], [-72.2776944, 42.9339991]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000070000001292bbbec51152c0297f52488d774540c53c2b69c51152c0f2310ee48f7745401c5f7b66c91152c0aa094735917745405d065218ca1152c012fb04508c774540239b502dc71152c024809bc58b77454012c0cde2c51152c0fa8a24308c7745401292bbbec51152c0297f52488d774540',-72.27778843333333,42.93401415)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # u south->north along Central Square facade, +v west front; south[-5.5,0] center[0,5.8] recessed, north[5.8,11]
    s.walls(-5.5,11,-8.5,10.9,0,14.2)
    s.walls(-5.5,0,10.9,11.5,0,14.2)  # projecting south pavilion
    s.walls(5.8,11,10.9,11.5,0,14.2)  # projecting north pavilion
    # south curved/projecting Mansard: three stepped slopes approximating the curve
    s.roof_shed_v(-5.5,0,10.6,11.5,15.6,14.2,over=0.15)
    s.roof_shed_v(-5.5,0,9.4,10.6,17.0,15.6,over=0.15)
    s.roof_shed_v(-5.5,0,7.4,9.4,18.2,17.0,over=0.15)
    # recessed center: near-vertical plain Mansard, lower than pavilions
    s.roof_shed_v(0,5.8,9.9,10.9,17.8,14.2,over=0.15)
    s.roof_shed_v(0,5.8,8.4,9.9,18.1,17.8,over=0.15)
    # north straight Mansard: one steep straight slope + shallow upper slope
    s.roof_shed_v(5.8,11,9.2,11.5,17.4,14.2,over=0.15)
    s.roof_shed_v(5.8,11,7.4,9.2,18.6,17.4,over=0.15)
    for u in (6.4,7.3,8.2,9.1,10.0):  # diamond-pattern slate hint on north slope
        s.seg((u-0.18,10.84),(u+0.18,10.84),15.0,15.32,mat='trim',off=0.04)
        s.seg((u-0.18,10.12),(u+0.18,10.12),16.0,16.32,mat='trim',off=0.04)
    s.box(-5.5,11,-8.5,8.4,14.2,14.55,mat='roof')  # flat shed roof to rear
    # === STAGE2 ===
    for u in (-3.6,2.9,8.4):  # three shopfronts, plate glass
        s.win(((-5.5,11.5),(11,11.5)),(u+5.5)/16.5,2.6,0.4,3.7,'rect')
    s.win(((-5.5,11.5),(11,11.5)),(0.6+5.5)/16.5,1.1,0.1,3.4,'door')  # upper-floor entrance
    for u in (-4.4,-2.7,-1.0,6.8,8.4,10.0):  # 2nd floor pavilion arched windows
        s.win(((-5.5,11.5),(11,11.5)),(u+5.5)/16.5,0.95,5.0,7.7,'arch')
    for u in (0.8,2.2,3.6,5.0):  # center 2nd, pointed-arch approximated arch
        s.win(((0,10.9),(5.8,10.9)),u/5.8,0.85,5.0,7.7,'arch')
    for u in (-4.6,-3.4,-2.0,-0.8,6.6,8.4,10.2):  # 3rd floor
        s.win(((-5.5,11.5),(11,11.5)),(u+5.5)/16.5,0.9,8.6,11.1,'arch')
    for u in (0.8,2.2,3.6,5.0):
        s.win(((0,10.9),(5.8,10.9)),u/5.8,0.85,8.6,11.1,'rect')
    for u in (-4.7,-3.7,-2.7,-1.7,-0.7,6.5,7.6,8.7,9.8,10.6):  # 4th floor narrow arched
        s.win(((-5.5,11.5),(11,11.5)),(u+5.5)/16.5,0.7,12.0,13.9,'arch')
    for u in (0.7,1.7,2.7,3.7,4.7,5.4):
        s.win(((0,10.9),(5.8,10.9)),u/5.8,0.6,12.0,13.9,'rect')
    def mdormer(u,vfront,w,h,depth,lights=1):  # explicit cheeked dormer, wider/shorter than fin-like stage-3
        s.walls(u-w/2,u+w/2,vfront-depth,vfront,14.35,14.35+h)
        s.roof_gable(u-w/2,u+w/2,vfront-depth,vfront,14.35+h,14.35+h+w*0.42,axis='v',over=0.14)
        s.box(u-w/2-0.09,u+w/2+0.09,vfront-0.05,vfront+0.09,14.35+h-0.12,14.35+h+0.02,mat='trim')
        for i in range(lights):
            cu=u+(i-(lights-1)/2)*(w/max(lights,1))*0.82
            s.win(((cu-0.3,vfront),(cu+0.3,vfront)),0.5,0.52,14.62,14.35+h-0.22,'arch')
    for u in (-2.7,8.4): mdormer(u,11.45,1.35,1.95,1.7)  # pavilion dormers
    for u in (-4.4,-1.0,6.8,10.0): mdormer(u,11.45,0.92,1.45,1.5)
    mdormer(2.9,10.85,1.9,2.1,1.5,lights=3)  # center 3-part dormer
    for u in (1.2,4.6): mdormer(u,10.85,0.92,1.5,1.35)
    for u in (-3.5,0,3.5,7,10):  # rear evenly spaced sash, flat arches
        for h0,h1 in ((1.0,3.4),(5.0,7.5),(8.6,11.0),(12.0,13.8)):
            s.win(((11,-8.5),(-5.5,-8.5)),(u+5.5)/16.5,0.9,h0,h1,'rect')
    # === STAGE3 ===
    for h0,h1 in ((4.55,4.95),(8.15,8.5),(11.55,11.9),(13.95,14.25)):  # sandstone bands
        s.band(-5.5,11,10.85,11.5,h0,h1,mat='trim',off=0.08)
    s.brackets(((-5.5,11.65),(11,11.65)),14.2,n=14)  # cornice brackets
    for u in (-3.6,2.9,8.4): s.box(u-1.6,u+1.6,11.45,11.62,3.75,4.35,mat='trim')  # shop sign bands, no lettering
    s.chimney(9.5,-6.5,14.4,16.6,w=0.9,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 14.2m/total 18.6m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
