#!/usr/bin/env python3
"""Hotel Meeker (80000923), 560 Main St., Meeker.
Evidence: Two-story brick stretcher bond, altered with two wings added; main/north facade central core recessed ~5ft for balcony extending across, elaborate corbeled brick cornice, flat roof; fan-type lights, central doorway, two windows each side, 1/1 sash above, lettered sign arched cornice centrepiece (lettering not modelled); wing first floors storefront-like, second double-hung 1/1 with brick stringcourse segmental arch each window, round archivolt central door; thirty guest rooms second floor.
MATCH: point-in-footprint score90 but area3384m2 93x41.5m huge merged modern hotel complex; identity certain, historic block modelled at footprint centre-north, footprint_problem merged/oversize. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 42.0m at -11deg, v depth 19.0m, front facade at +v unless noted in evidence.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80000923"; NAME="Hotel Meeker"; GERS="9f78b16b-d451-4fd2-b96d-cfa2d66be977"
ANG=-11; EAVE=8.0; TOTAL=8.7; W=42.0; D=19.0; CX=0; CY=0
WALL=[0.62, 0.32, 0.24, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.88, 0.83, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-107.91282570000001,40.0371481)
FOOTPRINTS=[
 {'gersId': '9f78b16b-d451-4fd2-b96d-cfa2d66be977', 'version': 2, 'outline': [[-107.912566, 40.037413], [-107.913488, 40.037269], [-107.91339, 40.036901], [-107.913128, 40.036942], [-107.913145, 40.037007], [-107.912635, 40.037086], [-107.912625, 40.037049], [-107.912329, 40.037095], [-107.912402, 40.037371], [-107.912549, 40.037348], [-107.912566, 40.037413]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000425c397b67fa5ac0feb8fdf2c904444076525f9676fa5ac0cb13083bc5044440959f54fb74fa5ac04818062cb9044440f6436cb070fa5ac0a7ecf483ba04444061e0b9f770fa5ac08e5c37a5bc044440d68ba19c68fa5ac0da91ea3bbf044440c520b07268fa5ac0bdac8905be044440508c2c9963fa5ac02dec6987bf04444085b35bcb64fa5ac0cf68ab92c8044440d7bfeb3367fa5ac01749bbd1c7044440425c397b67fa5ac0feb8fdf2c9044440",-107.91282570000001,40.0371481)
T,_th=uv_transform(ANG)
X0=CX-W/2; X1=CX+W/2; Y0=CY-D/2; Y1=CY+D/2
F=((X0,Y1),(X1,Y1)); Bk=((X1,Y0),(X0,Y0)); Lf=((X0,Y0),(X0,Y1)); Rt=((X1,Y1),(X1,Y0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(X0,X1,Y0,Y1,0,8.0)
    s.box(X0-0.12,X1+0.12,Y0-0.12,Y1+0.12,8.0,8.28,mat='roof')
    s.band(X0,X1,Y0,Y1,7.65,8.25,mat='wall',off=0.07)
    # Stage 2: openings/features
    for i in range(11):
        t=(i+0.5)/11; s.win(F,t,1.15,4.6,7.2,'arch'); s.win(Bk,t,1.15,4.6,7.2,'arch')
        if i!=5: s.win(F,t,1.6,0.9,3.6,'arch')
    s.win(F,0.5,1.9,0.2,3.7,'door')
    for seg in (Lf,Rt):
        for t in (0.25,0.5,0.75): s.win(seg,t,1.15,1.0,3.6,'arch'); s.win(seg,t,1.15,4.6,7.2,'arch')
    # Stage 3: materials/refinement
    s.band(X0,X1,Y0,Y1,7.35,8.0,mat='trim',off=0.14)
    s.band(X0,X1,Y0,Y1,4.05,4.35,mat='trim',off=0.08)
    s.box(CX-7,CX+7,Y1-1.5,Y1,3.95,4.15,mat='trim')
    s.rail(((CX-7,Y1-0.1),(CX+7,Y1-0.1)),4.15,5.05,n=20)
    s.prism([(CX-2.6,Y1-0.2),(CX+2.6,Y1-0.2),(CX,Y1-0.2)],8.0,8.9,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 8.7m from nomination form, story count and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF" if "text+photos"!="none-substitute" else "substitute evidence, see README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
