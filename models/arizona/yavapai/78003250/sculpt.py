#!/usr/bin/env python3
"""Robinson, A. W., Building (78003250), 115 N. Grove, Prescott, Arizona.
Evidence read/viewed: NPS nomination inventory Text PDF (physical description) + Photos PDF viewed in cache-az5-1. 1899 Victorian melange residence, 2.5-story wood frame asymmetrical irregular plan, polygonal roofs, horizontal siding, windows articulated by structural framing, pronounced horizontal eaves with brackets, round turret at northwest corner, paired porch columns. Photo viewed: conical turret spire, porch, bay, small chimney.
MATCH: Chosen 59f723b1 (score 18.0, dist 22.0m, area 135.7m2, 11.2m front x 16.3m deep, east side N Grove = odd 115). West candidate a1df4f72 rejected wrong side; named tea-shop candidate c1723909 south-east rejected. identity_held assumptive nearest on correct side. Anchor = footprint ring vertex-mean (-112.47620465,34.54265985), never NRHP point [-112.47648192899999, 34.54250690600003].
Frame: u along front facade (W=11.15m), v depth (D=16.28m), front facade at +v, ANG=90deg. Openings placed on modelled walls (porch/main-block walls inset from footprint bbox where noted), porches attached to those walls.
No procedural generator; explicit dimensions/features from evidence above. Unseen elevations follow documented rhythm; inference flagged in README."""
import math, sys
from pathlib import Path
REF="78003250"; NAME="Robinson, A. W., Building"; GERS="59f723b1-40e6-4635-8dc2-10f3e843c933"
ANG=90; EAVE=6.8; TOTAL=10.2; W=11.153; D=16.276
U0=-5.577; U1=5.577; V0=-8.138; V1=8.138
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.4, 0.33, 0.28, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-112.47620465,34.54265985)
FOOTPRINTS=[
 {'gersId': '59f723b1-40e6-4635-8dc2-10f3e843c933', 'version': 2, 'outline': [[-112.4761307, 34.5426094], [-112.4761159, 34.5426898], [-112.4762786, 34.5427103], [-112.4762934, 34.5426299], [-112.4761307, 34.5426094]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c847e6ec781e5cc048c08d3974454140c2e6d2ae781e5cc0b76fffdb7645414038b23c597b1e5cc0e7d9f687774541403e1350977b1e5cc0772a85e574454140c847e6ec781e5cc048c08d3974454140",-112.47620465,34.54265985)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: polygonal/cross-gable roof, projecting bay, bracketed pronounced eaves all
    # round, side openings filled on modelled walls. Front west=+v, NW turret u-high/v-high.
    s.walls(U0,U1-2.5,V0,V1-2.0,0,EAVE)
    s.roof_hip(U0,U1-2.5,V0,V1-2.0,EAVE,TOTAL,2.9,over=0.7)
    s.roof_gable(U0+0.6,U0+5.4,V0+2.4,V1-2.0,EAVE-0.2,9.7,axis='v',over=0.45)  # front cross-gable
    s.pyramid(U0+3.0,V1-2.6,2.5,1.9,8.55,10.35,mat='roof')  # polygonal roof facet over bay
    tu,tv=U1-2.05,V1-2.25
    s.cyl(tu,tv,2.0,0,8.15,mat='wall',seg=14)
    s.cone(tu,tv,2.5,8.15,11.5,mat='roof',seg=14)
    Tf=((tu-1.0,tv+1.92),(tu+1.0,tv+1.92))
    s.win(Tf,0.5,0.95,1.1,3.15); s.win(Tf,0.5,0.92,4.15,6.35); s.win(Tf,0.5,0.85,6.7,7.95)
    s.box(U0,U1-2.5,V1-2.0,V1,0,0.42,mat='trim')
    Fm=((U0,V1-2.0),(U1-2.5,V1-2.0))
    s.win(Fm,0.68,1.25,0.42,2.78,'door')
    for t in (0.16,0.42):
        s.win(Fm,t,1.2,0.98,2.92)
    for t in (0.16,0.42,0.68):
        s.win(Fm,t,1.15,4.05,6.3)
    s.win(Fm,0.3,0.95,7.0,8.9)
    for seg in (((U0,V0),(U0,V1-2.0)),((U1-2.5,V1-2.0),(U1-2.5,V0))):
        for t in (0.18,0.42,0.66,0.88):
            s.win(seg,t,1.0,1.0,2.9); s.win(seg,t,1.0,4.05,6.25)
    BkM=((U1-2.5,V0),(U0,V0))
    for t in (0.2,0.45,0.8):
        s.win(BkM,t,1.0,4.05,6.25)
    s.win(BkM,0.62,1.1,0.35,2.6,'door')
    # projecting bay on front wall with polygonal cap
    s.box(U0+1.1,U0+4.9,V1-2.05,V1-0.95,0.42,6.45,mat='wall')
    Bf=((U0+1.1,V1-0.95),(U0+4.9,V1-0.95))
    s.win(Bf,0.5,2.0,0.98,2.95); s.win(Bf,0.5,2.0,4.05,6.2)
    s.pyramid(U0+3.0,V1-1.5,2.1,0.85,6.45,7.55,mat='roof')
    for u in (U0+0.55,U0+1.05,U0+5.6,U0+6.1,U1-3.15,U1-2.65):
        s.column(u,V1-0.3,0.42,3.38,0.12)
    s.box(U0-0.15,U1-2.3,V1-2.2,V1+0.15,3.38,3.64,mat='roof')
    s.rail(((U0+0.25,V1-0.15),(U1-2.7,V1-0.15)),0.42,1.25,n=10)
    # bracketed pronounced eaves: brackets + deep band on front and both sides
    s.brackets(Fm,6.45,n=11)
    s.brackets(((U0,V0),(U0,V1-2.0)),6.45,n=14)
    s.brackets(((U1-2.5,V1-2.0),(U1-2.5,V0)),6.45,n=14)
    s.band(U0,U1-2.5,V0,V1-2.0,6.42,6.8,mat='trim',off=0.16)
    s.chimney(U0+2.6,(V0+V1)/2,8.4,10.7,0.65)
    s.steps(((U0,V1),(U1,V1)),0.55,w=2.1,top=0.42,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 10.2m from nomination stories/form + photo proportion; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
