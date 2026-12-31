#!/usr/bin/env python3
"""De Baca County Courthouse (87000896), 500 blk. Ave. C, Fort Sumner.
Evidence read/viewed: Spanish Colonial Revival 2.5-story blond brick/concrete courthouse, truncated hipped mixed clay-tile roof, NW chimney, projecting brick quoins, concrete floor band, 2/2 windows with lug sills, raised classically detailed portico with cast-concrete columns, balcony with iron railing above entablature, double doors/sidelights/transom, arched multi-light east entry detail. Text only: Photos PDF is the 22,151-byte not-digitized placeholder.
MATCH: Score 114 point-in-footprint, name-sim 0.96; 24.4x16.0m rectangle. Anchor vertex-mean.
Frame: u axis 0.0 deg from east, v 90 deg CCW; coordinates in metres about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='87000896'; NAME='De Baca County Courthouse'; GERS='fb2fa8bc-81f9-4fe5-8116-e6c20fbe85e2'
ANG=0; EAVE=8.6; TOTAL=11.4
WALL=[0.8, 0.68, 0.5, 1]; ROOF=[0.72, 0.4, 0.24, 1]; ACCENT=[0.07, 0.11, 0.15, 1]; TEXTURE='brick'
ANCHOR=(-104.24346105,34.47220155)
FOOTPRINTS=[{"gersId": 'fb2fa8bc-81f9-4fe5-8116-e6c20fbe85e2', "version": 2, "outline": [[-104.2433282, 34.4722717], [-104.2435922, 34.4722738], [-104.2435939, 34.4721314], [-104.2433299, 34.4721293], [-104.2433282, 34.4722717]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000734c71b0920f5ac0c5292966733c4140e223bd03970f5ac0fbe0c677733c41405380de0a970f5ac015353dcd6e3c4140e5a892b7920f5ac0df7d9fbb6e3c4140734c71b0920f5ac0c5292966733c4140',-104.24346105,34.47220155)
T,_th=uv_transform(ANG)
def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def flat(s,u0,u1,v0,v1,h): s.box(u0,u1,v0,v1,h,h+0.18,mat="roof")
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-12.1,12.1,-7.9,7.9,0,8.6)
    s.roof_hip(-12.1,12.1,-7.9,7.9,8.6,11.4,5.5,over=.45)
    s.box(-7,7,-3.5,3.5,11.15,11.4,mat='roof')
    # Stage 2: openings/features
    for t in (.12,.28,.44,.62,.78,.9): s.win(S(-12.1,7.9,12.1,7.9),t,1.3,1.4,3.8); s.win(S(-12.1,7.9,12.1,7.9),t,1.3,5.2,7.8); s.win(S(12.1,-7.9,-12.1,-7.9),t,1.3,1.4,3.8); s.win(S(12.1,-7.9,-12.1,-7.9),t,1.3,5.2,7.8)
    for t in (.25,.5,.75): s.win(S(12.1,7.9,12.1,-7.9),t,1.3,5.2,7.8); s.win(S(-12.1,-7.9,-12.1,7.9),t,1.3,1.4,3.8); s.win(S(-12.1,-7.9,-12.1,7.9),t,1.3,5.2,7.8)
    s.win(S(12.1,7.9,12.1,-7.9),.5,2.0,1.2,4.2,'arch')
    # Stage 3: materials/refinement
    s.band(-12.1,12.1,-7.9,7.9,4.35,4.6,mat='trim',off=.08)
    s.band(-12.1,12.1,-7.9,7.9,8.25,8.6,mat='trim',off=.1)
    s.box(12.1,14.3,-3.2,3.2,4.9,5.2,mat='trim'); s.rail(((14.2,-3.1),(14.2,3.1)),5.2,6.1,n=9)
    s.column(13.9,-2.7,1.2,4.9,.2); s.column(13.9,2.7,1.2,4.9,.2); s.column(13.9,0,1.2,4.9,.2)
    s.steps(S(12.1,7.9,12.1,-7.9),.5,w=4.5,top=1.2,n=5)
    s.chimney(-10.5,6.2,9.5,12.0,.8)
    # Stage 5 fix: raised portico at full scale with balcony + iron railing; quoins
    s.box(12.1,15.0,-3.8,3.8,1.0,1.25,mat='trim')
    s.column(14.6,-3.2,1.25,5.0,.26); s.column(14.6,3.2,1.25,5.0,.26); s.column(14.6,0,1.25,5.0,.26)
    s.box(12.1,15.1,-4.0,4.0,5.0,5.45,mat='trim'); s.box(12.1,15.1,-4.0,4.0,5.45,5.62,mat='trim')
    s.rail(((15.0,-3.9),(15.0,3.9)),5.62,6.55,n=13)
    s.rail(((12.3,-3.9),(15.0,-3.9)),5.62,6.55,n=5); s.rail(((15.0,3.9),(12.3,3.9)),5.62,6.55,n=5)
    for u,v in ((-12.1,-7.9),(-12.1,7.9),(12.1,-7.9),(12.1,7.9)): s.box(u-.3,u+.3,v-.3,v+.3,0,8.6,mat='trim')
    s.win(S(12.1,7.9,12.1,-7.9),.5,2.7,1.2,4.7,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6m/total 11.4m from nomination form, photo proportion and Overture height 7.309955596923828; see README.',photo_credit="NRHP nomination Text/Photos PDF (cache-nm1)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
