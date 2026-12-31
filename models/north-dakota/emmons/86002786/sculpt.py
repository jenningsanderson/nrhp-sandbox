#!/usr/bin/env python3
"""Saints Peter and Paul Catholic Church Complex (86002786), First Ave., Strasburg.
Evidence read/viewed 2026-12-30: 1909-10 brick church, rock foundation, crossing gable roof, steeple/tower 85ft, measures 128ft N-S x 50ft E-W, transept 70ft E-W, symmetrical south front, semicircular north apse, brick corbelling, arched stained-glass windows in heavy wood frames, stone foundation. Photos: south tower/front, transept gables, north apse with conical roof, tall lancet windows. Section 7 + Photos read/viewed.
Match: certain: score 55.7, name-sim 0.86 'Sts. Peter and Paul Catholic Church', 604.8m2; church only modelled, rectory/garage not modelled, complex flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='86002786'; NAME='Saints Peter and Paul Catholic Church Complex'; GERS='fa5d348f-5d34-4913-ac0d-86db1d8650c3'
ANG=0; EAVE=9.0; TOTAL=25.9
WALL=[0.56, 0.27, 0.2, 1]; ROOF=[0.34, 0.32, 0.31, 1]; ACCENT=[0.26, 0.32, 0.48, 1]; TEXTURE='brick'
ANCHOR=(-100.16188928947368,46.13626919473684)
FOOTPRINTS=[
 {"gersId": 'fa5d348f-5d34-4913-ac0d-86db1d8650c3', "version": 2, "outline": [[-100.1619292, 46.136381], [-100.1619455, 46.1363545], [-100.1619459, 46.1363249], [-100.1619874, 46.1363252], [-100.1619878, 46.136299], [-100.1620216, 46.1362993], [-100.1620236, 46.1361653], [-100.1619897, 46.1361651], [-100.1619914, 46.1360529], [-100.1617932, 46.1360515], [-100.1617915, 46.1361637], [-100.161748, 46.1361634], [-100.161746, 46.1362973], [-100.1617896, 46.1362976], [-100.1617892, 46.1363238], [-100.1618372, 46.1363241], [-100.1618368, 46.1363538], [-100.1618523, 46.1363805], [-100.1618906, 46.1363918], [-100.1619292, 46.136381]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000140000001e914a0c5d0a59c0dc65bfee74114740008fa8505d0a59c0cb147310741147402a0e56525d0a59c0b3902518731147404d5766005e0a59c072cfa91a7311474077d613025e0a59c01fbde13e72114740b84fd88f5e0a59c0ddfb65417211474088cb3b985e0a59c0ce2c53dd6d1147407df20b0a5e0a59c0a4ada5db6d114740ee4e2d115e0a59c05303722e6a114740c6adddd15a0a59c02f89b3226a1147405551bcca5a0a59c08033e7cf6d114740618c48145a0a59c0c2f462cd6d1147409010e50b5a0a59c03d049f30721147404f35c4c25a0a59c0fb4223337211474025b616c15a0a59c04e55eb0e73114740ad516a8a5b0a59c00d946f117311474084d2bc885b0a59c0b9d7930a7411474013d2bfc95b0a59c0f4a78dea74114740e921646a5c0a59c0a6385849751147401e914a0c5d0a59c0dc65bfee74114740',-100.16188928947368,46.13626919473684)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0=min(p[0] for p in UV); U1=max(p[0] for p in UV)
V0=min(p[1] for p in UV); V1=max(p[1] for p in UV)
WD=U1-U0; DP=V1-V0; CU=(U0+U1)/2; CV=(V0+V1)/2
SEG_S=((U0,V0),(U1,V0)); SEG_N=((U1,V1),(U0,V1))
SEG_E=((U1,V0),(U1,V1)); SEG_W=((U0,V1),(U0,V0))
def make():
    return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(-7.7,7.5,-24.0,6.1,0,EAVE)  # nave N-S (local m, ANG=0)
    s.roof_gable(-7.7,7.5,-24.0,6.1,EAVE,14.5,axis="v",over=0.35)
    s.walls(-10.4,11.0,-11.6,3.2,0,EAVE)  # transept E-W
    s.roof_gable(-10.4,11.0,-11.6,3.2,EAVE,14.5,axis="u",over=0.35)
    s.cyl(-0.1,6.1,4.15,0,7.6,mat="wall",seg=14)  # semicircular north apse approx
    s.cone(-0.1,6.1,4.55,7.6,11.2,seg=14)  # apse conical roof
    s.walls(-3.2,3.0,-24.1,-18.6,0,18.6)  # south tower/steeple base
    s.pyramid(-0.1,-21.35,3.55,3.2,18.6,TOTAL)

def identity(s):
    s.win(((-3.2,-24.1),(3.0,-24.1)),0.5,2.2,0.2,3.8,"arch")  # south entry
    for x in (-5.9,5.7):
        s.win(((-7.7,-24.0),(7.5,-24.0)),(x+7.7)/15.2,1.15,2.2,7.6,"gothic")
    s.win(((-3.2,-24.1),(3.0,-24.1)),0.5,1.5,6.2,11.5,"gothic")
    s.win(((-3.2,-24.1),(3.0,-24.1)),0.5,1.35,13.6,17.6,"gothic")  # belfry opening
    for y in (-20.5,-16.5,5.0):
        s.win(((7.5,-24.0),(7.5,6.1)),(y+24.0)/30.1,1.15,2.2,7.6,"gothic")
        s.win(((-7.7,6.1),(-7.7,-24.0)),(6.1-y)/30.1,1.15,2.2,7.6,"gothic")
    for x in (-9.2,9.6):
        s.win(((x,-11.6),(x,3.2)),0.5,1.7,2.0,8.2,"gothic")  # transept end windows approx
    for x in (-6.0,0.0,6.0):
        s.win(((-10.4,-11.6),(11.0,-11.6)),(x+10.4)/21.4,1.15,2.2,7.6,"gothic")

def finish(s):
    s.band(-7.7,7.5,-24.0,6.1,0.0,1.0,mat="trim",off=0.08)  # rock/stone foundation
    s.band(-10.4,11.0,-11.6,3.2,8.45,9.02,mat="trim",off=0.09)  # brick corbelling course approx
    s.band(-3.2,3.0,-24.1,-18.6,12.9,13.35,mat="trim",off=0.09)
    s.box(-0.22,0.02,-21.47,-21.23,TOTAL-0.15,TOTAL+0.75,mat="trim")  # cross stem
    s.box(-0.62,0.42,-21.47,-21.23,TOTAL+0.32,TOTAL+0.52,mat="trim")
    s.steps(((-3.2,-24.1),(3.0,-24.1)),0.5,w=3.2,top=0.4,n=2)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Nave eave 9.0m, crossing ridge c.14.5m, tower/steeple total 25.9m = 85ft (nomination); Overture height 9.559m mean.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
