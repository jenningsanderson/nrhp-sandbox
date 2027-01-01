#!/usr/bin/env python3
"""US Post Office--Montrose Main (86000183), 321 S. First St., Montrose, Colorado.
Evidence: Nomination + Photo 1 viewed: Renaissance Revival one-story full basement terra cotta post office rigid symmetry massive, five arched windows three entrance oversized keystones, belt course wave pattern parapet balustrade molding quoins lanterns, loading dock rear.
MATCH: score38 dist2m margin4 over 311m2; chosen 831m2 oversize incl dock/grounds flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -48.9deg, W=38.3m D=23.1m centred CU=-7.12 CV=1.21 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86000183"; NAME='US Post Office--Montrose Main'; GERS="649bf7ac-de27-48b8-8517-c1a648b517d7"
ANG=-48.9; EAVE=6.0; TOTAL=8.4; W=38.3; D=23.1; CU=-7.12; CV=1.21
WALL=[0.82, 0.74, 0.62, 1]; ROOF=[0.5, 0.46, 0.42, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE='terra-cotta'
ANCHOR=(-107.87707724444445,38.478702444444444)
FOOTPRINTS=[
 {'gersId': '649bf7ac-de27-48b8-8517-c1a648b517d7', 'version': 1, 'outline': [[-107.8768763, 38.4786964], [-107.8771632, 38.4789557], [-107.8773642, 38.4788204], [-107.8772119, 38.4786826], [-107.8771068, 38.4785868], [-107.8770403, 38.4786318], [-107.8770288, 38.4786255], [-107.8769621, 38.4786707], [-107.8769416, 38.4786521], [-107.8768763, 38.4786964]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000A000000CDC8C5BD1EF85AC0415B73EC453D43404D501E7123F85AC0CCDD9D6B4E3D4340996B2CBC26F85AC02D54A3FC493D43405F8A613D24F85AC00615B078453D43405A468F8422F85AC00E260F55423D43408A71A36D21F85AC0AEE98BCE433D43409C69673D21F85AC00DC4B299433D434037D5A42520F85AC0D706DD14453D43401F20A9CF1FF85AC0B3D4D578443D4340CDC8C5BD1EF85AC0415B73EC453D4340",-107.87707724444445,38.478702444444444)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_hip(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,6,over=0.4)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=5; SB=4
    for i,(h0,h1) in enumerate([(0.9, 5.45)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.7,h0,h1,'arch')
            s.win(Bk,t,1.7,h0,h1,'arch')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.7,h0,h1,'arch')
            s.win(Rt,t,1.7,h0,h1,'arch')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,5.2,6.0,mat='trim',off=0.12)
    s.steps(F,0.5,w=4.4,top=0.9,n=6)
    for u in (CU-3.4,CU+3.4): s.column(u,CV+D2+1.2,0.9,4.6,0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'one-story monumental form/photo.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
