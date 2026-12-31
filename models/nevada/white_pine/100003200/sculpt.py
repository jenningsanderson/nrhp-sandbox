#!/usr/bin/env python3
"""Lund Grade School (30 W Center St., Lund).
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache tranche2-1).
1915 Craftsman 1.5-story grade school, hipped asphalt roof open eaves notched rafter tails, central square cupola bell tower pyramidal roof finial, tall gabled dormers side elevations, 2/2 sash paired, entry concrete-block pilasters cast lintel 'Lund School 1915', additions W.
MATCH: POLYGON-OVERLAP match: score 30.0 dist 42.7m but polygon-overlap 1.00 and only plausible candidate (next 460m); flagged exception to >=34/<=25 rule. Chosen GERS 68a6d7b1-e861-464d-863a-7170a750153c v2, 797.7 m2,
dist 42.7 m, score 30.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['polygon-overlap 1.00 of footprint'].
Anchor = footprint ring vertex-mean (-115.00846253809524, 38.8582928), never NRHP point.
Frame u at 0 deg (footprint long axis), front -v. Heights eave 4.6 /
total 9.0 m from text/photos/Overture height 4.290463447570801.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; sign lettering not modelled. Stage-5 fix applied 2026-12-30 per JUDGE.md; pending independent re-judge."""
import math, sys
from pathlib import Path
REF="100003200"; NAME="Lund Grade School"; GERS="68a6d7b1-e861-464d-863a-7170a750153c"
ANG=0; EAVE=4.6; TOTAL=9.0
WALL=[0.72, 0.66, 0.56, 1]; ROOF=[0.34, 0.30, 0.26, 1]; ACCENT=[0.24, 0.30, 0.34, 1]; TEXTURE="ashlar"
ANCHOR=(-115.00846253809524, 38.8582928)
FOOTPRINTS=[
 {'gersId': '68a6d7b1-e861-464d-863a-7170a750153c', 'version': 2, 'outline': [[-115.0084569, 38.8583684], [-115.0085293, 38.8583684], [-115.0085293, 38.8583287], [-115.008709, 38.8583266], [-115.008709, 38.8582932], [-115.0087359, 38.8582932], [-115.0087305, 38.8581553], [-115.0085267, 38.8581532], [-115.0085267, 38.858289], [-115.0084355, 38.8582848], [-115.0084328, 38.858147], [-115.0082102, 38.858147], [-115.0082182, 38.8582995], [-115.0082531, 38.8582995], [-115.0082531, 38.8583287], [-115.0083952, 38.8583287], [-115.0084006, 38.8583162], [-115.0084247, 38.8583183], [-115.0084194, 38.8583433], [-115.0083925, 38.8583684], [-115.0084247, 38.8583914], [-115.0084569, 38.8583684]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000160000003c3bcf8e8ac05cc0bef50604df6d4340b3237abe8bc05cc0bef50604df6d4340b3237abe8bc05cc0eedbffb6dd6d4340938b31b08ec05cc0b82462a5dd6d4340938b31b08ec05cc08930348ddc6d4340463305218fc05cc08930348ddc6d434093fe5e0a8fc05cc0cd316a08d86d4340246992b38bc05cc0977accf6d76d4340246992b38bc05cc01ec2f869dc6d434007280d358ac05cc0b353bd46dc6d4340ad0dba298ac05cc08c14cac2d76d4340971f138486c05cc08c14cac2d76d4340d90ea1a586c05cc02a560dc2dc6d4340cda5023887c05cc02a560dc2dc6d4340cda5023887c05cc0eedbffb6dd6d4340605c058c89c05cc0eedbffb6dd6d43401391aba289c05cc04150244edd6d4340a2bec0078ac05cc07707c25fdd6d4340b9e985f189c05cc0d01e7931de6d43400742b28089c05cc0bef50604df6d4340a2bec0078ac05cc07615f7c4df6d43403c3bcf8e8ac05cc0bef50604df6d4340",-115.00846253809524,38.8582928)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def fr(v,u,w,a,b,k='rect',m='accent'): s.win(((30,v),(-30,v)),(30-u)/60,w,a,b,k,m)
    def bk(v,u,w,a,b,k='rect',m='accent'): s.win(((-30,v),(30,v)),(u+30)/60,w,a,b,k,m)
    def lf(u,v,w,a,b,k='rect',m='accent'): s.win(((u,-30),(u,30)),(v+30)/60,w,a,b,k,m)
    def rt(u,v,w,a,b,k='rect',m='accent'): s.win(((u,30),(u,-30)),(30-v)/60,w,a,b,k,m)

    # Stage-5: historic 60x52ft block at east of footprint, projecting north bay,
    # west additions as separate lower masses; cupola centred/enlarged, TOTAL
    # reconciled to cupola finial (9.0) not the 7.2 roof figure.
    s.box(2.8,21.7,-16.0,0.7,0,0.4,mat='trim'); s.box(5.8,18.4,0.5,4.0,0,0.4,mat='trim')
    s.walls(3.0,21.5,-15.8,0.5,0.4,4.60)  # historic main block
    s.walls(6.0,18.2,0.5,3.8,0.4,4.60)  # 40ft projecting north bay
    s.roof_hip(3.0,21.5,-15.8,0.5,4.60,6.65,5.6,over=0.55)
    s.roof_hip(6.0,18.2,0.5,3.8,4.60,5.85,2.6,over=0.5)
    s.band(3.0,21.5,-15.8,0.5,3.92,4.28,mat='trim',off=0.10)  # concrete stringcourse/lintel
    s.band(6.0,18.2,0.5,3.8,3.92,4.28,mat='trim',off=0.10)
    s.walls(-5.4,2.4,-15.2,-0.6,0.35,3.55,mat='trim')  # SW addition, separate mass
    s.roof_hip(-5.4,2.4,-15.2,-0.6,3.55,4.55,2.8,over=0.4)
    s.walls(-23.2,-6.2,-15.2,3.6,0.35,3.55,mat='trim')  # west classroom addition
    s.roof_hip(-23.2,-6.2,-15.2,3.6,3.55,4.85,4.5,over=0.4)
    s.walls(-6.2,3.0,0.2,3.8,0.35,3.30,mat='trim'); s.roof_hip(-6.2,3.0,0.2,3.8,3.30,4.05,2.2,over=0.35)  # hyphen
    for c in (8.3,12.1,15.9):  # paired 2/2 sash, north bay
        if c!=12.1:
            for d in (-0.62,0.62): bk(3.82,c+d,1.0,1.05,3.75)
    bk(3.82,12.1,1.8,0.4,3.15,'door')  # entry, pilasters + cast lintel below
    for u in (10.85,13.35): s.box(u-0.26,u+0.26,3.78,4.05,0.4,3.85,mat='trim')
    s.box(10.5,13.7,3.78,4.08,3.55,3.95,mat='trim'); s.steps(((-6,3.85),(24,3.85)),(12.1+6)/30,w=3.2,top=0.6,n=3)
    for c in (-12.5,-7.6,-2.7):  # paired windows E/W side elevations
        for d in (-0.62,0.62): rt(21.52,c+d,1.0,1.05,3.75); lf(2.98,c+d,1.0,1.05,3.75)
    for c in (7.5,12.25,17.0):
        for d in (-0.62,0.62): fr(-15.82,c+d,1.0,1.05,3.75)
    s.dormer(21.15,-7.6,'E',4.80,w=2.5,h=1.70,depth=1.9)  # tall gabled side dormers
    s.dormer(3.35,-7.6,'W',4.80,w=2.5,h=1.70,depth=1.9)
    s.dormer(12.25,-15.45,'S',4.80,w=2.5,h=1.70,depth=1.9)
    s.brackets(((3.0,-16.35),(21.5,-16.35)),4.52,n=16); s.brackets(((6.0,4.35),(18.2,4.35)),4.52,n=11)
    cu,cv=12.25,-7.65  # centred square cupola/bell tower, open sides
    s.box(cu-1.85,cu+1.85,cv-1.85,cv+1.85,6.05,6.40,mat='trim')
    for du in (-1.55,1.55):
        for dv in (-1.55,1.55): s.column(cu+du,cv+dv,6.40,8.05,0.16)
    s.walls(cu-1.62,cu+1.62,cv-1.62,cv+1.62,6.40,8.05)
    for a,b,k in [(fr,cv-1.64,'arch'),(bk,cv+1.64,'arch')]: a(b,cu,1.35,6.7,7.9,k)
    lf(cu-1.64,cv,1.35,6.7,7.9,'arch'); rt(cu+1.64,cv,1.35,6.7,7.9,'arch')
    s.pyramid(cu,cv,2.05,2.05,8.05,9.00); s.column(cu,cv,9.00,9.40,0.07)
    s.chimney(4.2,-12.5,4.60,7.45,0.8,mat='wall')  # west chimney (Photo 4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6/total 9.0 m from Section 7/photos; Overture height 4.290463447570801. Match: POLYGON-OVERLAP match: score 30.0 dist 42.7m but polygon-overlap 1.00 and only plausible candidate (next 460m); flagged exception to >=34/<=25 rule",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
