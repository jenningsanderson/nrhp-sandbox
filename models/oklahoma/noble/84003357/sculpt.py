#!/usr/bin/env python3
"""Morrison Baptist Church (84003357), 202 3rd St., Morrison.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok4-1. 1903 Morrison Baptist Church one-story Carpenter Gothic clapboard, original 30x44 ft central N-S gable, intersecting 12x26 ft west gable, south facade double door in bell tower, pointed-arch windows/tracery/hood moulds, round gable openings, fish-scale tower trim, tent-roof belfry with finial/original bell, 1960s 12x30 ft flat-roof east addition. Photos viewed.
MATCH: nearest 23.9m score16.1 area394m2 oversize/complex vs church+addition; assumptive <=25m 202 3rd St, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13.5m at 180deg, v depth 16.5m, front facade at +v, centre offset (1,-2)m from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003357"; NAME="Morrison Baptist Church"; GERS="01e88bf9-d24a-4576-87df-0d40f255af1d"
ANG=180; EAVE=4.7; TOTAL=8.8; W=13.5; D=16.5; OU=1; OV=-2
WALL=[0.94, 0.93, 0.9, 1]; ROOF=[0.5, 0.48, 0.45, 1]; ACCENT=[0.35, 0.33, 0.31, 1]; TEXTURE="clapboard"
ANCHOR=(-97.00783952,36.29893518)
FOOTPRINTS=[{'gersId': '01e88bf9-d24a-4576-87df-0d40f255af1d', 'version': 4, 'outline': [[-97.0077927, 36.2987798], [-97.0077938, 36.2988835], [-97.007716, 36.298884], [-97.0077168, 36.2989683], [-97.0077866, 36.2989679], [-97.0077875, 36.2990608], [-97.0078964, 36.2990601], [-97.0078957, 36.2989966], [-97.0079494, 36.2989962], [-97.0079486, 36.2989228], [-97.0078961, 36.2989231], [-97.0078946, 36.2987791], [-97.0077927, 36.2987798]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000071e9f3ac7f4058c04bda9e6a3e264240240791b17f4058c032e884d041264240fbe93f6b7e4058c01aa6b6d4412642404ee89a6e7e4058c03685df974426424036165e937f4058c0e386849444264240547424977f4058c0ffc1d19f4726424065f0e65f814058c0ed84f29947264240dc51f75c814058c0bf4e4585452642407641333e824058c06b50ea81452642402343d83a824058c0ae03311a4326424005d1a45e814058c06d42b51c4326424029345a58814058c0399dbf643e26424071e9f3ac7f4058c04bda9e6a3e264240",-97.00783952,36.29893518)
T,_th=uv_transform(ANG)
U0=OU-W/2; U1=OU+W/2; V0=OV-D/2; V1=OV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(OU-4.6,OU+4.6,V0,V1-2.2,0,EAVE); s.roof_gable(OU-4.6,OU+4.6,V0,V1-2.2,EAVE,7.5,axis='v',over=0.4)
    s.walls(U0,OU-1,V0+4,V1-5.5,0,4.3); s.roof_gable(U0,OU-1,V0+4,V1-5.5,4.3,6.6,axis='u',over=0.35)
    s.walls(OU+4.6,U1,V0+2.5,V1-4.5,0,3.15,mat='trim'); s.box(OU+4.6,U1,V0+2.5,V1-4.5,3.15,3.42,mat='roof')
    # Stage 2: openings/features
    s.win(F,.5,1.6,0.2,2.9,'gothic')
    for t in (.2,.8): s.win(F,t,0.9,1.5,3.7,'gothic')
    s.win(F,.5,0.75,5.5,6.25,'disc')
    for t in (.18,.42,.66,.9): s.win(((OU+4.6,V0+0.8),(OU+4.6,V1-3.0)),t,1.05,1.25,3.95,'gothic')
    for t in (.25,.55,.85): s.win(((OU-4.6,V1-3.0),(OU-4.6,V0+0.8)),t,1.05,1.25,3.95,'gothic')
    # Stage 3: materials/refinement
    s.box(OU-1.45,OU+1.45,V1-2.4,V1+0.4,0,7.0,mat='wall')
    s.win(F,.5,1.15,4.7,6.4,'gothic')
    for du,dv in ((-1.25,-1.2),(1.25,-1.2),(-1.25,1.2),(1.25,1.2)): s.column(OU+du,V1-1+dv,7.0,8.15,0.09)
    s.pyramid(OU,V1-1,1.85,1.85,8.15,9.05); s.column(OU,V1-1,9.05,9.55,0.04,mat='accent')
    s.steps(F,.5,w=2.4,top=0.4,n=2)
    # Stage 5 fix: pointed-arch windows seated on nave side walls (not
    # floating on footprint edge, above), east addition lowered/distinct,
    # hood-mould trim over front windows.
    for t in (.2,.8):
     u=U0+t*W; s.box(u-0.72,u+0.72,V1-2.25,V1-1.95,3.78,4.08,mat='accent')
    s.band(OU-4.6,OU+4.6,V0,V1-2.2,4.35,4.7,mat='accent',off=0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.7m/total 8.8m from nomination dimensions + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
