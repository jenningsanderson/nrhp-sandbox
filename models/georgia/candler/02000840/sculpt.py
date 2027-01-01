#!/usr/bin/env python3
"""Metter High School (02000840), Jct. of College St. and Vertia St., Metter.
Evidence: 1921 two-story brick Neoclassical school, full-height pedimented portico on four Doric columns + two brick pilasters with wide entablature on north front, double entry with transom/sidelights, large full-height brick panels flanking entrance, west/east facades two groupings of five 8/8 sash per floor, rear entry + three 8/8 above. Photos 1-2 viewed (front portico, west side). Roof form not stated; low hip inferred from photo massing.
MATCH: Chosen score 90 point-in-footprint, dist 0, area 447.3m2, margin 90. Outline main block plus north portico projection. Anchor = footprint ring vertex-mean, never NRHP point [-82.06409090999995, 32.39544551600005].
Frame: u at -3.5deg (front-facade direction), v depth; main rect u -10.7..10.3, v -15.6..4.8 m from outline.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="02000840"; NAME='Metter High School'; GERS="c66e792d-34be-438e-8dce-198b3f09daf9"
ANG=-3.5; EAVE=8.2; TOTAL=10.0
WALL=[0.58, 0.32, 0.25, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-82.06399558,32.39549385)
FOOTPRINTS=[{'gersId': 'c66e792d-34be-438e-8dce-198b3f09daf9', 'version': 2, 'outline': [[-82.0641189, 32.3953589], [-82.0638959, 32.3953474], [-82.063883, 32.3955257], [-82.0639284, 32.395528], [-82.0639268, 32.3955506], [-82.0640524, 32.3955571], [-82.0640536, 32.3955402], [-82.0641056, 32.3955429], [-82.0641189, 32.3953589]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000008da328861a8454c05dd7d41e9b3240404e36d4de168454c081c75cbe9a3240404ef1b8a8168454c01f1d0d96a032404047d22467178454c07e5358a9a0324040a1d56e60178454c0e374ed66a1324040bdce3c6f198454c0ad19749da13240403a4c4574198454c06ca0af0fa132404064df5f4e1a8454c01fd55526a13240408da328861a8454c05dd7d41e9b324040",-82.06399558,32.39549385)
T,_th=uv_transform(ANG)
F=((-10.7, 4.8), (10.3, 4.8)); Bk=((10.3, -15.6), (-10.7, -15.6)); Lf=((-10.7, -15.6), (-10.7, 4.8)); Rt=((10.3, 4.8), (10.3, -15.6))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-10.7,10.3,-15.6,4.8,0,EAVE); s.roof_hip(-10.7,10.3,-15.6,4.8,EAVE,9.35,5.0,over=0.35)  # low hip, portico dominates (stage-5)
    # Stage 2: openings/features
    s.win(F,0.5,2.0,0.4,3.6,'door')
    for t in (0.16,0.84): s.win(F,t,1.3,1.2,3.6); s.win(F,t,1.3,4.9,7.4)
    for base in (0.16,0.62):
        for i in range(5):
            t=base+i*0.055; s.win(Lf,t,0.95,1.2,3.7); s.win(Lf,t,0.95,4.9,7.5); s.win(Rt,t,0.95,1.2,3.7); s.win(Rt,t,0.95,4.9,7.5)
    s.win(Bk,0.5,1.5,0.4,3.2,'door')
    for t in (0.38,0.5,0.62): s.win(Bk,t,1.1,4.9,7.5)
    # Stage 3: materials/refinement
    s.box(-6.6,6.6,4.8,7.3,0,0.45,mat='trim')  # portico podium
    for u in (-5.1,-1.7,1.7,5.1): s.column(u,6.75,0.45,7.85,0.42)  # four Doric columns, full height
    for u in (-6.35,6.35): s.box(u-0.38,u+0.38,4.65,5.25,0.4,7.9,mat='wall')  # brick pilasters
    s.box(-6.9,6.9,4.55,7.45,7.85,8.55,mat='trim')  # wide entablature
    s.roof_gable(-6.9,6.9,4.55,7.45,8.55,TOTAL,axis='v',over=0.22)  # pediment
    s.win(F,0.5,2.3,3.65,4.45); s.win(F,0.425,0.75,0.5,3.55); s.win(F,0.575,0.75,0.5,3.55)  # transom + sidelights
    for u in (-8.7,8.3): s.box(u-1.15,u+1.15,4.78,5.02,0.7,7.55,mat='wall')  # full-height brick panels
    s.band(-10.7,10.3,-15.6,4.8,7.75,8.15,mat='trim',off=0.1); s.steps(F,0.5,w=4.2,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 10.0m from nomination form, photo proportion and footprint height 4.5897216796875; see README.",photo_credit="NRHP nomination Photos PDF" if "02000840" not in ("80000965","80000984") else "NRHP nomination Text PDF (photos not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
