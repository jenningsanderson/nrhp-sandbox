#!/usr/bin/env python3
"""Charlton County Courthouse (80000987), Off GA 40, Folkston.
Evidence: NPS nomination Text Section 7 read; Photos PDF as noted. 1928 two-story brick Neoclassical courthouse, rectangular box massing, central pedimented portico with paired Ionic columns in antis flanked by brick wings with stone quoins, architrave-moulded windows, stone balustrade front, brick parapet sides/rear, rear annex being added at nomination. Photo 1 (main facade facing south) viewed.
MATCH: score 64.9, dist 0.1m, exact name match, area 859.4m2 (incl. rear annex); margin 46.8 over Charlton County Annex candidate, rejected by name/distance. Identity confident.
Frame: u width 28.2m at 194.1deg, v depth 30.6m, front facade at +v. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="80000987"; NAME="Charlton County Courthouse"; GERS="393574ff-4291-4248-8c16-eae03f27b953"
ANG=194.1; EAVE=8.0; TOTAL=10.2; W=28.2; D=30.6
WALL=[0.42, 0.20, 0.16, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="brick"
ANCHOR=(-82.00487364,30.83190864)
FOOTPRINTS=[{'gersId': '393574ff-4291-4248-8c16-eae03f27b953', 'version': 3, 'outline': [[-82.0049771, 30.832024], [-82.005032, 30.8320121], [-82.0049944, 30.8318845], [-82.0049531, 30.8317443], [-82.0049029, 30.8317552], [-82.0046676, 30.8318064], [-82.0047154, 30.8319685], [-82.0047466, 30.8320741], [-82.0049771, 30.832024]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000a76e788b518054c0b37c5d86ffd43e40bedbbc71528054c05460b7befed43e40712a08d4518054c0a08cf161f6d43e40e2a0ce26518054c06922c731edd43e40f5c94054508054c02747a6e8edd43e40745655794c8054c07f9aa443f1d43e406732d2414d8054c05bcd3ae3fbd43e401af1aec44d8054c04059e7ce02d53e40a76e788b518054c0b37c5d86ffd43e40",-82.00487364,30.83190864)
T,_th=uv_transform(ANG)
# main-block extents are explicit in build(); facade segments:
F=((-11,11),(11,11)); Bk=((11,-1),(-11,-1)); Lf=((-11,-1),(-11,11)); Rt=((11,11),(11,-1))
def build():
    # stage-5 fix: shrink footprint-inflated wings/annex, advance+widen portico, deepen brick
    s=UVSculptor(PTS,T,_th)
    s.walls(-11,11,-1,11,0,EAVE)
    s.box(-10.6,10.6,-0.6,10.6,8.0,8.3,mat='roof')
    s.walls(-8,8,-13,-1,0,4.6)  # rear annex, reduced prominence
    s.box(-8,8,-13,-1,4.6,4.85,mat='roof')
    for t in (0.10,0.26,0.74,0.90):
        s.win(F,t,1.25,1.2,3.7); s.win(F,t,1.25,4.6,7.3)
    s.win(F,0.5,2.2,0.2,3.6,'door'); s.win(F,0.5,1.8,4.4,7.3)
    for seg in (Lf,Rt):
        for t in (0.2,0.5,0.8):
            s.win(seg,t,1.15,1.2,3.7); s.win(seg,t,1.15,4.6,7.3)
    for t in (0.25,0.5,0.75): s.win(Bk,t,1.15,4.6,7.3)
    s.box(-6.2,6.2,11,13.8,0,0.45,mat='trim')  # portico podium
    for u in (-5.2,-4.1,4.1,5.2): s.column(u,13.2,0.45,7.6,0.40)  # paired Ionic, advanced
    for u in (-5.2,5.2): s.column(u,11.7,0.45,7.6,0.34)
    s.box(-6.4,6.4,11.2,13.9,7.6,8.15,mat='trim')
    s.roof_gable(-6.4,6.4,11.2,13.9,8.15,10.2,axis='v',over=0.25,mat='trim')
    s.win(((-6.4,13.9),(6.4,13.9)),0.5,1.5,8.45,9.7,'disc')
    s.band(-11,11,-1,11,7.65,8.25,mat='trim',off=0.12)
    s.rail(((-11,11.15),(-6.6,11.15)),8.25,9.05,n=9); s.rail(((6.6,11.15),(11,11.15)),8.25,9.05,n=9)
    for u in (-10.8,10.8):
        for h in (0.8,2.4,4.0,5.6): s.box(u-0.4,u+0.4,10.75,11.3,h,h+0.85,mat='trim')
    s.steps(((-6.2,13.8),(6.2,13.8)),0.5,w=4.2,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 10.2m from nomination form, story count and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
