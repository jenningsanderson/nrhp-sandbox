#!/usr/bin/env python3
"""Myrtle Hall Branch Library for Negroes (100002027), 1109 State St., Clarksdale.
Evidence: 1930 one-story brick library (historic NRHP name as listed), original gabled section east, 1967 one-story hipped-roof brick-veneer west/south addition, roughly T-shaped, asphalt shingles, wide cornice with returns, detached brick screen, covered porch on four wide brick piers, double-leaf metal glazed doors with transom, metal windows, west elevation blank, north triple windows, east original wing four 6/6 sash flanking infilled centre entrance, arched gable vent over triple 6/6. Nomination '100x120 ft' dimension inconsistent with photos/T-plan and not used.
MATCH: Score 17.3, dist 22.7m, 666.0m2 rectangle 41.2x16.2m; smaller houses E rejected. Outline is simplified/merged (T-plan not resolved); assumptive identity flagged.
Frame: u width 16.2m at 180deg, v depth 41.2m, front facade at +v.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Status held; stage-5 fix round pending re-judge."""
import math, sys
from pathlib import Path
REF="100002027"; NAME="Myrtle Hall Branch Library for Negroes"; GERS="eac0c2fd-4f34-4cef-85bc-03df9c206913"
ANG=180; EAVE=4.6; TOTAL=7.4; W=16.2; D=41.2
WALL=[0.56, 0.34, 0.26, 1]; ROOF=[0.4, 0.4, 0.42, 1]; ACCENT=[0.85, 0.83, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-90.5611605, 34.1958405)
FOOTPRINTS=[
 {
  "gersId": "eac0c2fd-4f34-4cef-85bc-03df9c206913",
  "version": 4,
  "outline": [
   [
    -90.561247,
    34.196025
   ],
   [
    -90.561251,
    34.195657
   ],
   [
    -90.561074,
    34.195656
   ],
   [
    -90.56107,
    34.196024
   ],
   [
    -90.561247,
    34.196025
   ]
  ]
 }
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000997e8978eba356c06519e258171941403a765089eba356c0e21de0490b194140b328eca2e8a356c012a27c410b19414012312592e8a356c0959d7e5017194140997e8978eba356c06519e25817194140",-90.5611605,34.1958405)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)

    # T-plan inside the simplified rectangle: front crossbar + original stem,
    # corners left empty so the T reads instead of a long bar.
    s.walls(-7.5,7.5,D2-11.6,D2-2.6,0,EAVE)            # 1967 hipped addition (front crossbar)
    s.roof_hip(-7.5,7.5,D2-11.6,D2-2.6,EAVE,6.9,4.2,over=.45)
    s.walls(-4.6,4.6,-D2+5,D2-11.6,0,4.9)              # original gabled stem
    s.roof_gable(-4.6,4.6,-D2+5,D2-11.6,4.9,TOTAL,axis='v',over=.4)
    Fm=((-7.5,D2-2.6),(7.5,D2-2.6))
    s.win(Fm,.5,1.9,0,3.25,'door')
    for t in (.16,.84): s.win(Fm,t,1.6,1.25,3.65)
    for seg in (((-7.5,D2-11.6),(-7.5,D2-2.6)),((7.5,D2-2.6),(7.5,D2-11.6))):
        for t in (.3,.7): s.win(seg,t,1.3,1.25,3.65)
    # North triple windows on the stem sides, grouped
    for seg in (((-4.6,-D2+5),(-4.6,D2-11.6)),((4.6,D2-11.6),(4.6,-D2+5))):
        for t in (.34,.5,.66): s.win(seg,t,1.05,1.25,3.7)
    # East original gable end: four 6/6 sash flanking the infilled entrance,
    # triple 6/6 and arched vent in the gable
    Bk=((4.6,-D2+5),(-4.6,-D2+5))
    for t in (.14,.32,.68,.86): s.win(Bk,t,1.0,1.25,3.7)
    s.box(-.75,.75,-D2+4.82,-D2+5,0,3.25,mat='trim')   # infilled centre entrance
    for t in (.36,.5,.64): s.win(Bk,t,.72,4.15,5.25)
    s.win(Bk,.5,.85,5.75,6.65,'arch')                   # arched gable vent
    # Covered porch inside the footprint on four wide brick piers
    s.roof_shed_v(-5.2,5.2,D2-2.6,D2,4.05,3.6,over=.18)
    for u in (-4.6,-1.55,1.55,4.6): s.box(u-.45,u+.45,D2-.75,D2-.08,0,3.62,mat='wall')
    s.box(-5.2,5.2,D2-.85,D2-.02,3.62,3.92,mat='trim')
    # Detached brick screen as piers, rails and slats (not a solid slab)
    for u in (-6.2,-3.1,0,3.1,6.2): s.box(u-.32,u+.32,D2+3.55,D2+3.9,0,2.5,mat='wall')
    s.box(-6.5,6.5,D2+3.62,D2+3.84,2.28,2.5,mat='wall')
    s.box(-6.5,6.5,D2+3.62,D2+3.84,.25,.48,mat='wall')
    for i in range(17):
        u=-6.0+i*.75; s.box(u-.09,u+.09,D2+3.66,D2+3.8,.48,2.28,mat='wall')
    s.band(-7.5,7.5,D2-11.6,D2-2.6,4.3,4.6,mat='trim',off=.09)  # wide cornice
    s.steps(((-5.2,D2),(5.2,D2)),.5,w=2.8,top=.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 7.4m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
