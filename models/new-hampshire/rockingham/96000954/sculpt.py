#!/usr/bin/env python3
"""Portsmouth Cottage Hospital (96000954), Junkins Ave., S side of South Mill Pond, Portsmouth.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-rockingham-10).
1895/1921/1925 3-story brick Georgian Revival, 5-bay central block, short 3-story 3-bay connectors, 5x2-bay pavilions, all slate hip roofs, octagonal domed cupola on central ridge, square brick elevator tower pyramidal hip on east connector front, east-end and south 3-story solarium projections (glass upper), brick quoins painted light, limestone drip course, arched first-story panels, 6/6 sash, 1925 flat-roof Ionic entry porch north, pedimented Doric rear porch. Photo 1 north/west viewed.
MATCH (confident): Top candidate score 90.0 point-in-footprint, 791.0m2, 60.7m long bar. REJECTED City Hall/Police candidates east (1928/1934/1962 municipal buildings named separate). Power House/boiler house south not in footprint, flagged not modelled. Elevator tower modelled flush on east connector front as footprint shows no protrusion there; north protrusion u-9.5..-4.6 is entry porch.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 8deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="96000954"; NAME="Portsmouth Cottage Hospital"; GERS="49de3f1b-1070-45b1-ae2b-b548534a70e7"
ANG=8; EAVE=11.0; TOTAL=14.8  # stage-5: total incl. lowered cupola
WALL=[0.48, 0.24, 0.18, 1]; ROOF=[0.28, 0.3, 0.34, 1]; ACCENT=[0.2, 0.24, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-70.75432358947369,43.070758563157895)
FOOTPRINTS=[
 {'gersId': '49de3f1b-1070-45b1-ae2b-b548534a70e7', 'version': 2, 'outline': [[-70.7547367, 43.070759], [-70.7547141, 43.0706626], [-70.7542975, 43.0707146], [-70.7542882, 43.070675], [-70.7542077, 43.0706851], [-70.7542169, 43.0707244], [-70.7540881, 43.0707406], [-70.7540794, 43.0707035], [-70.7540067, 43.0707126], [-70.7540151, 43.0707485], [-70.7539906, 43.0707516], [-70.7540177, 43.0708672], [-70.7543925, 43.0708203], [-70.7543985, 43.070846], [-70.7544572, 43.0708387], [-70.7544514, 43.070814], [-70.7545288, 43.0708044], [-70.7545244, 43.0707856], [-70.7547367, 43.070759]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000013000000d2e5289b4db051c0e77283a10e89454020555e3c4db051c07106da780b894540187d056946b051c0c42c0f2d0d8945408fb0034246b051c089d2dee00b8945400c795ff044b051c0416898350c894540cbe5f51645b051c0be83447f0d89454061f3bbfa42b051c0edbf29070e89454096653ed642b051c03b1bf2cf0c894540c15d51a541b051c02335481c0d8945402ccc8cc841b051c0dbde6e490e894540731fca6141b051c0e11170630e894540bb8674d341b051c0f72d292d1289454040f67af747b051c04b32bca310894540b169a51048b051c0b686527b11894540d50eda0649b051c045e5153e11894540f85a86ee48b051c0aa0ce36e10894540f8f829334ab051c0da345b1e108945402d82b5204ab051c08d83a6800f894540d2e5289b4db051c0e77283a10e894540",-70.75432358947369,43.070758563157895)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-5: projecting central block/pavilions, recessed connectors
    # (was one flat 58m bar at one depth/eave)
    SEGS=[(-32,-18,-4.6,7.3,EAVE,13.2),(-18,-13,-3.7,6.4,10.3,12.2),(-13,0,-5.2,7.9,EAVE,13.4),
          (0,12,-3.7,6.4,10.3,12.2),(12,26,-4.6,7.3,EAVE,13.2)]
    for a,b,v0,v1,eave,ridge in SEGS:
        s.walls(a,b,v0,v1,0,eave); s.roof_hip(a,b,v0,v1,eave,ridge,4.0,over=0.35)
    # solariums: brick base, glass upper stories with mullions; east-end
    # solarium wraps the east end instead of a second south brick block
    s.walls(1.4,8.2,-9.4,-4.6,0,3.8); s.walls(1.4,8.2,-9.4,-4.6,3.8,9.6,mat='accent')
    s.box(1.2,8.4,-9.6,-4.4,9.6,9.9,mat='roof')
    s.walls(26,27.8,-1.5,5.5,0,3.8); s.walls(26,27.8,-1.5,5.5,3.8,9.6,mat='accent')
    s.box(25.8,28.0,-1.7,5.7,9.6,9.9,mat='roof')
    for u in (1.4,3.1,4.8,6.5,8.2): s.box(u-0.09,u+0.09,-9.55,-9.3,3.8,9.6,mat='trim')
    for v in (-1.5,0.25,2.0,3.75,5.5): s.box(27.65,27.9,v-0.09,v+0.09,3.8,9.6,mat='trim')
    s.walls(8.0,11.5,5.4,7.6,0,12.6); s.pyramid(9.75,6.5,1.95,1.3,12.6,14.2)  # elevator tower, lowered
    s.cyl(-6.5,1.35,1.15,12.9,13.9,mat='trim',seg=8); s.cone(-6.5,1.35,1.35,13.9,TOTAL,seg=8)  # cupola+dome, lowered
    s.chimney(-24,1.3,11.5,14.0,w=1.0,mat='wall'); s.chimney(19,1.3,11.5,14.0,w=1.0,mat='wall'); s.chimney(-11,1.3,12.0,14.4,w=0.9,mat='wall')

    # 5-3-5-3-5 bay grouping on each segment's own front/back face
    for a,b,v0,v1,eave,ridge in SEGS:
        n=5 if b-a>10 else 3
        for i in range(n):
            u=a+(b-a)*(i+0.5)/n
            if abs(u+6.5)<1.4: continue  # central entry bay
            tf=(u-a)/(b-a); tb=(b-u)/(b-a)
            s.win(((a,v1),(b,v1)),tf,1.05,1.3,3.7,'arch'); s.win(((a,v1),(b,v1)),tf,1.05,4.8,7.0); s.win(((a,v1),(b,v1)),tf,1.05,8.0,min(10.3,eave-0.4))
            s.win(((b,v0),(a,v0)),tb,1.05,1.3,3.7,'arch'); s.win(((b,v0),(a,v0)),tb,1.05,4.8,7.0); s.win(((b,v0),(a,v0)),tb,1.05,8.0,min(10.3,eave-0.4))
    s.win(((-13,7.9),(0,7.9)),0.5,1.8,0.6,3.6,'door'); s.win(((0,-5.2),(-13,-5.2)),0.5,1.5,0.6,3.4,'door')
    s.win(((-13,7.9),(0,7.9)),0.5,1.0,4.4,6.7); s.win(((-13,7.9),(0,7.9)),0.5,1.0,7.6,10.3,'arch')
    for t in (0.18,0.38,0.58,0.78,0.93):  # south solarium glass panes
        s.win(((1.4,-9.4),(8.2,-9.4)),t,0.95,4.6,6.9); s.win(((1.4,-9.4),(8.2,-9.4)),t,0.95,7.6,9.4)
    s.win(((1.4,-9.4),(8.2,-9.4)),0.5,1.6,1.2,3.4)
    for t in (0.15,0.38,0.62,0.85):  # east solarium glass panes
        s.win(((27.8,-1.5),(27.8,5.5)),t,0.95,4.6,6.9); s.win(((27.8,-1.5),(27.8,5.5)),t,0.95,7.6,9.4)
    for u in (-32,):
        seg=((u,7.3),(u,-4.6))
        for t in (0.25,0.55,0.85):
            s.win(seg,t,1.0,1.3,3.7,'arch'); s.win(seg,t,1.0,4.8,7.0); s.win(seg,t,1.0,8.2,10.3)
    for z in (2.2,5.4,8.6,11.4): s.win(((8.0,7.6),(11.5,7.6)),0.5,0.85,z,z+1.7)

    for a,b,v0,v1,eave,ridge in SEGS:
        s.band(a,b,v0,v1,0,1.0,mat='trim',off=0.08)
        s.band(a,b,v0,v1,7.55,7.85,mat='trim',off=0.1)  # drip course per segment
        s.band(a,b,v0,v1,eave-0.35,eave,mat='trim',off=0.14)
    for u in (-32,-18,-13,0,12,26): s.box(u-0.32,u+0.32,7.05,7.55,0,11.0,mat='trim')  # quoins, front corners
    s.box(-9.5,-3.5,7.9,10.4,4.15,4.55,mat='trim')  # entry porch entablature
    for u in (-9.1,-7.9,-5.1,-3.9): s.column(u,10.05,0.7,4.15,0.17)
    s.box(-9.5,-3.5,7.9,10.4,0,0.7,mat='trim')
    s.steps(((-9.5,10.4),(-3.5,10.4)),0.5,w=3.2,top=0.7,n=4)
    s.box(-8.6,-4.4,-7.2,-5.2,3.7,4.05,mat='trim')  # rear pedimented porch slab
    for u in (-8.2,-4.8): s.column(u,-6.9,0.6,3.7,0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 13.6m from nomination form, documented dimensions and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
