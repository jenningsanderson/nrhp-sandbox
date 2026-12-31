#!/usr/bin/env python3
"""Lawler-Hetherington Double House (78003237), 223 E. Union, Prescott, Arizona.
Evidence read/viewed: NPS nomination inventory Text PDF (physical description) + Photos PDF viewed in cache-az5-1. 1894 Double House, two-story wood frame symmetrical massing, common wall divides along north-south axis, entry to each unit from east or west side marked by porch under second-story extension, plan excluding porches approx 45ft square, low-profile roof central hipped with secondary hipped/gabled portions, no ornamental detailing, clapboard primary material. Photo viewed: low hip roof, side porch, chimney.
MATCH: Chosen 502d195d (score 20.9, dist 19.1m, area 244.2m2; main north block 14.5x14.4m = 47ft square vs nomination 45ft square excl porches, plus rear wing in footprint L-shape; south side E Union = odd 223, NRHP point longitude inside footprint span). Same GERS was nearest for Marks 203/Peter 211 but rejected for them (west lots, no footprint); see report. identity_held. Anchor = footprint ring vertex-mean (-112.46702500,34.54059667), never NRHP point [-112.46698252399995, 34.54087369400003].
Frame: u along front facade (W=14.49m), v depth (D=20.23m), front facade at +v, ANG=0deg. Openings placed on modelled walls (porch/main-block walls inset from footprint bbox where noted), porches attached to those walls.
No procedural generator; explicit dimensions/features from evidence above. Unseen elevations follow documented rhythm; inference flagged in README."""
import math, sys
from pathlib import Path
REF="78003237"; NAME="Lawler-Hetherington Double House"; GERS="502d195d-c049-4818-87b4-c696d5953e67"
ANG=0; EAVE=6.2; TOTAL=8.2; W=14.488; D=20.229
U0=-6.877; U1=7.611; V0=-8.696; V1=11.533
WALL=[0.89, 0.85, 0.77, 1]; ROOF=[0.36, 0.33, 0.31, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-112.46702500,34.54059667)
FOOTPRINTS=[
 {'gersId': '502d195d-c049-4818-87b4-c696d5953e67', 'version': 2, 'outline': [[-112.466942, 34.540571], [-112.466942, 34.540701], [-112.4671, 34.540701], [-112.4671, 34.540518], [-112.467033, 34.540518], [-112.467033, 34.540571], [-112.466942, 34.540571]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000003fc8b260e21d5cc04015376e314541403fc8b260e21d5cc00ef5bbb0354541408bfd65f7e41d5cc00ef5bbb0354541408bfd65f7e41d5cc01d739eb12f454140c74961dee31d5cc01d739eb12f454140c74961dee31d5cc04015376e314541403fc8b260e21d5cc04015376e31454140",-112.46702500,34.54059667)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: mirrored twin side-entry porches under 2nd-storey extensions; floating rear
    # opening removed (rear window now on rear-wing back wall only). Front north=+v, main 45ft square.
    M0=V1-14.4
    s.walls(U0,U1,M0,V1,0,EAVE)
    s.roof_hip(U0,U1,M0,V1,EAVE,TOTAL,3.6,over=0.45)
    s.walls(U0,U0+6.1,V0,M0,0,5.4)
    s.roof_gable(U0,U0+6.1,V0,M0,5.4,7.4,axis='v',over=0.38)
    Fm=((U0,V1),(U1,V1))
    for t in (0.16,0.38,0.62,0.84):
        s.win(Fm,t,1.1,1.0,2.9); s.win(Fm,t,1.1,4.05,5.9)
    # side walls of main block only (modelled segments), mirrored
    for seg in (((U1,M0),(U1,V1)),((U0,V1),(U0,M0))):
        s.win(seg,0.72,1.25,0.35,2.75,'door')
        s.win(seg,0.38,1.05,1.0,2.9); s.win(seg,0.38,1.05,4.05,5.9)
        s.win(seg,0.9,1.0,1.0,2.9); s.win(seg,0.9,1.0,4.05,5.9)
    # rear wing openings on its own walls
    s.win(((U0+6.1,V0),(U0,V0)),0.5,1.0,1.0,2.85)
    s.win(((U0,V0),(U0,M0)),0.45,0.95,1.0,2.85)
    s.win(((U0+6.1,M0),(U0+6.1,V0)),0.45,0.95,1.0,2.85)
    # twin porches: deck, columns, porch roof, second-storey extension box above with window, steps
    for uu,sgn in ((U0,-1),(U1,1)):
        a,b=(uu-1.8,uu) if sgn<0 else (uu,uu+1.8)
        s.box(a,b,V1-5.6,V1-1.5,0,0.38,mat='trim')
        s.box(a-0.12,b+0.12,V1-5.75,V1-1.35,3.2,3.5,mat='roof')
        for v in (V1-2.0,V1-5.1):
            s.column(a+0.32 if sgn<0 else b-0.32,v,0.38,3.2,0.14)
        s.walls(a+0.15,b-0.15,V1-5.3,V1-1.8,3.5,6.05,mat='wall')
        s.box(a,b,V1-5.45,V1-1.65,6.05,6.3,mat='roof')
        # extension window on its outer face
        outer=((b-0.15,V1-5.3),(b-0.15,V1-1.8)) if sgn>0 else ((a+0.15,V1-1.8),(a+0.15,V1-5.3))
        s.win(outer,0.5,1.05,4.05,5.85)
        s.steps(((a,V1-1.5),(b,V1-1.5)),0.5,w=1.7,top=0.38,n=2)
    s.chimney((U0+U1)/2,(M0+V1)/2,6.9,8.9,0.78)
    s.band(U0,U1,M0,V1,5.92,6.2,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 8.2m from nomination stories/form + photo proportion; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
