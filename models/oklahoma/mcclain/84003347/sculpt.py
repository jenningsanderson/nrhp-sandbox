#!/usr/bin/env python3
"""McClain County Courthouse (84003347), Courthouse Sq., Purcell.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1928 three-story approximately square red-brick courthouse, partial attic story of shaped reinforced-concrete slabs housing jail, each side central facade of four pairs of fluted pilasters framing three window bays on 2nd/3rd floors supporting stone cornice/frieze (front inscribed MCCLAIN COUNTY), centered recessed ground entrances on all four sides framed in white stone, round white medallions above ground-floor windows, multi-paned windows, flat roof. Photo 1 (front facing SW) viewed.
MATCH: Score 130.0 point-in-footprint, exact name 'McClain County Courthouse', area 491.6 m2, 20.7x25.9 m; margin 85.9 over sheriff's office neighbour. Identity confidence high. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 20.02m at -3.65deg, v depth 24.63m, front facade at +v unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003347"; NAME="McClain County Courthouse"; GERS="77af75bf-2400-4c02-abc2-cae27088d464"
ANG=-3.65; EAVE=10.8; TOTAL=12.4; W=20.02; D=24.63
WALL=[0.58, 0.27, 0.2, 1]; ROOF=[0.34, 0.33, 0.32, 1]; ACCENT=[0.15, 0.14, 0.15, 1]; TEXTURE="brick"
ANCHOR=(-97.361445,35.01322543333333)
FOOTPRINTS=[
 {'gersId': '77af75bf-2400-4c02-abc2-cae27088d464', 'version': 2, 'outline': [[-97.3612907, 35.0133285], [-97.3615088, 35.0133398], [-97.3615172, 35.0132439], [-97.3615194, 35.0132165], [-97.361526, 35.0131176], [-97.3613079, 35.0131063], [-97.3612907, 35.0133285]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000553607631f5758c068cd8fbfb4814140d64dcef5225758c01a5e5a1eb581414041bc0919235758c08dafe2f9b1814140a7f74322235758c040a20914b1814140d6a9f23d235758c0428067d6ad81414055922bab1f5758c08fef9c77ad814140553607631f5758c068cd8fbfb4814140",-97.361445,35.01322543333333)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE); s.box(-W2,W2,-D2,D2,EAVE-0.18,EAVE,mat='roof')
    s.box(-W2+3.4,W2-3.4,-D2+4.2,D2-4.2,EAVE,TOTAL,mat='trim'); s.box(-W2+3.2,W2-3.2,-D2+4.0,D2-4.0,TOTAL-0.16,TOTAL,mat='roof')
    # Stage 2: openings/features
    for seg in (F,Bk,Lf,Rt):
     for t in (0.36,0.5,0.64): s.win(seg,t,1.25,4.5,6.9); s.win(seg,t,1.25,7.8,10.1)
     for t in (0.16,0.84): s.win(seg,t,1.1,1.4,3.5); s.win(seg,t,1.1,4.7,6.9); s.win(seg,t,1.1,8.0,10.1)
     s.win(seg,0.5,1.9,0.25,3.4,'door')
     for t in (0.36,0.5,0.64): s.win(seg,t,0.62,3.75,4.37,'disc',mat='trim')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,10.35,10.8,mat='trim',off=0.14)
    s.box(-4.6,4.6,D2,D2+0.1,9.95,10.35,mat='trim')
    for seg,half in ((F,W2),(Bk,W2)):
     for f in (-0.24,-0.085,0.085,0.24):
      u=f*2*half; v=D2+0.12 if seg is F else -D2-0.12; s.box(u-0.3,u+0.3,v-0.12,v+0.12,3.9,10.35,mat='trim')
    for seg,half in ((Lf,D2),(Rt,D2)):
     for f in (-0.2,-0.07,0.07,0.2):
      v=f*2*half; u=W2+0.12 if seg is Rt else -W2-0.12; s.box(u-0.12,u+0.12,v-0.3,v+0.3,3.9,10.35,mat='trim')
    for seg in (F,Bk,Lf,Rt): s.steps(seg,0.5,w=3.0,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.8m/total 12.4m from nomination form, story count and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
