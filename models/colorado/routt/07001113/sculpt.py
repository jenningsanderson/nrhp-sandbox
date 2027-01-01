#!/usr/bin/env python3
"""Mesa Schoolhouse (07001113), 33985 S. US 40., Steamboat Springs, Colorado.
Evidence: Section 7 + Photo 1 viewed: 1916 one-story 32x42ft gable-roof wood-frame school, lap siding red-painted, wood shingles gable ends, white trim, concrete foundation, exposed rafter tails, metal roof, cupola with flagpole, covered entry porch SE corner, faces east.
MATCH: score49.1 dist15.9m name-sim1.00 Mesa Schoolhouse margin49.1; 172m2/16.5x11.6m vs documented 125m2 — porch/oversize flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -0.5deg, W=16.5m D=11.6m centred CU=-0.97 CV=-0.32 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="07001113"; NAME='Mesa Schoolhouse'; GERS="fc4528aa-b71e-4a08-950c-570ee88f501a"
ANG=-0.5; EAVE=3.6; TOTAL=6.4; W=16.5; D=11.6; CU=-0.97; CV=-0.32
WALL=[0.62, 0.22, 0.18, 1]; ROOF=[0.4, 0.4, 0.42, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE='wood'
ANCHOR=(-106.80688025714286,40.41257724285714)
FOOTPRINTS=[
 {'gersId': 'fc4528aa-b71e-4a08-950c-570ee88f501a', 'version': 2, 'outline': [[-106.8068157, 40.4126265], [-106.8069887, 40.4126276], [-106.806982, 40.4125765], [-106.8069766, 40.4125306], [-106.806809, 40.4125214], [-106.8067942, 40.4125673], [-106.8067956, 40.4125908], [-106.8068157, 40.4126265]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000080000008F5951DEA2B35AC0427BF5F1D034444076AFEEB3A5B35AC0A7B62FFBD03444407C9DD497A5B35AC0904C874ECF344440C9682E81A5B35AC0B4CC7DCDCD344440954737C2A2B35AC038F35080CD3444408FE62384A2B35AC013735A01CF344440A123038AA2B35AC0B3507CC6CF3444408F5951DEA2B35AC0427BF5F1D0344440",-106.80688025714286,40.41257724285714)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='v',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=3; SB=4
    for i,(h0,h1) in enumerate([(0.9, 3.05)]):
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
    s.box(CU-0.65,CU+0.65,CV-0.65,CV+0.65,5.6,6.9,mat='trim')
    s.pyramid(CU,CV,0.85,0.85,6.9,7.7)
    s.cyl(CU,CV,0.04,7.7,9.2,mat='trim')
    s.box(CU+W2-3.2,CU+W2,CV+D2,CV+D2+1.8,2.7,2.9,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 3.87m ~eave; total with cupola base roof peak 6.4, cupola above.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
