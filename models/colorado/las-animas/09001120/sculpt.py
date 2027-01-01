#!/usr/bin/env python3
"""7-D School (09001120), Co. Rd. 171 N. of Co. Rd. 50.6, Branson, Colorado.
Evidence: Section 7 read, Photos PDF placeholder (text-only): rectangular single-story 38x28ft WPA Rustic sandstone school faces west, front-gable exposed rafter tails tin over wood shingle, isolated prairie.
MATCH: score38 dist2m only candidate; 73m2 vs documented 99m2 close.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 87.1deg, W=9.8m D=8.1m centred CU=0.22 CV=-0.87 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="09001120"; NAME='7-D School'; GERS="bc2c7da0-5da5-4823-96ed-99793843fed3"
ANG=87.1; EAVE=3.4; TOTAL=5.9; W=9.8; D=8.1; CU=0.22; CV=-0.87
WALL=[0.76, 0.66, 0.52, 1]; ROOF=[0.55, 0.57, 0.55, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='sandstone'
ANCHOR=(-103.59273811666667,37.37084273333333)
FOOTPRINTS=[
 {'gersId': 'bc2c7da0-5da5-4823-96ed-99793843fed3', 'version': 4, 'outline': [[-103.5926799, 37.3708867], [-103.5927709, 37.3708903], [-103.592774, 37.3708402], [-103.592758, 37.3708396], [-103.5927604, 37.3708013], [-103.5926855, 37.3707983], [-103.5926799, 37.3708867]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000C7DFAC77EEE559C0BC82233779AF424050615BF5EFE559C0AA73565579AF4240D3FA5B02F0E559C0648511B177AF4240501C40BFEFE559C0E60709AC77AF42404A1751C9EFE559C03A68C06A76AF42400FD4298FEEE559C0C9F4955176AF4240C7DFAC77EEE559C0BC82233779AF4240",-103.59273811666667,37.37084273333333)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='v',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=3; SB=3
    for i,(h0,h1) in enumerate([(0.9, 2.85)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'rect')
            s.win(Bk,t,1.05,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'rect')
            s.win(Rt,t,1.05,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 3.53m ~eave; ridge form.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
