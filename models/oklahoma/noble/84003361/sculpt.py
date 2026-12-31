#!/usr/bin/env python3
"""Noble County Courthouse (84003361), Courthouse Sq., Perry.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok4-1. 1915 Noble County Courthouse three-story stone/brick square plan, all four facades similar Second Renaissance Revival, rusticated/incised first floor, Greek-fret string course, fluted Corinthian pilasters at four entries, broken pediments, dentiled cornice/plain roofline, flat pilasters between windows, all walls painted white. Photo west viewed.
MATCH: score130 name+point-in area771m2 30.3x25.4 square plan fits; exact name match. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 27m at 90deg, v depth 28m, front facade at +v, centre offset (0,0)m from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003361"; NAME="Noble County Courthouse"; GERS="2b87ca19-f229-4ef9-b171-b01d9b50b2f0"
ANG=90; EAVE=11.2; TOTAL=12.4; W=27; D=28; OU=0; OV=0
WALL=[0.96, 0.94, 0.90, 1]; ROOF=[0.62, 0.60, 0.56, 1]; ACCENT=[0.75, 0.72, 0.68, 1]; TEXTURE="ashlar"
ANCHOR=(-97.28665441,36.28665122)
FOOTPRINTS=[{'gersId': '2b87ca19-f229-4ef9-b171-b01d9b50b2f0', 'version': 2, 'outline': [[-97.2866688, 36.2867888], [-97.2867929, 36.2867881], [-97.2867916, 36.2866474], [-97.2867904, 36.286514], [-97.2866669, 36.2865147], [-97.286507, 36.2865157], [-97.2865082, 36.2866513], [-97.2865095, 36.2867898], [-97.2866688, 36.2867888]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000263218c8585258c0f66dd27eb5244240668e9bd05a5258c0e530f378b52442401fb127cb5a5258c0e13dacdcb0244240a2331fc65a5258c04eeca17dac244240201620c0585258c060298183ac244240cec47421565258c031a5e48bac2442404b427d26565258c08e6d63fdb0244240921ff12b565258c0c7e93587b5244240263218c8585258c0f66dd27eb5244240",-97.28665441,36.28665122)
T,_th=uv_transform(ANG)
U0=OU-W/2; U1=OU+W/2; V0=OV-D/2; V1=OV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0+1.6,U1-1.6,V0+1.6,V1-1.6,EAVE,EAVE+0.35,mat='roof')
    s.band(U0,U1,V0,V1,3.55,3.95,mat='accent',off=0.16); s.band(U0,U1,V0,V1,10.45,11.25,mat='trim',off=0.34)
    # Stage 2: openings/features
    for seg in (F,Bk,Lf,Rt):
     s.win(seg,.5,2.0,0.25,3.35,'door')
     for t in (.14,.3,.7,.86):
      s.win(seg,t,1.25,1.0,3.25); s.win(seg,t,1.25,4.55,7.15); s.win(seg,t,1.25,8.15,10.35)
     s.win(seg,.5,1.7,4.55,7.15); s.win(seg,.5,1.7,8.15,10.35)
    # Stage 3: materials/refinement
    for seg in (F,Bk,Lf,Rt):
     a,b=seg; s.box(min(a[0],b[0]) if a[0]!=b[0] else a[0]-0.15,max(a[0],b[0]) if a[0]!=b[0] else a[0]+0.15,min(a[1],b[1]) if a[1]!=b[1] else a[1]-0.15,max(a[1],b[1]) if a[1]!=b[1] else a[1]+0.15,3.35,3.6,mat='trim')
    for u,v in ((U0,V0),(U0,V1),(U1,V0),(U1,V1)): s.box(u-0.55,u+0.55,v-0.55,v+0.55,0,11.2,mat='trim')
    s.steps(F,.5,w=3.4,top=0.55,n=3)
    # Stage 5 fix: plain inset flat roof behind dentiled cornice replacing
    # dark pyramidal-looking slab (above), whiter walls, fluted pilasters
    # between bays on all faces, broken pediments over centre windows,
    # Greek-fret string course (accent band above).
    for i in range(7):
     u=U0+1.2+i*(W-2.4)/6
     s.box(u-0.34,u+0.34,V1-0.05,V1+0.42,3.95,10.45,mat='trim')
     s.box(u-0.34,u+0.34,V0-0.42,V0+0.05,3.95,10.45,mat='trim')
    for i in range(7):
     v=V0+1.2+i*(D-2.4)/6
     s.box(U0-0.42,U0+0.05,v-0.34,v+0.34,3.95,10.45,mat='trim')
     s.box(U1-0.05,U1+0.42,v-0.34,v+0.34,3.95,10.45,mat='trim')
    for seg in (F,Bk):
     a,b=seg; cu=(a[0]+b[0])/2; cv=(a[1]+b[1])/2
     s.box(cu-1.45,cu+1.45,cv-0.28,cv+0.28,7.28,7.68,mat='trim')
    for seg in (Lf,Rt):
     a,b=seg; cu=(a[0]+b[0])/2; cv=(a[1]+b[1])/2
     s.box(cu-0.28,cu+0.28,cv-1.45,cv+1.45,7.28,7.68,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.2m/total 12.4m from nomination dimensions + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
