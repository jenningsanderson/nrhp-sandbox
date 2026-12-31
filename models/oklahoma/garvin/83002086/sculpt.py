#!/usr/bin/env python3
"""Moore-Settle House (83002086), 508 E. Cherokee St., Wynnewood.
Evidence: 1899 Victorian frame house, steep pitched wood-shingle roofs, turret room from third/attic floor with conical roof, second-floor balcony with shed roof, first-floor entry stair shelter curved eaves, dentil mouldings, brackets, Doric columns, turned balcony posts, wraparound porch, 1904 rear addition. Photos 1-4 viewed.
MATCH: score37.1 dist2.9, 218m2 irregular house footprint, margin 25.8; confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east. No procedural generator; explicit dimensions from evidence."""
import sys
from pathlib import Path
REF="83002086"; NAME="Moore-Settle House"; GERS="84d920bb-ae27-40b4-a325-44d5f949f32b"
ANG=0; EAVE=6.4; TOTAL=10.6
WALL=[0.9, 0.88, 0.84, 1]; ROOF=[0.28, 0.26, 0.25, 1]; ACCENT=[0.75, 0.72, 0.66, 1]; TEXTURE="wood"
ANCHOR=(-97.16434960,34.64293532)
FOOTPRINTS=[
 {'gersId': '84d920bb-ae27-40b4-a325-44d5f949f32b', 'version': 4, 'outline': [[-97.1643392, 34.6429961], [-97.1643436, 34.6430257], [-97.1644388, 34.6430161], [-97.1644292, 34.6429517], [-97.164407, 34.6429539], [-97.1643996, 34.6429039], [-97.1643652, 34.6429074], [-97.1643561, 34.6428465], [-97.164298, 34.6428524], [-97.1643022, 34.6428807], [-97.1642494, 34.642886], [-97.1642669, 34.6430034], [-97.1643392, 34.6429961]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000da5c9088844a58c04f7a3ab24d524140a4d3049b844a58c067fe87aa4e524140620c512a864a58c09626005a4e5241407a200d02864a58c02c34c63d4c524140f10ef0a4854a58c0f7aa3a504c5241406e5ee685854a58c0457cccac4a5241406fa69df5844a58c09ead28ca4a5241407b9972cf844a58c08dec4acb485241401633c2db834a58c0db13c9fc485241404bea5fed834a58c063dd2eea49524140cf58ea0f834a58c03387a4164a5241402ed45059834a58c0c01b77ef4d524140da5c9088844a58c04f7a3ab24d524140",-97.16434960,34.64293532)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage1 massing: two-story frame block, steep cross gables, SW turret
    s.walls(-7,8,-8,9,0,EAVE)
    s.roof_gable(-7,8,-8,9,EAVE,9.4,axis='v',over=0.5)
    s.roof_gable(-7,8,-8,3,6.4,10.25,axis='u',over=0.4)
    s.cyl(-6.2,-7.2,2.1,0,8.2,mat='wall',seg=10)
    # stage2 openings: regular sash rhythm front/sides, turret windows
    F=((-7,-8),(8,-8)); E=((8,-8),(8,9)); W=((-7,9),(-7,-8))
    for t in (0.35,0.58,0.82):
        s.win(F,t,1.1,1.1,3.1); s.win(F,t,1.1,4.3,6.1)
    s.win(F,0.18,1.2,0.2,2.9,'door')
    for seg in (E,W):
        for t in (0.2,0.45,0.7,0.9):
            s.win(seg,t,1.05,1.1,3.1); s.win(seg,t,1.05,4.3,6.1)
    s.win(((-8.3,-7.2),(-4.1,-7.2)),0.5,0.95,4.4,6.3); s.win(((-8.3,-7.2),(-4.1,-7.2)),0.5,0.95,1.2,3.2)
    # stage3 conical turret roof, wraparound porch, balcony, chimney, dentil band
    s.cone(-6.2,-7.2,2.55,8.2,11.4,mat='roof',seg=10)
    s.box(-7,8,-10.3,-8,0,0.5,mat='trim'); s.box(8,10.1,-8,4,0,0.5,mat='trim')
    s.roof_shed_v(-7,8,-10.3,-8,3.35,3.85,over=0.2)
    for u in (-6,-2,2,6,7.7): s.column(u,-10.0,0.5,3.35,0.1)
    s.box(-3.5,1.5,-9.6,-8,3.9,4.05,mat='trim'); s.rail(((-3.5,-9.55),(1.5,-9.55)),4.05,4.85,n=8)
    s.chimney(4,6,8.2,10.2,0.75)
    s.band(-7,8,-8,9,6.15,6.4,mat='trim',off=0.09)
    s.steps(((-7,-10.3),(8,-10.3)),0.18,w=2.0,top=0.5,n=3)


    # stage5 fix (judge: boxy, steep cross-gables/dentils/brackets/wraparound porch simplified, windows sparse)
    s.brackets(((-7,-8.15),(8,-8.15)),6.35,n=16)
    s.brackets(((8.15,-8),(8.15,9)),6.35,n=16)
    s.band(-7,8,-8,9,6.05,6.45,mat='trim',off=0.15)
    s.roof_shed_u(8,10.35,-8,4,3.85,3.35,over=0.2)
    for v in (-7,-3,1,3.7): s.column(10.05,v,0.5,3.4,0.14,mat='trim')
    s.rail(((10.15,-8),(10.15,4)),0.5,1.3,n=12)
    s.roof_shed_v(-3.7,1.7,-9.85,-8,4.95,5.35,over=0.15)
    for u in (-3.3,-1,1.3): s.column(u,-9.55,4.05,5.0,0.09,mat='trim')
    F5=((-7,-8.12),(8,-8.12)); E5=((8.12,-8),(8.12,9)); W5=((-7.12,9),(-7.12,-8))
    for seg,ts in ((F5,(0.35,0.58,0.82)),(E5,(0.2,0.45,0.7,0.9)),(W5,(0.2,0.45,0.7,0.9))):
        for t in ts:
            s.win(seg,t,1.25,1.0,3.25); s.win(seg,t,1.25,4.2,6.2)
    for vv in (-9.35,-5.05):
        s.win(((-8.3,vv),(-4.1,vv)),0.5,1.05,1.1,3.35)
        s.win(((-8.3,vv),(-4.1,vv)),0.5,1.05,4.3,6.45)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 10.6m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
