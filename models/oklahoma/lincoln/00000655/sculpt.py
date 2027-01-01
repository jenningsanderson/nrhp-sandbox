#!/usr/bin/env python3
"""St. Stephen's Episcopal Church (00000655), 812 Blaine Ave., Chandler.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-5). 1899 Late Gothic Revival sandstone church 29x50ft, steep 12:16 E-W gable, battered buttresses N/S, pointed-arch stained glass, small intersecting gable over entry at west end of north side, shingled gable (photo).
MATCH: score 90.0 dist 0.0m; GERS 400d8bd6-852b-414d-ad7a-a4c44a157db9 v2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg, rect u -7.6..7.6 v -4.4..4.4, front W.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="00000655"; NAME="St. Stephen's Episcopal Church"; GERS="400d8bd6-852b-414d-ad7a-a4c44a157db9"
ANG=0.00; EAVE=4.2; TOTAL=8.6
U0=-7.6; U1=7.6; V0=-4.4; V1=4.4
WALL=[0.62, 0.52, 0.4, 1]; ROOF=[0.35, 0.3, 0.26, 1]; ACCENT=[0.25, 0.3, 0.38, 1]; TEXTURE="stone"
ANCHOR=(-96.88293540,35.70233441)
FOOTPRINTS=[{'gersId': '400d8bd6-852b-414d-ad7a-a4c44a157db9', 'version': 2, 'outline': [[-96.8829391, 35.7023459], [-96.8830034, 35.7023473], [-96.883005, 35.702295], [-96.8829407, 35.7022937], [-96.8829413, 35.7022741], [-96.8828609, 35.7022724], [-96.8828562, 35.7024226], [-96.8829366, 35.7024243], [-96.8829391, 35.7023459]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000005b7ff12823858c0667d6f78e6d941407050b120833858c08af72d84e6d94140164d6727833858c0799274cde4d94140acb3b519823858c0ead78cc2e4d941406af2391c823858c0f629221ee4d94140b21a01cb803858c01471df0fe4d9414089844ab7803858c0537cd7fbe8d94140405c8308823858c035351a0ae9d9414005b7ff12823858c0667d6f78e6d94140",-96.88293540,35.70233441)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
F,Bk,Lf,Rt=W,E,S,N
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.42)
    s.win(F,0.500,1.15,1.15,3.45)
    s.win(F,0.5,1.25,0.25,2.95,'door')
    s.win(Lf,0.125,1.05,1.15,3.45)
    s.win(Lf,0.375,1.05,1.15,3.45)
    s.win(Lf,0.625,1.05,1.15,3.45)
    s.win(Lf,0.875,1.05,1.15,3.45)
    s.win(Rt,0.125,1.05,1.15,3.45)
    s.win(Rt,0.375,1.05,1.15,3.45)
    s.win(Rt,0.625,1.05,1.15,3.45)
    s.win(Rt,0.875,1.05,1.15,3.45)
    s.win(Bk,0.125,1.05,1.15,3.45)
    s.win(Bk,0.375,1.05,1.15,3.45)
    s.win(Bk,0.625,1.05,1.15,3.45)
    s.win(Bk,0.875,1.05,1.15,3.45)
    for u in (-7.6,-3.8,0,3.8,7.6):
     s.box(u-0.35,u+0.35,V1-0.1,V1+0.55,0,3.9,mat='wall'); s.box(u-0.35,u+0.35,V0-0.55,V0+0.1,0,3.9,mat='wall')
    s.win(W,0.5,2.2,1.2,5.6,'gothic'); s.win(E,0.5,1.6,1.4,4.8,'gothic')
    for t in (0.18,0.42,0.66,0.88): s.win(N,t,0.95,1.3,3.7,'gothic'); s.win(S,t,0.95,1.3,3.7,'gothic')
    s.walls(-7.6,-4.6,V1,V1+2.2,0,3.4); s.roof_gable(-7.6,-4.6,V1,V1+2.2,3.4,5.2,axis='v',over=0.25)
    s.win(((-7.6,V1+2.2),(-4.6,V1+2.2)),0.5,1.1,0.2,2.7,'door'); s.steps(((-7.6,V1+2.2),(-4.6,V1+2.2)),0.5,w=1.8,top=0.4,n=2)
    s.column(U0,0,TOTAL-0.2,TOTAL+0.9,0.05,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 8.6m from nomination form, photo proportion and footprint height 4.253424644470215.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok6-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
