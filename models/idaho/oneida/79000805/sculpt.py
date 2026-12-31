#!/usr/bin/env python3
"""Evans, D. L., Sr., Bungalow (79000805), 203 N. Main St, Malad City, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche1-5).
1916 D.L. Evans Sr. bungalow at corner of N. Main and 200 North, oriented to corner by diagonal walk and oblique entry porch, dark decoratively-coursed brick walls/pillars and two interior chimneys, light stucco/wood trim, emphatic vergeboards/purlins/porch supports, generally L-shaped with porch filling intersection, sun-room NE wing flanked by pillars/low urns with casements under half-timber adornment in low-pitched front-facing (east) gable, complex single-story roof with gables facing three directions and swept overdoor line facing fourth, leaded/stained casements. Photo 1 viewed: east sun-room gable right, porch center-left with swept roof, main gable behind left, two chimneys.
MATCH: Point-in-footprint, corrected score 90.0, dist 0.0 m, area 252.8 m2, 19.2x13.2 m; north footprint 219a4222 (8.0 m away) rejected as neighbouring house - NRHP point is inside chosen footprint at the Main/200N corner. Margin over next score (32.0).
Anchor = footprint ring vertex-mean, never NRHP point. Frame ANG=0: u=east, v=north (m).
No procedural generator; explicit dimensions from evidence above.
STAGE-5 (2026-12-30): Stage-5 fix: entry porch moved off the south face to the NE corner -- oblique diagonal porch filling the L intersection between the west main block and the east sun-room wing, facing the Main/200 North corner, with brick pillars, columns, swept roof slab and diagonal steps, all inside the outline. Half-timber trim added to the sun-room east gable, flank pillars/urns, purlin brackets; regular invented S/N window grids replaced with sparse irregular openings. Two chimneys and complex low roof retained."""
import math, sys
from pathlib import Path
REF="79000805"; NAME="Evans, D. L., Sr., Bungalow"; GERS="f9754ad3-0272-4e7e-b010-04cc53179426"
ANG=0.0; EAVE=3.4; TOTAL=5.8
WALL=[0.4, 0.26, 0.22, 1]; ROOF=[0.55, 0.5, 0.45, 1]; ACCENT=[0.9, 0.86, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-112.2455455, 42.1900015)
FOOTPRINTS=[
 {'gersId': "f9754ad3-0272-4e7e-b010-04cc53179426", 'version': 2, 'outline': [[-112.245662, 42.190061], [-112.245662, 42.189942], [-112.245429, 42.189942], [-112.245429, 42.190061], [-112.245662, 42.190061]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000adf71bedb80f5cc05e9f39eb53184540adf71bedb80f5cc08411fb04501845405c1fd61bb50f5cc08411fb04501845405c1fd61bb50f5cc05e9f39eb53184540adf71bedb80f5cc05e9f39eb53184540",-112.2455455,42.1900015)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-9.61,9.61,-6.58,6.58
SEG_S=((U0,V0),(U1,V0)); SEG_N=((U1,V1),(U0,V1)); SEG_E=((U1,V0),(U1,V1)); SEG_W=((U0,V1),(U0,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # L plan oriented to the Main/200 North (NE) corner: main block west,
    # sun-room NE wing east, oblique porch filling the L intersection.
    s.walls(U0,0.5,V0,V1,0,EAVE)
    s.roof_gable(U0,0.5,V0,V1,EAVE,TOTAL,axis="v",over=0.55)
    s.walls(3.4,U1,-4.8,3.2,0,EAVE-0.25)                    # sun-room wing
    s.roof_gable(3.4,U1,-4.8,3.2,EAVE-0.25,TOTAL-0.55,axis="u",over=0.55)
    # Oblique corner porch: diagonal outer edge facing NE, inside outline
    PORCH=[(0.5,6.5),(5.8,6.5),(9.5,3.25),(3.45,3.25),(0.5,4.7)]
    s.prism(PORCH,0,0.35,mat="accent")
    s.prism(PORCH,2.95,3.3,mat="roof",cap="roof")           # swept porch roof slab
    for u,v in ((5.7,6.25),(7.65,4.85),(9.25,3.5),(0.75,6.25)):
        s.box(u-0.3,u+0.3,v-0.3,v+0.3,0.35,1.15,mat="wall") # decoratively coursed brick pillars
        s.column(u,v,1.15,2.95,0.17)
    s.win(((0.5,6.5),(3.45,3.25)),0.45,1.25,0.35,2.7,"door")  # oblique entry
    s.steps(((5.8,6.5),(9.5,3.25)),0.5,w=2.2,top=0.35,n=2)
    # Sun-room casements (east, photo: three tall lights) + half-timber gable
    for t in (0.28,0.5,0.72):
        s.win(((U1,-4.8),(U1,3.2)),t,1.3,1.0,2.9)
    for v in (-2.6,-0.8,1.0):
        s.box(U1-0.05,U1+0.18,v-0.09,v+0.09,3.25,4.6,mat="trim")
    s.box(U1-0.05,U1+0.18,-3.4,1.9,3.9,4.12,mat="trim")
    s.box(U1-0.05,U1+0.18,-1.0,-0.6,4.55,5.15,mat="trim")
    for u in (4.2,8.8):                                     # sun-room flank pillars/urns
        s.box(u-0.28,u+0.28,-5.25,-4.7,0,1.5,mat="wall")
        s.cyl(u,-4.98,0.24,1.5,1.85,mat="trim",seg=8)
    # Sparse irregular openings elsewhere; no regular S/N grid
    s.win(((U0,V0),(0.5,V0)),0.3,1.2,1.05,2.8)
    s.win(((U0,V0),(0.5,V0)),0.72,1.5,1.0,2.85)
    s.win(((0.5,V1),(U0,V1)),0.4,1.2,1.05,2.8)
    s.win(((U0,V1),(U0,V0)),0.42,1.2,1.05,2.8)
    s.win(((3.4,-4.8),(U1,-4.8)),0.5,1.4,1.0,2.85)
    s.chimney(-4.6,1.8,4.3,6.7,0.85); s.chimney(-1.4,-2.2,4.3,6.7,0.85)
    s.band(U0,0.5,V0,V1,0,0.6,mat="accent",off=0.07)
    s.brackets(((3.4,-5.35),(U1,-5.35)),EAVE-0.25,n=5)     # purlin/verge emphasis
    s.brackets(((U1+0.4,-4.8),(U1+0.4,3.2)),EAVE-0.25,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.8m from nomination form, story count and photo proportion; Overture height used as cross-check only.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
