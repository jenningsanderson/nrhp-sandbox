#!/usr/bin/env python3
"""Grace United Methodist Church (85000476), 34 Court St., Keene.
Evidence read/seen: NPS nomination Text (Section 7/inventory description) + Photos PDF viewed. High Victorian Gothic brick church about 89x65ft on granite, axis east-west, asphalt broad roof, slate polychrome spire; east facade broad gable, three pointed-arch doorways (centre elevated 6 steps, rose window above), trefoil + three stained lancets + paired arched tower windows at second level, corbel-table cornice, turreted buttress with octagonal turret/faceted spire at aisle-nave juncture, square NE belltower with louvered belfry openings and octagonal spire to 150ft; south 6 bays, north 5 bays, buttresses/belt courses, eaves 30ft, six lucarnes each roof slope, rear organ projection + chimney. Photo 1 viewed: brick facade, tall spire right/NE, smaller turret left, rose/lancets, three arched doors.
MATCH: REASSIGNED by exact name: REJECTED top 5a275e92 84.0m2 dist4.0m score36 and neighbouring 148-275m2 fragments at NRHP point as wrong/fragmented identity for an 89x65ft church; chosen 513e073b named 'Grace United Methodist Church' name-sim1.00, 428.5m2, 24.4x17.7m vs text 27.1x19.8m, dist291.9m (NRHP point appears offset). identity_held flagged for distance/point discrepancy despite exact-name convergence.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 27deg, front/facade as coded.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85000476"; NAME="Grace United Methodist Church"; GERS="513e073b-07ae-4a61-8e80-2f8d3a231bc0"
ANG=27; EAVE=9.1; TOTAL=45.7
WALL=[0.52, 0.24, 0.19, 1]; ROOF=[0.3, 0.29, 0.3, 1]; ACCENT=[0.72, 0.68, 0.6, 1]; TEXTURE="brick"
ANCHOR=(-72.280102575, 42.9350892)
FOOTPRINTS=[{'gersId': '513e073b-07ae-4a61-8e80-2f8d3a231bc0', 'version': 1, 'outline': [[-72.279919, 42.9350676], [-72.2800183, 42.9352105], [-72.2802861, 42.9351108], [-72.2801869, 42.9349679], [-72.279919, 42.9350676]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000dca16131ea1152c04dc68c4bb07745400432e0d1eb1152c01a3048fab47745407f411c35f01152c07511f0b5b177454021110995ee1152c0a7a73407ad774540dca16131ea1152c04dc68c4bb0774540",-72.280102575,42.9350892)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-12.2,12.2,-8.9,8.9,0,9.1)  # nave/aisles, east facade +u
    s.roof_gable(-12.2,12.2,-8.9,8.9,9.1,15.5,axis='u',over=0.35)
    s.walls(7.6,12.2,4.3,8.9,0,19.0)  # NE belltower
    s.cone(9.9,6.6,3.4,19.0,45.7,mat='roof',seg=8)  # octagonal spire to 150ft
    s.walls(10.4,12.2,-8.9,-7.1,0,13.0)  # turreted buttress, SE facade corner
    s.cone(11.3,-8.0,1.25,13.0,19.5,mat='roof',seg=8)
#STAGE2
    F=((12.2,-8.9),(12.2,8.9))
    for t in (0.16,0.5,0.84): s.win(F,t,1.7,0.4,4.2,'gothic')
    s.win(F,0.5,2.2,4.8,7.0,'disc')  # rose window
    for t in (0.38,0.5,0.62): s.win(F,t,0.95,7.2,11.2,'gothic')  # three lancets (into gable)
    s.win(F,0.16,1.0,5.2,7.2,'gothic')
    for t in (0.78,0.9): s.win(F,t,0.8,5.4,7.6,'gothic')
    s.win(((12.2,4.3),(12.2,8.9)),0.5,1.5,14.5,18.0,'gothic')  # belfry
    s.win(((7.6,8.9),(12.2,8.9)),0.5,1.5,14.5,18.0,'gothic')
    for i in range(6):
        u=-10.0+i*4.0
        s.win(((u-1,-8.9),(u+1,-8.9)),0.5,1.15,1.2,3.6,'gothic')
        s.win(((u-1,-8.9),(u+1,-8.9)),0.5,1.3,4.6,8.2,'gothic')
        if i<5:
            s.win(((u-1,8.9),(u+1,8.9)),0.5,1.15,1.2,3.6,'gothic')
            s.win(((u-1,8.9),(u+1,8.9)),0.5,1.3,4.6,8.2,'gothic')
    Bk=((-12.2,8.9),(-12.2,-8.9))
    for t in (0.25,0.75): s.win(Bk,t,1.1,1.4,3.8,'gothic')
    s.win(Bk,0.5,1.2,8.0,10.2,'disc')
#STAGE3
    for z in (3.9,4.4,8.55): s.band(-12.2,12.2,-8.9,8.9,z,z+0.32,mat='trim',off=0.09)  # belt courses/cornice
    for i in range(7):
        u=-12.0+i*4.0
        s.box(u-0.4,u+0.4,-9.45,-8.9,0,8.6,mat='wall')  # south buttresses
        if i<6: s.box(u-0.4,u+0.4,8.9,9.45,0,8.6,mat='wall')
    for i in range(6):
        u=-10.0+i*4.0
        s.dormer(u,-5.6,'S',10.6,w=1.1,h=1.7,depth=1.8)  # lucarnes
        s.dormer(u,5.6,'N',10.6,w=1.1,h=1.7,depth=1.8)
    s.chimney(-11.6,0,14.2,17.0,w=0.8,mat='wall')
    s.steps(F,0.5,w=2.6,top=1.0,n=6)
    s.box(9.55,10.25,6.25,6.95,45.7,46.6,mat='trim')  # finial block
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.1m/total 45.7m from nomination description/photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
