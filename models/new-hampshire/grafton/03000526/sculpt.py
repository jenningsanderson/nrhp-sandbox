#!/usr/bin/env python3
"""Abbie Greenleaf Library (03000526), 439 Main St., Franconia.
Evidence: 1912 Jacobethan Revival, yellow Indiana brick, stone quoins/surrounds, red ceramic tile lateral gable roof, interior end chimneys; main block 46x23 ft, shallow gabled central pavilion, center oak door with sidelights, triple mullioned windows with stained-glass transoms either side, eyebrow dormers above, east/west elevations two double mullioned windows, raised basement. 1971 rear addition 28x30 ft via connector not in chosen footprint. Photo 1 (front, snow) viewed.
MATCH: REJECTED top 71ee5882 (54.1 m2, 7.8x6.9 m, score 34.5, 5.5 m): too small for either 46x23 ft main block (~98 m2) or 28x30 ft addition (~78 m2). Reassigned f8f5f749 (117.9 m2, 14.6x8.0 m = 48x26 ft, 17.3 m, score 22.7) matching main-block size/orientation; assumptive, identity_held. Rear addition/connector not modelled (no defensible footprint in candidates).
Anchor = footprint ring vertex-mean (-71.7431939, 44.227687200000005), never NRHP point [-71.74348507099995, 44.22768269000005].
Frame: u at 65 deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="03000526"; NAME="Abbie Greenleaf Library"; GERS="f8f5f749-e945-449e-be61-cf28fae0cca4"
ANG=65; EAVE=5.2; TOTAL=8.4
WALL=[0.78, 0.62, 0.38, 1]; ROOF=[0.55, 0.22, 0.16, 1]; ACCENT=[0.35, 0.3, 0.25, 1]; TEXTURE="brick"
ANCHOR=(-71.7431939, 44.227687200000005)
FOOTPRINTS=[
 {'gersId': 'f8f5f749-e945-449e-be61-cf28fae0cca4', 'version': 4, 'outline': [[-71.7431102, 44.2277326], [-71.7432014, 44.2277623], [-71.7432776, 44.2276418], [-71.7431864, 44.2276121], [-71.7431102, 44.2277326]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000bd94151e8fef51c0d59d8257261d4640dad59a9c90ef51c081e1a650271d46405cf635dc91ef51c0ee19d35d231d46403fb5b05d90ef51c042d6ae64221d4640bd94151e8fef51c0d59d8257261d4640",-71.7431939,44.227687200000005)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.4,7.4,-4.0,4.0,0,5.2)
    s.roof_gable(-7.4,7.4,-4.0,4.0,5.2,8.4,axis='u',over=0.35)
    s.walls(-2.1,2.1,-4.55,-4.0,0,4.6)  # shallow central pavilion, front -v (SE)
    s.roof_gable(-2.1,2.1,-4.55,-3.4,4.6,6.1,axis='v',over=0.2)
    s.chimney(-7.0,0,5.0,9.0,w=1.1,mat='wall'); s.chimney(7.0,0,5.0,9.0,w=1.1,mat='wall')
    # Stage 5: 1971 rear addition at nomination size 28x30 ft (8.5x9.1 m) via
    # connector behind main block (+v); placement/height inferred, no footprint
    # in candidates -- identity remains held, geometry now shows the addition.
    s.walls(-1.5,1.5,4.0,5.6,0,3.2)  # connector
    s.roof_shed_v(-1.5,1.5,4.0,5.6,3.5,3.2,over=0.15)
    s.walls(-4.25,4.25,5.6,14.7,0,3.6)
    s.roof_hip(-4.25,4.25,5.6,14.7,3.6,5.1,3.2,over=0.3)
    for u in (-3.0,-1.0,1.0,3.0):
        s.win((( -4.25,14.7),(4.25,14.7)),(u+4.25)/8.5,1.15,1.0,2.9)
        s.win(((4.25,5.6),(-4.25,5.6)),(4.25-u)/8.5,1.15,1.0,2.9)
    for seg in (((-4.25,14.7),(-4.25,5.6)),((4.25,5.6),(4.25,14.7))):
        for tt in (0.3,0.7): s.win(seg,tt,1.15,1.0,2.9)
    s.band(-4.25,4.25,5.6,14.7,0,0.7,mat='accent',off=0.06)

    F=((-7.4,-4.0),(7.4,-4.0)); Bk=((7.4,4.0),(-7.4,4.0)); Lf=((-7.4,4.0),(-7.4,-4.0)); Rt=((7.4,-4.0),(7.4,4.0))
    for u in (-4.9,4.9):  # triple mullioned windows, regular rhythm
        for du in (-0.95,0,0.95):
            s.win(F,(u+du+7.4)/14.8,0.78,1.3,3.7); s.win(Bk,(7.4-u-du)/14.8,0.78,1.3,3.7)
        s.win(F,(u+7.4)/14.8,2.7,3.75,4.25)  # stained-glass transom strip
        s.win(F,(u+7.4)/14.8,2.2,0.25,1.0)  # basement
    s.win(((-2.1,-4.55),(2.1,-4.55)),0.5,1.5,0.7,3.4,'door')
    for u in (-1.55,1.55): s.win(((-2.1,-4.55),(2.1,-4.55)),(u+2.1)/4.2,0.65,1.5,3.2)
    s.win(((-2.1,-4.55),(2.1,-4.55)),0.5,1.6,3.9,5.3)  # pavilion gable mullioned window
    for seg in (Lf,Rt):
        for t in (0.3,0.7): s.win(seg,t,1.7,1.3,3.7); s.win(seg,t,1.3,0.25,1.0)

    s.band(-7.4,7.4,-4.0,4.0,0,1.05,mat='accent',off=0.07)  # raised basement / stone sill course
    s.band(-7.4,7.4,-4.0,4.0,4.75,5.2,mat='trim',off=0.1)  # stone eaves
    for u in (-4.9,4.9):  # eyebrow dormers: low wide stepped arc, not a box
        for i,(hw,hh) in enumerate(((1.35,5.72),(1.15,5.92),(0.85,6.08))):
            s.box(u-hw,u+hw,-3.6+i*0.22,-2.95+i*0.1,5.45,hh,mat='roof')
        s.win(((-7.4,-3.62),(7.4,-3.62)),(u+7.4)/14.8,1.9,5.5,5.95)
    for u in (-7.4,7.4):
        for v in (-4.0,4.0):  # stone quoins, all four corners, alternating blocks
            for i in range(7):
                w=0.34 if i%2==0 else 0.24
                s.box(u-w,u+w,v-w,v+w,i*0.74,i*0.74+0.62,mat='trim')
    s.steps(((-2.1,-4.55),(2.1,-4.55)),0.5,w=2.4,top=0.7,n=5)
    s.box(-1.15,1.15,-4.72,-4.5,3.45,3.75,mat='trim')  # carved entablature over door
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 8.4m from nomination form/photo proportion; no Overture height used.",photo_credit="NRHP nomination (see README evidence)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
