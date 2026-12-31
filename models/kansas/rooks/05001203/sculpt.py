#!/usr/bin/env python3
"""St. Joseph Catholic Church (05001203), 105 N. Oak St., Damar.
Evidence: 1912-17 Romanesque Revival native Lucas limestone (yellow/pink) church, 135x35 ft footprint stated, eastern facade, penny copper gabled roof (1947), symmetrical square bell towers with rounded upper portions, eight arched black louvers each, white concrete columns/belt courses/arches/watertables, eight-sided copper domed tower roofs with crosses soaring to 90 ft, centre gable with three arched doorways + stained transoms, projecting gabled centre door surround, large rose window flanked by arched stained windows, smaller rose windows in towers, arched niche with Virgin Mary statue in upper gable, five large arched stained windows each N/S, cruciform transept with rose windows, sacristies at west/back with sloped copper roofs and four rose windows. Rectory (1950s) north, not in nomination. Photos 1-3 viewed (east front).
MATCH: Chosen ca369f7f score 31.4 dist 8.6m area 713.4m2, 37.5x20.1m E-W rectangle: length converges with stated 135ft (41m) and eastern facade; width exceeds stated 35ft (10.7m), so footprint is oversize/merged and nave modelled at stated width centred in it. Rejected f38f0e61 (score 30.7, 9.9x28.4m N-S, north of church) as the 1950s rectory explicitly excluded from nomination. Score <34, nearest-with-road assumptive: identity_held flagged.
Anchor = primary footprint ring vertex-mean, never NRHP point. Frame u=east, v=north (footprint axes ~cardinal).
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF='05001203'; NAME='St. Joseph Catholic Church'; GERS='ca369f7f-b03d-440b-9550-3a60267239ed'
EAVE=9.0; TOTAL=27.4
WALL=[0.78, 0.68, 0.48, 1]; ROOF=[0.32, 0.48, 0.42, 1]; ACCENT=[0.25, 0.28, 0.45, 1]; TEXTURE='stone'
ANCHOR=(-99.58690920,39.31836943)
FOOTPRINTS=[
 {'gersId': 'ca369f7f-b03d-440b-9550-3a60267239ed', 'version': 1, 'outline': [[-99.5866915, 39.3184519], [-99.5871211, 39.3184604], [-99.5871269, 39.318287], [-99.5866973, 39.3182784], [-99.5866915, 39.3184519]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000d655815a8ce558c0aeec2708c3a84340a9d2606493e558c01989754fc3a843408586b47c93e558c0f8dedfa0bda84340b209d5728ce558c0f882bb58bda84340d655815a8ce558c0aeec2708c3a84340',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(0)

# Footprint 37.5 (E-W) x 20.1 (N-S); nave modelled at stated 35ft width.
U0=-18.7; U1=18.7; V0=-5.4; V1=5.4
E=((U1,V0),(U1,V1)); N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); Wf=((U0,V1),(U0,V0))
def stage1(s):
    s.walls(U0,U1,V0,V1,0,EAVE)  # nave
    s.roof_gable(U0,U1,V0,V1,EAVE,13.6,axis='u',over=0.25)  # copper gable, ridge E-W
    s.walls(-13.5,-8.5,-7.6,7.6,0,8.4)  # transept, cruciform plan
    s.roof_gable(-13.5,-8.5,-7.6,7.6,8.4,12.4,axis='v',over=0.25)
    for v in (-4.6,4.6):  # twin square bell towers, east front
        s.walls(U1-4.6,U1+0.4,v-2.5,v+2.5,0,17.5)
        s.cyl(U1-2.1,v,2.45,17.5,21.0,mat='wall',seg=16)  # rounded belfry
        # Rounded copper dome as stacked shrinking rings (not a cone)
        s.cyl(U1-2.1,v,2.85,21.0,22.0,mat='roof',seg=16)
        s.cyl(U1-2.1,v,2.35,22.0,23.1,mat='roof',seg=16)
        s.cyl(U1-2.1,v,1.55,23.1,24.0,mat='roof',seg=16)
        s.cone(U1-2.1,v,1.55,24.0,24.6,mat='roof',seg=16)
    s.box(U0-0.3,U0+4.5,V0,V1,0,6.5,mat='wall')  # west sacristy block
    s.roof_shed_u(U0-0.3,U0+4.5,V0,V1,7.4,6.5,over=0.2)
def stage2(s):
    for v in (-3.2,0,3.2):
        seg=((U1,v-1.0),(U1,v+1.0)); s.win(seg,0.5,1.5 if v else 1.9,0.15,3.6,'arch')
    s.win(E,0.5,2.6,6.2,8.8,'disc')  # large rose window
    for v in (-3.4,3.4):
        seg=((U1,v-0.8),(U1,v+0.8)); s.win(seg,0.5,1.1,5.4,8.2,'arch')
    for v in (-4.6,4.6):  # tower rose + arched windows
        seg=((U1+0.4,v-1.0),(U1+0.4,v+1.0)); s.win(seg,0.5,1.3,8.6,10.4,'disc'); s.win(seg,0.5,1.1,12.2,15.2,'arch')
        for a in range(8):  # eight documented arched louvers per tower
            import math as _m; ang=a*_m.pi/4; du,dv=2.45*_m.cos(ang),2.45*_m.sin(ang)
            tx,ty=-_m.sin(ang)*0.5,_m.cos(ang)*0.5
            seg=((U1-2.1+du-tx,v+dv-ty),(U1-2.1+du+tx,v+dv+ty))
            s.win(seg,0.5,0.8,18.0,20.5,'arch')
    for seg in (N,S):  # five large arched stained windows each side
        for i in range(5):
            t=0.18+i*0.16; s.win(seg,t,1.5,2.6,7.4,'arch')
    for v,seg in ((7.6,((-13.5,7.6),(-8.5,7.6))),(-7.6,((-8.5,-7.6),(-13.5,-7.6)))):
        s.win(seg,0.5,2.2,5.2,7.6,'disc')  # transept rose windows
    for v in (-3.6,-1.2,1.2,3.6):
        seg=((U0-0.3,v+0.7),(U0-0.3,v-0.7)); s.win(seg,0.5,1.1,4.2,5.8,'disc')  # back rose windows
def stage3(s):
    for v in (-4.6,4.6):  # crosses to documented 90 ft (27.4 m)
        s.column(U1-2.1,v,24.6,TOTAL,0.09,mat='accent')
        s.box(U1-2.1-0.75,U1-2.1+0.75,v-0.07,v+0.07,26.2,26.38,mat='accent')
        for h in (5.2,10.8,16.9): s.band(U1-4.6,U1+0.4,v-2.5,v+2.5,h,h+0.35,mat='trim',off=0.08)
    s.band(U0,U1,V0,V1,1.0,1.35,mat='trim',off=0.08)  # concrete watertable/belt
    s.box(U1,U1+0.9,-1.5,1.5,0,4.6,mat='trim')  # projecting gabled centre door surround (simplified)
    s.roof_gable(U1,U1+0.9,-1.5,1.5,4.6,5.6,axis='u',over=0.1)
    seg=((U1,-0.55),(U1,0.55)); s.win(seg,0.5,0.85,10.2,12.4,'arch')  # Virgin Mary niche
    s.column(U1+0.18,0,10.3,11.7,0.17,mat='trim')  # statue figure in niche
    s.cyl(U1+0.18,0,0.14,11.7,12.05,mat='trim',seg=10)  # statue head
    s.chimney(-15.5,2.5,5.0,12.0,0.9)  # tall rear chimney stack (Photo 2)
    s.steps(E,0.5,w=4.2,top=0.5,n=3)

def build():
    s=UVSculptor(PTS,T,_th); stage1(s); stage2(s); stage3(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 27.4m from nomination dimensions/form and photo proportion; see README.",photo_credit="NRHP nomination Text/Photos PDFs (cache-ks1-4)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
