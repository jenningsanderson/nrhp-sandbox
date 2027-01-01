#!/usr/bin/env python3
"""Logan County Courthouse (79000615), Main St., Sterling.
Evidence (text+photos): 2.5-story+basement courthouse beige-white brick terra-cotta quoins, metallic central dome, dormer each facade, chimney, triangular-pediment main entrance medallion, arched 1st/ flat-arch keystone 2nd windows, dentil cornice. Photo1 viewed.
MATCH: candidate#0 score28.8 dist11.2m area627m2 name=None evidence=['dist 11.2m']; problem: assumptive nearest 11.2m, name/address convergence. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 30.4m at 148.9deg, v depth 26.5m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='79000615'; NAME='Logan County Courthouse'; GERS='7c30a686-47ba-413b-811b-1375fd1b1cc3'
ANG=148.9; EAVE=9.6; TOTAL=13.5; W=30.4; D=26.5
WALL=[0.85, 0.8, 0.7, 1]; ROOF=[0.45, 0.48, 0.5, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick/terra-cotta'
ANCHOR=(-103.20968599199999, 40.623566136)
FOOTPRINTS=[{"gersId":'7c30a686-47ba-413b-811b-1375fd1b1cc3',"version":3,"outline":[[-103.2097239, 40.623664], [-103.2097628, 40.62368], [-103.2097947, 40.6236351], [-103.209811, 40.6236417], [-103.2098396, 40.6236014], [-103.2098663, 40.6235639], [-103.2098232, 40.6235462], [-103.2098417, 40.6235202], [-103.2097592, 40.6234864], [-103.2097709, 40.6234699], [-103.2097371, 40.6234561], [-103.2097006, 40.6234411], [-103.209689, 40.6234574], [-103.209612, 40.6234258], [-103.2095963, 40.6234478], [-103.2095569, 40.6234317], [-103.2094687, 40.6235555], [-103.2095101, 40.6235725], [-103.2094931, 40.6235964], [-103.2095505, 40.6236199], [-103.2095356, 40.6236409], [-103.2096329, 40.6236808], [-103.2096443, 40.6236648], [-103.2097055, 40.6236899], [-103.2097239, 40.623664]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000001900000022ecca1d6ccd59c0a5d8d138d44f4440b67af3c06ccd59c0ab9509bfd44f4440f2d7bf466dcd59c0a0916346d34f4440d4d51d8b6dcd59c0fff5c07dd34f4440f7d912036ecd59c0b25eb12bd24f444015c20f736ecd59c0adbb1ef1d04f44404b7c49be6dcd59c0c545a45cd04f444092b5e10b6ecd59c09cb28982cf4f44403f02dab16ccd59c019c00067ce4f4440c2c9ece26ccd59c02c4597dccd4f4440815028556ccd59c0f0fed368cd4f4440e7bc10bc6bcd59c0bbbdffeacc4f44402e55698b6bcd59c07fb9bb73cd4f4440593673486acd59c0c73da76acc4f4440357799066acd59c0afe13323cd4f4440ac09586169cd59c01465259ccc4f4440480268ef67cd59c0d7dea7aad04f4440a1eb0c9d68cd59c0ad174339d14f4440364fbf5568cd59c0a0f3bf01d24f44401217804669cd59c041d1e1c6d24f44404156010869cd59c058f90a77d34f44409a6a1ca06acd59c05292bfc5d44f4440bd12edcf6acd59c04cd5873fd44f4440a5129ed06bcd59c03aac1512d54f444022ecca1d6ccd59c0a5d8d138d44f4440',-103.20968599199999,40.623566136)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,7.4,over=0.45)
    # Stage 2: openings/features
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:
        if not (t==0.5 and 0==0): s.win(F,t,1.15,0.9,3.69,'arch')
        s.win(Bk,t,1.05,0.9,3.69,'arch')
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(Lf,t,1.0,0.9,3.69,'arch'); s.win(Rt,t,1.0,0.9,3.69,'arch')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:
        if not (t==0.5 and 1==0): s.win(F,t,1.15,5.4,8.19,'arch')
        s.win(Bk,t,1.05,5.4,8.19,'arch')
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(Lf,t,1.0,5.4,8.19,'arch'); s.win(Rt,t,1.0,5.4,8.19,'arch')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,4.5,4.72,mat='trim',off=0.06)  # belt course
    s.steps(F,0.5,w=2.6,top=0.55,n=4)
    s.chimney(8.5,0,EAVE-0.4,TOTAL+0.9,0.85)
    s.cyl(0,0,5.8,EAVE,TOTAL-0.6,mat='trim',seg=14)  # drum
    s.cone(0,0,6.4,TOTAL-0.6,TOTAL+1.4,mat='roof',seg=14)  # dome (conical approx)
    s.dormer(-7.6,D2-1.2,'N',EAVE+0.25,w=1.25,h=1.45,depth=1.5)
    s.dormer(7.6,D2-1.2,'N',EAVE+0.25,w=1.25,h=1.45,depth=1.5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.6m/total 13.5m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
