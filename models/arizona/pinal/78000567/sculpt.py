#!/usr/bin/env python3
"""Casa Grande Stone Church (78000567), Florence Blvd. and N. Park Ave., Casa Grande.
Evidence: 1927 rectangular one-storey local fieldstone church ~70x40ft, raised basement, gabled red-tile roof, SW cement porch stone arches + projecting 24ft vestibule, stepped gables at right angles to main roof, octagonal belfry copper dome over vestibule, stone buttresses east/west with 3/1 windows flat arches, south curved parapet + belled-arch stained glass, 15ft sanctuary ceiling; joined 1952 Sunday School L wing not modelled.
MATCH: point-in-footprint score 90 but 900m2 L footprint merges church + Sunday School; church modelled in east leg/south portion only; identity_held merged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along longest footprint edge at 179.8deg, modelled rect fractions (0.6, 0.99, 0.37, 0.99) of footprint extents; openings on modelled walls only.
No procedural generator; explicit dimensions/features from nomination text/photos viewed in cache-az4-1."""
import math, sys
from pathlib import Path
REF="78000567"; NAME="Casa Grande Stone Church"; GERS="72d5674a-ab02-468b-aac3-30c9c1bb3649"
ANG=179.83; EAVE=5.6; TOTAL=9.2
WALL=[0.58, 0.5, 0.42, 1]; ROOF=[0.62, 0.3, 0.2, 1]; ACCENT=[0.35, 0.45, 0.55, 1]; TEXTURE="stone"
ANCHOR=(-111.75438346,32.87986129)
FOOTPRINTS=[{'gersId': '72d5674a-ab02-468b-aac3-30c9c1bb3649', 'version': 2, 'outline': [[-111.7543254, 32.8798436], [-111.7543259, 32.8796825], [-111.7541667, 32.8796821], [-111.7541656, 32.8800087], [-111.7545996, 32.8800098], [-111.7545999, 32.87991], [-111.7544422, 32.8799097], [-111.7544424, 32.8798439], [-111.7543254, 32.8798436]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000b2e20ade46f05bc026cc0fb79e704040a6c123e046f05bc0882ea86f99704040dd0e684444f05bc034304d6c997040402af1ca3f44f05bc005590520a4704040c8e41e5c4bf05bc06b943f29a47040402704615d4bf05bc031b610e4a07040403aeeefc748f05bc072778ce1a0704040cfadc6c848f05bc0e40a94b99e704040b2e20ade46f05bc026cc0fb79e704040",-111.75438346,32.87986129)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=(-20.32, 20.26, -16.36, 19.75)
a=U0+(U1-U0)*0.6; b=U0+(U1-U0)*0.99; c=V0+(V1-V0)*0.37; d=V0+(V1-V0)*0.99
cx=(a+b)/2; cy=(c+d)/2; W=b-a; D=d-c
F=((a,d),(b,d)); Bk=((b,c),(a,c)); Lf=((a,c),(a,d)); Rt=((b,d),(b,c))
F2=F; B2=Bk; L2=Lf; R2=Rt
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: vestibule/belfry pulled inside modelled rect, total capped at
    # stated 9.2 m, stepped gables, curved-parapet arc, patina (trim) dome.
    y1=d-4.8  # nave front wall; vestibule projects y1..d within footprint rect
    s.walls(a,b,c,y1,0,EAVE); s.roof_gable(a,b,c,y1,EAVE,8.0,axis='v',over=0.32)
    for t in (0.22,0.48,0.74):
        v=c+(y1-c)*t
        s.win(((a,y1),(a,c)),t,1.25,2.0,4.9); s.win(((b,c),(b,y1)),t,1.25,2.0,4.9)
        s.box(a-0.58,a+0.02,v-0.48,v+0.48,0,3.4,mat='wall')
        s.box(a-0.40,a+0.02,v-0.38,v+0.38,3.4,4.9,mat='wall')
        s.box(b-0.02,b+0.58,v-0.48,v+0.48,0,3.4,mat='wall')
        s.box(b-0.02,b+0.40,v-0.38,v+0.38,3.4,4.9,mat='wall')
    s.win(((a,y1),(b,y1)),0.5,2.3,2.6,5.3,'arch')  # south belled-arch window
    s.win(((b,c),(a,c)),0.5,1.4,2.2,4.9,'arch')
    # curved south parapet: arc of segment boxes across nave front
    for i in range(7):
        u0=a+1.0+(b-a-2.0)*i/7; u1=a+1.0+(b-a-2.0)*(i+1)/7
        h=5.55+0.55*(1-abs(i-3)/3.5)
        s.box(u0,u1,y1-0.05,y1+0.22,EAVE-0.35,h,mat='wall')
    # stepped front gable parapet rising to ridge
    for i,(hw,h) in enumerate(((5.6,6.15),(4.2,6.75),(2.8,7.35),(1.4,7.95))):
        s.box(cx-hw,cx+hw,y1-0.02,y1+0.24,h-0.62,h,mat='wall')
    # projecting vestibule within rect, stepped gable, arched entry + side arches
    vx0,vx1=cx-2.4,cx+2.4
    s.walls(vx0,vx1,y1,d,0,4.4); s.roof_gable(vx0,vx1,y1,d,4.4,5.9,axis='v',over=0.28)
    s.win(((vx0,d),(vx1,d)),0.5,1.9,0.2,3.7,'arch')
    s.win(((vx0,d),(vx0,y1)),0.5,1.3,0.6,3.4,'arch'); s.win(((vx1,y1),(vx1,d)),0.5,1.3,0.6,3.4,'arch')
    for hw,h in ((2.4,5.15),(1.6,5.65),(0.8,6.15)):
        s.box(cx-hw,cx+hw,d-0.02,d+0.22,h-0.52,h,mat='wall')
    # octagonal belfry over vestibule, copper dome approximated in pale trim
    s.cyl(cx,d-2.4,1.55,5.2,7.55,mat='wall',seg=8)
    for seg in (((cx-0.7,d-1.02),(cx+0.7,d-1.02)),((cx-0.7,d-3.78),(cx+0.7,d-3.78))):
        s.win(seg,0.5,0.75,5.9,7.25,'arch')
    s.cone(cx,d-2.4,1.95,7.55,9.05,mat='trim',seg=8)
    s.column(cx,d-2.4,9.0,9.2,0.05,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 9.2m from nomination storeys/ceilings + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
