#!/usr/bin/env python3
"""United Presbyterian Church (79000807), S. Main St., Malad City, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche1-5).
1882 United Presbyterian brick chapel on stone foundation, basically rectangular, front-facing gables on centered enclosed outset east entry porch and on facade, small wing at left rear (north) with north-facing gable and exterior chimney making minimal L plan, red brick, simple geometric vergeboard trim, segmental arches of double-course header bricks on all openings, ridgebeam cross of recent vintage, new doors/entry steps. Photo 1 viewed: east gable front, entry porch center, tall segmental windows flanking, north wing left with chimney, cross at ridge.
MATCH: Chosen 87e427bd corrected score 33.8, dist 6.2 m, area 241.7 m2, 22.1x13.4 m incl. north wing; nearest <=25 m assumptive flagged (score just below 34). REJECTED cf7b48e8 north (dist 18.0 m): point-in-footprint for 87001588 Oneida County Courthouse. Margin over next defensible candidate (17.8).
Anchor = footprint ring vertex-mean, never NRHP point. Frame ANG=0: u=east, v=north (m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79000807"; NAME="United Presbyterian Church"; GERS="87e427bd-86d6-4c07-bd50-3b4df42fc515"
ANG=0.0; EAVE=5.0; TOTAL=8.6
WALL=[0.56, 0.32, 0.27, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="brick"
ANCHOR=(-112.243491, 42.186146)
FOOTPRINTS=[
 {'gersId': "87e427bd-86d6-4c07-bd50-3b4df42fc515", 'version': 2, 'outline': [[-112.243642, 42.186165], [-112.243642, 42.186076], [-112.243374, 42.186076], [-112.243374, 42.186197], [-112.243457, 42.186197], [-112.243457, 42.186165], [-112.243642, 42.186165]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000a67b9dd4970f5cc076543541d4174540a67b9dd4970f5cc006499f56d117454097ac8a70930f5cc006499f56d117454097ac8a70930f5cc081cea44dd5174540de3eabcc940f5cc081cea44dd5174540de3eabcc940f5cc076543541d4174540a67b9dd4970f5cc076543541d4174540",-112.243491,42.186146)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-12.46,9.65,-7.74,5.64
SEG_S=((U0,V0),(U1,V0)); SEG_N=((U1,V1),(U0,V1)); SEG_E=((U1,V0),(U1,V1)); SEG_W=((U0,V1),(U0,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,2.1,0,EAVE)
    s.roof_gable(U0,U1,V0,2.1,EAVE,TOTAL,axis="u",over=0.4)
    s.walls(2.8,U1,2.1,V1,0,3.9)
    s.roof_gable(2.8,U1,2.1,V1,3.9,6.1,axis="v",over=0.35)
    s.walls(U1-0.0,U1+0.0,-3.6,0.4,0,4.15,sides="NS")
    s.roof_gable(U1-1.7,U1+1.55,-3.6,0.4,4.15,6.35,axis="u",over=0.3)
    s.win(SEG_E,0.42,1.85,0.65,3.35,"door")
    s.win(((U1,V0),(U1,2.1)),0.16,1.05,1.7,4.35,"arch")
    s.win(((U1,V0),(U1,2.1)),0.86,1.05,1.7,4.35,"arch")
    for t in (0.18,0.42,0.66,0.88):
        s.win(SEG_S,t,1.0,1.7,4.3,"arch"); s.win(((U1,2.1),(U0,2.1)),t,1.0,1.7,4.3,"arch")
    s.win(SEG_W,0.5,1.0,1.7,4.3,"arch")
    s.win(((U1,2.1),(U1,V1)),0.5,0.95,1.25,3.15,"arch")
    s.band(U0,U1,V0,2.1,0,0.75,mat="accent",off=0.08)
    s.chimney(4.1,V1-0.55,4.6,7.1,0.65)
    s.box(U1-0.12,U1+0.12,-1.85,-1.35,TOTAL-0.1,TOTAL+1.25,mat="trim")
    s.box(U1-0.12,U1+0.12,-2.15,-1.05,TOTAL+0.62,TOTAL+0.92,mat="trim")
    s.steps(SEG_E,0.42,w=2.4,top=0.65,n=4)
    s.brackets(((U1+0.35,V0),(U1+0.35,2.1)),EAVE,n=6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.0m/total 8.6m from nomination form, story count and photo proportion; Overture height used as cross-check only.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
