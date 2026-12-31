#!/usr/bin/env python3
"""Black, Arthur F., House (93001324), 707 Cerbat Ave., Kingman.
Evidence: Arthur F. Black House, Spanish Colonial Revival vernacular, 2-story wood frame stuccoed, stone foundation c.20in, plan c.34x51ft facing east, flat metal roof, 6/1 double-hung front windows, smaller 1/1 elsewhere, north side room projecting c.7ft with 3 windows, attached 2-story flat-roofed front porch with pseudo-arches on three open sides and wood balustrades, attached 1-car garage south c.11ft with roof sundeck, 3 steps (Text PDF Section 7 read; Photos PDF viewed).
MATCH: score90 point-in-footprint area67.2 rect8.5x7.9 far smaller than 34x51ft plan - footprint is split part of building, model uses nomination dims, identity_held too-small/split. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 10.4m at 91.9deg, v depth 15.5m, front facade at +v; openings only on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="93001324"; NAME='Black, Arthur F., House'; GERS="101cea92-ae00-4013-a081-f500dcadc594"
ANG=91.91; EAVE=6.4; TOTAL=7.0; W=10.4; D=15.5; CU=0.0; CV=0.0
WALL=[0.92, 0.87, 0.74, 1]; ROOF=[0.55, 0.57, 0.58, 1]; ACCENT=[0.23,0.25,0.27,1]; TEXTURE="stucco"
ANCHOR=(-114.05898912,35.19483698)
FOOTPRINTS=[
 {'gersId': '101cea92-ae00-4013-a081-f500dcadc594', 'version': 4, 'outline': [[-114.058953, 35.1948073], [-114.0589561, 35.1948839], [-114.0590433, 35.1948815], [-114.0590402, 35.1948049], [-114.058953, 35.1948073]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000012c0cde2c5835cc0d3421372ef9841409559ceefc5835cc02b82a4f4f198414011a38c5dc7835cc0378c82e0f19841408e098c50c7835cc0df4cf15def98414012c0cde2c5835cc0d3421372ef984140",-114.05898912,35.19483698)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (flat roof, 2 floor(s))
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,EAVE-0.25,EAVE+0.15,mat='roof'); s.band(U0,U1,V0,V1,EAVE-0.55,EAVE-0.25,mat='trim',off=0.07)
    # Stage 2: openings/features on modelled walls (front bays [0.2, 0.8], door t=0.5, 4 side bays/floor)
    s.win(F,0.2,0.95,0.95,2.60,'arch')
    s.win(F,0.8,0.95,0.95,2.60,'arch')
    s.win(Lf,0.20,0.9,0.95,2.60,'arch')
    s.win(Lf,0.40,0.9,0.95,2.60,'arch')
    s.win(Lf,0.60,0.9,0.95,2.60,'arch')
    s.win(Lf,0.80,0.9,0.95,2.60,'arch')
    s.win(Rt,0.20,0.9,0.95,2.60,'arch')
    s.win(Rt,0.40,0.9,0.95,2.60,'arch')
    s.win(Rt,0.60,0.9,0.95,2.60,'arch')
    s.win(Rt,0.80,0.9,0.95,2.60,'arch')
    s.win(Bk,0.3,0.9,0.95,2.60,'arch'); s.win(Bk,0.7,0.9,0.95,2.60,'arch')
    s.win(F,0.2,0.95,4.15,5.80,'arch')
    s.win(F,0.8,0.95,4.15,5.80,'arch')
    s.win(Lf,0.20,0.9,4.15,5.80,'arch')
    s.win(Lf,0.40,0.9,4.15,5.80,'arch')
    s.win(Lf,0.60,0.9,4.15,5.80,'arch')
    s.win(Lf,0.80,0.9,4.15,5.80,'arch')
    s.win(Rt,0.20,0.9,4.15,5.80,'arch')
    s.win(Rt,0.40,0.9,4.15,5.80,'arch')
    s.win(Rt,0.60,0.9,4.15,5.80,'arch')
    s.win(Rt,0.80,0.9,4.15,5.80,'arch')
    s.win(Bk,0.3,0.9,4.15,5.80,'arch'); s.win(Bk,0.7,0.9,4.15,5.80,'arch')
    s.win(F,0.5,1.15,0.25,2.55,'door')
    s.win(Bk,0.5,1.05,0.25,2.45,'door')
    # Stage 3: porch/features/materials refinement
    s.box(-5.20,5.20,V1,V1+2.0,0,0.28,mat='trim')  # porch deck
    s.column(-4.95,V1+1.75,0.28,3.3,0.13)
    s.column(-4.95,V1+1.75,3.55,6.4,0.12)
    s.column(-2.48,V1+1.75,0.28,3.3,0.13)
    s.column(-2.48,V1+1.75,3.55,6.4,0.12)
    s.column(0.00,V1+1.75,0.28,3.3,0.13)
    s.column(0.00,V1+1.75,3.55,6.4,0.12)
    s.column(2.48,V1+1.75,0.28,3.3,0.13)
    s.column(2.48,V1+1.75,3.55,6.4,0.12)
    s.column(4.95,V1+1.75,0.28,3.3,0.13)
    s.column(4.95,V1+1.75,3.55,6.4,0.12)
    s.box(-5.45,5.45,V1-0.2,V1+2.25,3.3,3.58,mat='roof')  # porch roof
    s.box(-5.40,5.40,V1-0.2,V1+2.2,6.25,6.6000000000000005,mat='roof')  # upper porch flat roof
    s.rail(((-5.20,V1+1.9),(5.20,V1+1.9)),3.8,4.65,n=11)  # wood balustrade
    s.win(((-5.20,V1+2.0),(5.20,V1+2.0)),0.2,1.5,0.35,2.9,'arch')  # pseudo-arch porch opening
    s.win(((-5.20,V1+2.0),(5.20,V1+2.0)),0.2,1.5,3.9,6.0,'arch')  # upper pseudo-arch
    s.win(((-5.20,V1+2.0),(5.20,V1+2.0)),0.5,1.5,0.35,2.9,'arch')  # pseudo-arch porch opening
    s.win(((-5.20,V1+2.0),(5.20,V1+2.0)),0.5,1.5,3.9,6.0,'arch')  # upper pseudo-arch
    s.win(((-5.20,V1+2.0),(5.20,V1+2.0)),0.8,1.5,0.35,2.9,'arch')  # pseudo-arch porch opening
    s.win(((-5.20,V1+2.0),(5.20,V1+2.0)),0.8,1.5,3.9,6.0,'arch')  # upper pseudo-arch
    s.steps(F,0.5,w=2.2,top=0.35,n=2)
    s.box(U0,U0+2.1,CV+1,CV+6,0,3.2,mat='wall')  # projecting north side room (approx)
    s.box(CU+1,U1+3.4,V0,V0+4.5,0,3.0,mat='wall')  # attached garage, roof sundeck
    s.rail(((CU+1,V0+4.5),(U1+3.4,V0+4.5)),3.0,3.9,n=8)
    s.band(U0,U1,V0,V1,0.0,0.45,mat='trim',off=0.05)  # foundation band
    # Stage 5 fix (judge largest discrepancy): 2-story pseudo-arch porch on three sides both levels with balustrades, north projecting room (3 windows), south garage with sundeck rail, enlarged 6/1 windows; split footprint remains
    for _seg,_lab in (((( -5.2,V1+2.02),(5.2,V1+2.02)),'front'),(((U0-0.02,V1),(U0-0.02,V1+2.0)),'side'),(((U1+0.02,V1+2.0),(U1+0.02,V1)),'side')):
        for _t in (0.22,0.5,0.78):
            s.win(_seg,_t,1.65,0.35,3.05,'arch'); s.win(_seg,_t,1.65,3.85,6.2,'arch')  # pseudo-arches, three open sides, both stories
    s.rail(((U0,V1+1.95),(U0,V1)),3.85,4.75,n=5); s.rail(((U1,V1),(U1,V1+1.95)),3.85,4.75,n=5)  # side wood balustrades
    s.rail(((-5.2,V1+1.95),(5.2,V1+1.95)),0.55,1.35,n=11)
    s.box(U0-2.15,U0+0.1,CV+0.8,CV+5.8,0,3.35,mat='wall')  # north projecting room
    for _t in (0.22,0.5,0.78): s.win(((U0-2.16,CV+0.8),(U0-2.16,CV+5.8)),_t,0.95,0.95,2.6,'rect')
    s.box(CU+0.8,U1+3.5,V0-0.2,V0+4.6,0,3.1,mat='wall')  # south garage
    s.win(((CU+0.8,V0-0.21),(U1+3.5,V0-0.21)),0.5,2.6,0.25,2.65,'door')
    s.rail(((CU+0.8,V0+4.55),(U1+3.5,V0+4.55)),3.1,4.0,n=8); s.rail(((U1+3.45,V0),(U1+3.45,V0+4.6)),3.1,4.0,n=6)  # sundeck balustrade
    for _t in (0.2,0.5,0.8): s.win(F,_t,1.25,3.95,5.95,'rect')  # 6/1 front windows, upper
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 7.0m from inventory stories/form and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Photos PDF (Arizona inventory form)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
