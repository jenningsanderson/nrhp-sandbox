#!/usr/bin/env python3
"""Head House (78003234), 309 E. Gurley, Prescott, Arizona.
Evidence read/viewed: NPS nomination inventory Text PDF (physical description) + Photos PDF viewed in cache-az5-1. Shingle Style influence, 1.5-story wood frame irregular massing, rectangular plan 35ft deep x 40ft wide porch included, gambrel roof over upper story, shed roof over one-story rear portion, shingled gables/original roof, horizontal siding elsewhere, second-story rectangular bay windows and dormers. Photo viewed: gambrel front, dormers, chimney, bay windows.
MATCH: Chosen 09130667 (score 27.5, dist 12.5m, area 160.5m2, corner footprint with NW protrusion, south side E Gurley = odd 309 at Alarcon corner). Duplicate with Gage/Murphy 105 S Alarcon resolved: corner/north-frontage footprint to Head, larger southern footprint 566cc23a to Gage. identity_held both; footprint wider (19.6m) than 40ft nomination width. Anchor = footprint ring vertex-mean (-112.46562380,34.54165082), never NRHP point [-112.46574312899997, 34.54179462700006].
Frame: u along front facade (W=19.61m), v depth (D=12.55m), front facade at +v, ANG=0deg. Openings placed on modelled walls (porch/main-block walls inset from footprint bbox where noted), porches attached to those walls.
No procedural generator; explicit dimensions/features from evidence above. Unseen elevations follow documented rhythm; inference flagged in README."""
import math, sys
from pathlib import Path
REF="78003234"; NAME="Head House"; GERS="09130667-ae54-435f-88c1-0ab30be042e3"
ANG=0; EAVE=3.8; TOTAL=7.6; W=19.614; D=12.546
U0=-6.382; U1=13.232; V0=-7.752; V1=4.795
WALL=[0.9, 0.86, 0.78, 1]; ROOF=[0.44, 0.36, 0.3, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-112.46562380,34.54165082)
FOOTPRINTS=[
 {'gersId': '09130667-ae54-435f-88c1-0ab30be042e3', 'version': 1, 'outline': [[-112.4656794, 34.5416942], [-112.4656924, 34.541681], [-112.4656934, 34.5415822], [-112.4654802, 34.5415807], [-112.4654795, 34.541647], [-112.4656524, 34.5416483], [-112.4656521, 34.5416799], [-112.465661, 34.5416933], [-112.4656794, 34.5416942]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000f05af8b0cd1d5cc069b74c3c56454140baff7ee7cd1d5cc0aaee91cd55454140a3bdb0ebcd1d5cc0418cc69052454140e0fb766dca1d5cc08852318452454140575d876aca1d5cc0fe7c5bb0544541407353b93fcd1d5cc08d3743bb544541401434773ecd1d5cc045b357c4554541407381cb63cd1d5cc02dfbbf3456454140f05af8b0cd1d5cc069b74c3c56454140",-112.46562380,34.54165082)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: shrink to documented 40ft wide x 35ft deep incl porch (12.2x10.7m);
    # gambrel upper storey (inset walls + shed lower planes + shallow gable), 2nd-storey bays;
    # ALL openings on modelled walls (floating Rt/Fm windows removed). Front north=+v.
    A0=U0+3.4; A1=A0+12.2; B0=V0+1.0; B1=B0+10.7
    s.walls(A0,A1,B0,B1-1.9,0,3.65)
    s.box(A0,A1,B1-1.9,B1,0,0.38,mat='trim')  # porch deck within documented depth
    # gambrel: inset upper walls, steep shed planes over side strips, shallow gable on top
    s.walls(A0+1.55,A1-1.55,B0+0.4,B1-1.15,3.65,6.05)
    # steep lower gambrel planes as explicit roof quads (no shed end triangles)
    s.B.roof_quad('roof',(T(A0-0.25,B0+0.2),3.65),(T(A0-0.25,B1-1.0),3.65),(T(A0+1.55,B1-1.0),6.05),(T(A0+1.55,B0+0.2),6.05))
    s.B.roof_quad('roof',(T(A1+0.25,B1-1.0),3.65),(T(A1+0.25,B0+0.2),3.65),(T(A1-1.55,B0+0.2),6.05),(T(A1-1.55,B1-1.0),6.05))
    s.roof_gable(A0+1.55,A1-1.55,B0+0.4,B1-1.15,6.05,TOTAL,axis='v',over=0.35)
    Fm=((A0,B1-1.9),(A1,B1-1.9))
    s.win(Fm,0.5,1.25,0.38,2.75,'door')
    for t in (0.16,0.84):
        s.win(Fm,t,1.25,0.95,2.85)
    Fu=((A0+1.55,B1-1.15),(A1-1.55,B1-1.15))
    s.win(Fu,0.5,1.15,4.15,5.85)
    for seg in (((A0,B0),(A0,B1-1.9)),((A1,B1-1.9),(A1,B0))):
        for t in (0.28,0.62):
            s.win(seg,t,1.0,0.95,2.8)
    for seg in (((A0+1.55,B0+0.4),(A0+1.55,B1-1.15)),((A1-1.55,B1-1.15),(A1-1.55,B0+0.4))):
        s.win(seg,0.45,0.95,4.15,5.8)
    BkM=((A1,B0),(A0,B0))
    s.win(BkM,0.5,1.1,0.35,2.6,'door'); s.win(BkM,0.2,0.95,0.95,2.8); s.win(BkM,0.8,0.95,0.95,2.8)
    # second-storey rectangular bays projecting from gambrel front, both sides of centre
    for cu in (A0+3.1,A1-3.1):
        s.box(cu-1.35,cu+1.35,B1-1.9,B1-0.85,3.5,6.15,mat='wall')
        s.win(((cu-1.35,B1-0.85),(cu+1.35,B1-0.85)),0.5,1.85,4.05,5.95)
        s.win(((cu+1.35,B1-0.85),(cu+1.35,B1-1.9)),0.5,0.65,4.1,5.9)
        s.box(cu-1.5,cu+1.5,B1-2.0,B1-0.7,6.15,6.4,mat='roof')
    s.dormer((A0+A1)/2,B1-2.6,'N',5.15,w=1.25,h=1.3,depth=1.35)
    s.dormer(A0+0.85,(B0+B1)/2,'W',4.35,w=1.15,h=1.25,depth=1.3)  # gambrel side dormers
    s.dormer(A1-0.85,(B0+B1)/2,'E',4.35,w=1.15,h=1.25,depth=1.3)
    s.chimney(A0+4.2,(B0+B1)/2-0.6,6.2,8.35,0.72)
    for u in (A0+4.6,A1-4.6):
        s.column(u,B1-0.35,0.38,3.2,0.13)
    s.box(A0+4.2,A1-4.2,B1-2.05,B1+0.12,3.2,3.46,mat='roof')
    s.steps(((A0,B1),(A1,B1)),0.5,w=2.1,top=0.38,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 7.6m from nomination stories/form + photo proportion; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
