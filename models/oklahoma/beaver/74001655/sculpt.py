#!/usr/bin/env python3
"""Presbyterian Church (74001655), 3rd St. and Ave. E, Beaver City.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-ok1-2). Frame Presbyterian church, sanctuary 24x40 ft, basement extended 24 ft west for classrooms, vestibule enlarged 8x14 ft, belfry peak 34 ft above sanctuary floor with original bell, original siding, stained-glass windows same size as original, brick chimney removed; photo: white clapboard gabled nave, 3 tall windows long side, open belfry with steep pyramidal spire at front end, external basement stair.
MATCH: nearest/top 400.7 m2 named 'First Baptist Church Annex Youth Center' 22x26 m rejected wrong name/size; chosen 121.2 m2 15.9x9.4 m dist 19.3 fits 24x40 ft sanctuary+west extension; identity_held reassigned. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 19.5m (12.2m sanctuary + 7.3m west extension; footprint too-small), v north depth 7.4m, centre offset (-2.0,1.6) from anchor; front facade at -v (south) unless noted in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="74001655"; NAME="Presbyterian Church"; GERS="2a894d2f-3689-44b0-84e4-ccba8ed568cd"
ANG=0.0; EAVE=4.4; TOTAL=10.4; W=19.5; D=7.4; CU=-2.0; CV=1.6
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.35, 0.45, 0.52, 1]; TEXTURE="clapboard"
ANCHOR=(-100.52041926,36.81427695)
FOOTPRINTS=[
 {'gersId': '2a894d2f-3689-44b0-84e4-ccba8ed568cd', 'version': 2, 'outline': [[-100.5203324, 36.8143342], [-100.5205104, 36.8143335], [-100.5205099, 36.8142608], [-100.5204474, 36.814261], [-100.5204473, 36.8142486], [-100.5204286, 36.8142487], [-100.5204287, 36.8142638], [-100.5203779, 36.814264], [-100.520378, 36.8142774], [-100.520332, 36.8142775], [-100.5203324, 36.8143342]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000264344204d2159c0d581621a3c684240964eda0a502159c0c34483143c684240a16fc108502159c01835a9b23968424072929c024f2159c042b456b439684240a83231024f2159c02ae8514c39684240cc39c2b34e2159c0bfa7284d3968424096992db44e2159c089a8d3cb39684240ea831bdf4d2159c0b32781cd39684240b4e386df4d2159c09b6fe93d3a684240fcc3961e4d2159c0302fc03e3a684240264344204d2159c0d581621a3c684240",-100.52041926,36.81427695)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V0),(U1,V0)); Bk=((U1,V1),(U0,V1)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # sanctuary 24x40 ft (east 12.2 m) + 24 ft west basement/classroom extension (lower)
    SU0=U1-12.2
    s.walls(SU0,U1,V0,V1,0,EAVE)
    s.roof_gable(SU0,U1,V0,V1,EAVE,6.8,axis='u',over=0.4)
    s.walls(U0,SU0,V0+0.3,V1-0.3,0,2.7)
    s.roof_shed_u(U0,SU0,V0+0.3,V1-0.3,2.7,3.15,over=0.25)
    for t in (0.25,0.55,0.85):
     s.win(((U0,V0+0.3),(SU0,V0+0.3)),t,0.9,0.9,2.2)
     s.win(((SU0,V1-0.3),(U0,V1-0.3)),t,0.9,0.9,2.2)
    s.steps(((U0,V0+0.3),(SU0,V0+0.3)),0.12,w=1.4,top=0.5,n=3)  # external basement stair
    s.box(U1-2.6,U1+0.2,CV-1.3,CV+1.3,0,5.0,mat='wall')
    SF=((SU0,V0),(U1,V0)); SB=((U1,V1),(SU0,V1))
    for t in (0.20,0.45,0.70):
     s.win(SF,t,1.0,1.4,3.8,'gothic'); s.win(SB,t,1.0,1.4,3.8,'gothic')
    s.win(Rt,0.5,1.3,0.1,2.9,'door')
    s.win(((SU0,V1),(SU0,V0)),0.5,1.0,1.5,3.7,'gothic')
    # open belfry + spire, peak approx 10.4 m above floor incl basement
    for du,dv in [(-0.75,-0.75),(0.75,-0.75),(-0.75,0.75),(0.75,0.75)]:
     s.column(U1-1.2+du,CV+dv,5.0,7.7,0.11)
    s.box(U1-2.2,U1-0.2,CV-1.0,CV+1.0,7.65,7.9,mat='trim')
    s.pyramid(U1-1.2,CV,1.25,1.25,7.9,TOTAL,mat='roof')
    s.cyl(U1-1.2,CV,0.32,6.8,7.55,mat='accent',seg=10)
    s.steps(Rt,0.5,w=1.8,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total (belfry peak, 34 ft) 10.4m from nomination dimensions/form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
