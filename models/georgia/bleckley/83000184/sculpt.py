#!/usr/bin/env python3
"""Hillcrest (83000184), 706 Beech St., Cochran.
Evidence: NPS nomination Section 7 + Photos PDF (cache-ga5). Hillcrest: two-story Neoclassical weatherboard house, hipped roof, brick foundation, four tall corbelled chimneys, massive two-story Ionic entrance portico with decorated pediment, one-story wrap-around porch with balcony in portico area, bracketed entablature, 1/1 sash (some leaded upper), double doors with sidelights/leaded overlights, rear kitchen ell. Photo 1 viewed.
MATCH: Nearest 21.1m score18.9 area276.1 height8.16 fits two-story+hip; next candidates 37.9m height2.57 rejected as too low/small. Assumptive nearest<=25m on Beech St, identity_held. GERS d6cafdba-5f84-44af-92ca-0e310f30d0cd v4 score 18.9 dist 21.1m area 276.1m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 48.0deg, front at +v (inferred street side; openings on all elevations).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83000184"; NAME='Hillcrest'; GERS="d6cafdba-5f84-44af-92ca-0e310f30d0cd"
ANG=48.0; EAVE=7.2; TOTAL=10.6
U0,U1,V0,V1=-8.5,8.5,-8,8
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.2, 0.24, 0.28, 1]; TEXTURE="weatherboard"
ANCHOR=(-83.35120082,32.39407802)
FOOTPRINTS=[{'gersId': 'd6cafdba-5f84-44af-92ca-0e310f30d0cd', 'version': 4, 'outline': [[-83.3512437, 32.3940271], [-83.3512706, 32.3940089], [-83.3511955, 32.39395], [-83.3511043, 32.3940361], [-83.3511204, 32.3940497], [-83.3510774, 32.3940905], [-83.3511633, 32.3941584], [-83.3511847, 32.3941403], [-83.3512384, 32.3941765], [-83.3512813, 32.3941358], [-83.3512437, 32.3941041], [-83.3512866, 32.3940588], [-83.3512437, 32.3940271]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000441bdbc67ad654c06e1ee27a6f324040f7c2ae377bd654c09eea35e26e32404027c0b0fc79d654c02d211ff46c3240400a7f2b7e78d654c0c17861c66f32404057bdb2c178d654c0d23f77387032404057d7570d78d654c00795b88e713240408c43a27579d654c0cbb84ec873324040c25664cf79d654c08f447930733240405c46a0b07ad654c0062d24607432404091cc8f647bd654c06697b90a73324040441bdbc67ad654c0195cce007232404079a1ca7a7bd654c0bb59cd8470324040441bdbc67ad654c06e1ee27a6f324040",-83.35120082,32.39407802)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.walls(-5,2,V0-3,V0,0,3.6)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,5.5,over=0.55)
    for t in (0.18,0.38,0.62,0.82):
        s.win(F,t,1.0,1.1,3.2); s.win(F,t,1.0,4.4,6.6)
        s.win(Bk,t,1.0,1.1,3.2); s.win(Bk,t,1.0,4.4,6.6)
    s.win(F,0.5,1.7,0.2,3.3,'door'); s.win(F,0.5,1.4,4.3,6.6,'door')
    for t in (0.25,0.5,0.75):
        s.win(Lf,t,1.0,1.1,3.2); s.win(Lf,t,1.0,4.4,6.6)
        s.win(Rt,t,1.0,1.1,3.2); s.win(Rt,t,1.0,4.4,6.6)
    # Stage 5 fix: massive two-story Ionic portico projecting well clear of the
    # wrap porch, pediment on the front plane, balcony between its columns.
    s.box(U0-1.7,U1+1.7,V1,V1+2.3,3.45,3.72,mat='trim')
    s.box(U0-1.7,U0,V0,V1,3.45,3.72,mat='trim'); s.box(U1,U1+1.7,V0,V1,3.45,3.72,mat='trim')
    for u in (-7.8,-5.2,5.2,7.8): s.column(u,V1+2.0,0,3.45,0.16)
    for v in (-5.5,-1.8,1.8,5.5):
        s.column(U0-1.45,v,0,3.45,0.16); s.column(U1+1.45,v,0,3.45,0.16)
    for u in (-3.3,-1.1,1.1,3.3):
        s.column(u,V1+3.05,0,7.05,0.29)
        s.box(u-0.42,u+0.42,V1+2.63,V1+3.47,6.72,7.05,mat='trim')
        s.box(u-0.42,u+0.42,V1+2.63,V1+3.47,0,0.4,mat='trim')
    s.box(-4.35,4.35,V1+2.45,V1+3.65,7.05,7.62,mat='trim')
    s.pyramid(0,V1+3.05,4.35,0.72,7.62,9.25,mat='trim')
    s.win(((-4.35,V1+3.3),(4.35,V1+3.3)),0.5,0.85,7.85,8.6,'disc')
    s.rail(((-3.9,V1+2.95),(3.9,V1+2.95)),3.72,4.62,n=15)
    s.band(U0,U1,V0,V1,6.85,7.2,mat='trim',off=0.1)
    for u,v in ((-6,-5),(6,-5),(-6,5),(6,5)): s.chimney(u,v,6.6,10.6,0.9)
    s.steps(F,0.5,w=2.6,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 10.2m from nomination form, photo proportion and footprint scale; Overture height 8.155113220214844 noted not blindly used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
