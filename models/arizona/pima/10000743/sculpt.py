#!/usr/bin/env python3
"""Haynes Building (10000743), 312-314 E. Sixth St, Tucson.
Evidence: Haynes Building 1928 Joesler styled commercial block, rectangular plan filling lot, stuccoed masonry front (north), three segmental arches on pilasters with storefront windows/tile bases/recessed entrances, tiny circular ceramic-tile windows centred above arches, central tower Mission-tile roof with arched doorway + sculptural balcony wrought-iron railing, west parapet, east tile shed roof, brick-faced block side/rear/cornice band. Section 7 read; Photos stub, text-only.
MATCH: score 90.0 point-in-footprint, area 227.5m2; 247m2 neighbour 4.8m east rejected (point inside chosen, frontage/depth fits lot), margin 54.8. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 10m at 0deg, v depth 23m; openings on modelled walls, panelized walls/roofs.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="10000743"; NAME='Haynes Building'; GERS="14c477bb-3d51-41da-a1af-242763001f64"
ANG=0; EAVE=4.6; TOTAL=7.4; W=10; D=23
WALL=[0.9, 0.84, 0.72, 1]; ROOF=[0.62, 0.32, 0.2, 1]; ACCENT=[0.13, 0.17, 0.19, 1]; TEXTURE="stucco"
ANCHOR=(-110.96673995,32.22927760)
FOOTPRINTS=[
 {'gersId': '14c477bb-3d51-41da-a1af-242763001f64', 'version': 2, 'outline': [[-110.966683, 32.2293821], [-110.9667918, 32.2293823], [-110.9667925, 32.2291752], [-110.9666925, 32.2291708], [-110.966683, 32.2293821]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000059a65f22debd5bc0d7e484645c1d40409fc2b6eadfbd5bc0006432665c1d40402861a6eddfbd5bc0f286ea9c551d40407632384adebd5bc05d990178551d404059a65f22debd5bc0d7e484645c1d4040",-110.96673995,32.22927760)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def pwalls(s,u0,u1,v0,v1,h0,h1):
    nu=max(1,int(abs(u1-u0)/3.5)); nv=max(1,int(abs(v1-v0)/3.5))
    for i in range(nu):
        a=u0+(u1-u0)*i/nu; b=u0+(u1-u0)*(i+1)/nu
        s.seg((a,v1),(b,v1),h0,h1); s.seg((b,v0),(a,v0),h0,h1)
    for i in range(nv):
        a=v0+(v1-v0)*i/nv; b=v0+(v1-v0)*(i+1)/nv
        s.seg((u1,a),(u1,b),h0,h1); s.seg((u0,b),(u0,a),h0,h1)
def flat(s,u0,u1,v0,v1,h):
    n=max(1,int(abs(u1-u0)/3.0))
    for i in range(n):
        a=u0+(u1-u0)*i/n; b=u0+(u1-u0)*(i+1)/n
        s.box(a,b,v0,v1,h-0.18,h,mat='trim')
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.5,shed_v_step=1.4)
    # Stage 1 massing / Stage 2 openings / Stage 3 materials+features (final model)

    pwalls(s,-5,5,-11.5,11.5,0,4.6); flat(s,-5,5,-11.5,11.5,4.75)
    pwalls(s,-1.7,1.7,8.2,11.5,4.6,6.6); s.roof_hip(-1.7,1.7,8.2,11.5,6.6,7.7,1.1,over=0.35) # central tower
    s.roof_shed_u(1.7,5,8.2,11.5,5.7,4.9,over=0.25)  # east tile shed
    s.band(-5,-1.7,8.2,11.5,4.6,5.25,mat='wall',off=0.06)  # west parapet
    for t in (0.18,0.5,0.82):
        s.win(((-5,11.5),(5,11.5)),t,2.3,0.25,3.55,'arch')
        s.win(((-5,11.5),(5,11.5)),t,0.62,3.85,4.45,'disc')
    s.win(((-1.7,11.5),(1.7,11.5)),0.5,1.35,4.75,6.35,'arch')
    s.box(-1.25,1.25,11.5,12.35,4.68,4.86,mat='trim'); s.rail(((-1.25,12.3),(1.25,12.3)),4.86,5.65,n=7)
    for seg in (((5,-11.5),(5,11.5)),((-5,11.5),(-5,-11.5))):
        for t in (0.18,0.42,0.66,0.88): s.win(seg,t,1.15,1.2,3.4)
    for t in (0.3,0.7): s.win(((5,-11.5),(-5,-11.5)),t,1.15,1.2,3.4)
    s.band(-5,5,-11.5,11.5,4.35,4.6,mat='roof',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 7.4m from nomination stories/dimensions and text proportion; Overture height 3.540773630142212 not used as sole source.",photo_credit="NRHP nomination / substitute evidence in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
