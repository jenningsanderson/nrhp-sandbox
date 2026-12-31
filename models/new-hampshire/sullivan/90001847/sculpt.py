#!/usr/bin/env python3
"""Farwell School (90001847), NH 12A S of Hope Hill Cemetery, Charlestown.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF. 1890 Romanesque Revival two-room random-rubble stone school, symmetric rectangle shallow projecting pavilion, NE corner turret conical cap curved windows, rear/west 1926 stone bathroom addition T-plan, hipped asphalt roof deep eaves exposed rafters dark green, octagonal belfry over south classroom, large corbelled brick chimney behind turret, east facade: south third 3 tall windows granite surrounds, center pavilion 18in projection wide masonry arch recessed entry 4 granite steps, 2 panelled openings + inscribed stone, shingle gable paired round-headed windows, north elliptical stained glass, turret; north side turret+2 tall windows, south 4 tall, rear 2+2. Photos: interior + exterior front/turret viewed.
MATCH: Chosen 2df263ba score36.5 dist3.5m but area1224.7m2 is a merged ML footprint (historic school east segment + large later school block west/southwest); modelled historic east block only within footprint, identity_held merged-footprint flag. No other candidate within 185m.
Frame: u at 0.0deg from east, v=u+90deg; anchor=footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="90001847"; NAME="Farwell School"; GERS="2df263ba-4bf3-4df9-a980-6fb72721dcf4"
ANG=0.0; EAVE=6.5; TOTAL=14.0
WALL=[0.59, 0.51, 0.42, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.52, 0.30, 0.24, 1]; TEXTURE="stone"  # stage6: brick accent (chimney), glazing roof mat
ANCHOR=(-72.3881650,43.3096012)
FOOTPRINTS=[{'gersId': '2df263ba-4bf3-4df9-a980-6fb72721dcf4', 'version': 4, 'outline': [[-72.3884215, 43.3095504], [-72.3887033, 43.3095106], [-72.3886432, 43.3092849], [-72.3882425, 43.3093414], [-72.3883074, 43.3095852], [-72.3881834, 43.3096027], [-72.3881788, 43.3095858], [-72.3881178, 43.3095944], [-72.388122, 43.3096102], [-72.3880082, 43.3096262], [-72.387998, 43.3095879], [-72.3878807, 43.3096045], [-72.3879038, 43.309691], [-72.3879177, 43.309689], [-72.3879339, 43.3097499], [-72.3880493, 43.3097337], [-72.3880412, 43.3097036], [-72.3881084, 43.3096941], [-72.3881002, 43.3096633], [-72.3884389, 43.3096155], [-72.3884215, 43.3095504]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000150000000de4d9e5db1852c05b3bf6589fa745403a56ce83e01852c0f761180b9ea745400574ba87df1852c0c552c9a596a74540b51a12f7d81852c04126be7f98a74540def24707da1852c0aea9e27ca0a7454068f62fffd71852c06ca0af0fa1a7454009c0e4ebd71852c02b27eb81a0a74540b67f0aecd61852c02b830fcaa0a74540eb36a8fdd61852c007c1994ea1a745401c655820d51852c00c7ed1d4a1a74540753a90f5d41852c060de8893a0a74540f94f9209d31852c0e318c91ea1a74540a0bf756ad31852c0ca6e66f4a3a7454088c2c2a4d31852c029779fe3a3a745409f60b5e8d31852c03a387de2a5a74540162fbbccd51852c00bfc975aa5a745400ae0c1aad51852c00bba185ea4a7454062539dc4d61852c0d0a1670ea4a745408ca438a2d61852c0be22090ca3a74540a1ffd42edc1852c0d76a0f7ba1a745400de4d9e5db1852c05b3bf6589fa74540",-72.3881650,43.3096012)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(8,20,-2,15,0,6.5); s.roof_hip(8,20,-2,15,6.5,9.6,3.4,over=.5)
    s.walls(20,21.3,3.8,9.2,0,6.9); s.roof_gable(20,21.3,3.8,9.2,6.9,9.4,axis='u',over=.35)
    s.cyl(19.2,14.2,2.3,0,7.6,mat='wall',seg=14); s.cone(19.2,14.2,2.65,7.6,10.8,mat='roof',seg=14)
    # Stage 5: historic extent tightened inside merged footprint - 1926 rear addition pulled east/shrunk (u3-8), later school block west/southwest not modelled/absorbed
    s.walls(3,8,3,10,0,5.0); s.roof_hip(3,8,3,10,5.0,7.4,1.8,over=.4)
    F=((20,-2),(20,15))
    for v in (-0.5,1.2,2.9): s.win(F,(v+2)/17,1.0,1.6,5.2,'arch','roof')
    s.win(F,(11.8+2)/17,1.1,2.6,4.4,'disc','roof')
    P=((21.3,3.8),(21.3,9.2)); s.win(P,.5,2.2,0,4.3,'arch','roof')
    for t in (.35,.65): s.win(P,t,.75,5.0,6.4,'arch','roof')  # paired round-headed shingle-gable windows
    s.box(21.3,21.48,5.9,7.1,4.5,4.95,mat='trim')  # inscribed stone above arch
    for seg,ts in ((((8,-2),(20,-2)),(.3,.45,.6,.75)),(((20,15),(8,15)),(.45,.65)),(((8,15),(8,-2)),(.18,.82))):
        for t in ts: s.win(seg,t,1.0,1.6,5.2,'arch','roof')
    for t in (.3,.7): s.win(((3,3),(3,10)),t,.6,3.2,4.5,'rect','roof')
    # turret curved windows on east/north/diagonal tangent planes
    s.win(((21.45,13.2),(21.45,15.2)),.5,.7,2.0,4.8,'arch','roof'); s.win(((18.2,16.45),(20.2,16.45)),.5,.7,2.0,4.8,'arch','roof')
    s.win(((20.05,16.25),(21.35,14.95)),.5,.65,2.0,4.8,'arch','roof')
    s.chimney(16.8,11.8,8.6,11.6,1.1,mat='accent'); s.box(16.15,17.45,11.15,12.45,10.9,11.25,mat='accent')  # stage6: corbelled brick chimney cap course
    s.cyl(13.5,1.5,1.35,8.8,11.8,mat='trim',seg=8); s.cone(13.5,1.5,1.65,11.8,14.0,mat='roof',seg=8)
    s.band(8,20,-2,15,0,1.0,mat='trim',off=.1)  # stage6: granite base (was dark green accent)
    s.steps(P,.5,w=2.6,top=.8,n=4)
    s.brackets(((20.4,3.8),(20.4,9.2)),6.85,n=6)
    s.brackets(((20.45,-2),(20.45,15)),6.45,n=12)  # exposed rafter tails, deep eaves
    s.band(8,20,-2,15,5.55,5.85,mat='trim',off=.09)  # granite string course
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"one-story stone school eave/hip + belfry total from photo proportion; no Overture height used except as noted.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
