#!/usr/bin/env python3
"""Gooding College Campus (83000286), ID 26, Gooding, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Gooding College Campus: two near-identical two-story buff-brick buildings (1917 A 46x150ft, 1920 B 44x156ft) on tall rough stone basement, stone sills/flush square arches, double-hung sash rows, laterally-ridged hipped roof on exposed rafters with low hip-and-ridge dormers (A: 3 front middle broader + ends; B: 5 front), centred outset porch (A enclosed, B open on doubled square columns with parapeted steps). Photos 1-4 viewed. Modelled building is the footprint-matched block; second historic building and modern hospital addition flagged not modelled.
MATCH: KEPT eae93942 - verified correct despite 75.6 m bbox distance to the NRHP point (point lies between the two college buildings): outline 45.7x12.8 m converges with documented 1917/1920 plans (46x150 ft / 44x156 ft = 14.0x45.7 m / 13.4x47.5 m), area 582.4 m2, polygon-overlap 1.00. Top candidate a2489602 (783.3 m2, 10.4 m) is an irregular merged outline, rejected; cf163016 (2137.2 m2) is the modern hospital. A-vs-B identity still assumptive (five dormers = B). True score/dist now recorded. Re-root fix 2026-12-30: previous footprint was selected from buggy match candidates (~80-140 m SE of the NRHP point); corrected match data (true score/distM) used here. Chosen GERS `eae93942-da02-45ed-9b77-04be2898a87f` v3, score 30.0, dist 75.6 m, area 582.4 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-114.709825500, 42.922214000), never the NRHP point.
Anchor = footprint ring vertex-mean (-114.709825500, 42.922214000), never the NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83000286"; NAME='Gooding College Campus'; GERS="eae93942-da02-45ed-9b77-04be2898a87f"
ANG=21; EAVE=8.2; TOTAL=11.2; W=47.0; D=13.0
WALL=[0.76, 0.62, 0.42, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.62, 0.58, 0.5, 1]; TEXTURE="brick"
ANCHOR=(-114.709825500,42.922214000)
FOOTPRINTS=[
 {'gersId': 'eae93942-da02-45ed-9b77-04be2898a87f', 'version': 3, 'outline': [[-114.710114, 42.922186], [-114.710052, 42.92208], [-114.709537, 42.922242], [-114.709599, 42.922348], [-114.710114, 42.922186]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a29bfd8172ad5cc01f6adb300a764540679df17d71ad5cc0d925aab7067645405393e00d69ad5cc0b27f9e060c7645408e91ec116aad5cc0f8c3cf7f0f764540a29bfd8172ad5cc01f6adb300a764540",-114.709825500,42.922214000)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,6.5,over=0.55)
    s.band(-W2,W2,-D2,D2,0,2.3,mat='accent',off=0.1)
    F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2))
    for i in range(13):
     u=-21+i*3.5
     if abs(u)>2.6:
      s.win(F,(u+W2)/W,1.05,3.1,5.3); s.win(F,(u+W2)/W,1.05,5.9,7.8)
      s.win(Bk,(u+W2)/W,1.05,3.1,5.3); s.win(Bk,(u+W2)/W,1.05,5.9,7.8)
     s.win(F,(u+W2)/W,0.95,0.7,2.0)
    s.win(F,0.5,1.8,2.3,5.0,'door')
    for u in (-17,-8.5,0,8.5,17): s.dormer(u,D2-1.15,'N',8.55,w=2.6 if u==0 else 1.9,h=1.55,depth=1.7)
    s.box(-3.4,3.4,D2,D2+2.6,5.15,5.5,mat='trim')
    for u in (-3.1,-1.05,1.05,3.1): s.column(u,D2+2.35,2.3,5.15,0.17)
    s.steps(F,0.5,w=4.6,top=2.3,n=7)
    s.chimney(-14,0,9.5,11.6,0.9); s.chimney(14,0,9.5,11.6,0.9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 11.2m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
