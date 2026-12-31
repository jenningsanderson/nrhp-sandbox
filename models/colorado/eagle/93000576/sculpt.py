#!/usr/bin/env python3
"""First Evangelical Lutheran Church (93000576), 400 2nd St., Gypsum.
Evidence (text+photos): 1890 one-story front-gabled wood-frame Gothic church shiplap white blue-gray trim, main body ~36x25ft facing east, front vestibule projecting 4ft/8ft wide forming steeple, rear chancel projecting 5ft/10ft wide hipped roof, very steep front-gabled asphalt roof, pointed-arch stained-glass windows: two flanking vestibule front, three evenly spaced each long north/south side, pair black paneled doors pointed transom, circular vent, square shingled belfry paired pointed louvered openings front single sides, tall octagonal shingled spire wood cross. Photo 1 viewed: steep spire over narrow vestibule, round vent.
MATCH: score37.7 dist2.3m margin8.0 over 112m2 candidate north; chosen 261m2 26x10.2m far larger than text ~13.7x7.6m incl projections - footprint likely merged with later annex/parish hall west; church modelled at east end, lower annex fills west footprint, flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=26.0m at -0.3deg, v=10.2m, front at +v unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="93000576"; NAME='First Evangelical Lutheran Church'; GERS="2c9ad004-8020-42da-8176-89f1c1b47ee1"
ANG=-0.3; EAVE=3.6; TOTAL=7.2; W=26.0; D=10.2
WALL=[0.92, 0.92, 0.9, 1]; ROOF=[0.32, 0.3, 0.32, 1]; ACCENT=[0.45, 0.55, 0.65, 1]; TEXTURE="wood"
ANCHOR=(-106.9528544,39.6454724)
FOOTPRINTS=[
 {'gersId': '2c9ad004-8020-42da-8176-89f1c1b47ee1', 'version': 2, 'outline': [[-106.9527023, 39.645426], [-106.9527072, 39.6455179], [-106.9530047, 39.6455185], [-106.9530034, 39.6454272], [-106.9527023, 39.645426]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000bc541113f9bc5ac07afeb4519dd243407baa9e27f9bc5ac0c6bd9e54a0d24340cbdb6c07febc5ac0433ba759a0d2434084fef801febc5ac074f9c55b9dd24340bc541113f9bc5ac07afeb4519dd24340",-106.9528544,39.6454724)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(1.5,W2-1.2,-3.8,3.8,0,EAVE)
    s.roof_gable(1.5,W2-1.2,-3.8,3.8,EAVE,TOTAL,axis='u',over=0.4)
    s.walls(-W2,1.5,-D2,D2,0,3.2,mat='wall')
    s.roof_gable(-W2,1.5,-D2,D2,3.2,5.0,axis='u',over=0.35)
    #STAGE2
    for u in (3.2,6.2,9.2):
        s.win(((u,3.8),(u+0.1,3.8)),0.5,0.9,1.2,3.1,'gothic')
        s.win(((1.5,3.8),(W2-1.2,3.8)),(u-1.5)/(W2-2.7),0.9,1.2,3.1,'gothic')
        s.win(((W2-1.2,-3.8),(1.5,-3.8)),1-(u-1.5)/(W2-2.7),0.9,1.2,3.1,'gothic')
    s.win(Rt,0.28,0.85,1.2,3.0,'gothic'); s.win(Rt,0.72,0.85,1.2,3.0,'gothic')
    for t in (0.25,0.5,0.75): s.win(F,t,1.0,1.1,2.5); s.win(Bk,t,1.0,1.1,2.5)
    #STAGE3
    s.walls(W2-1.2,W2,-1.25,1.25,0,5.6)
    s.win(((W2,-1.25),(W2,1.25)),0.5,1.35,0.15,2.6,'door')
    s.win(((W2,-1.25),(W2,1.25)),0.5,0.7,3.4,4.1,'disc')
    s.box(W2-1.35,W2+0.15,-1.4,1.4,5.6,7.4,mat='wall')
    s.win(((W2+0.15,-1.4),(W2+0.15,1.4)),0.38,0.55,5.9,7.0,'gothic'); s.win(((W2+0.15,-1.4),(W2+0.15,1.4)),0.62,0.55,5.9,7.0,'gothic')
    s.cone(W2-0.6,0,1.55,7.4,12.2,mat='roof',seg=8)
    s.box(W2-0.72,W2-0.48,-0.08,0.08,12.2,13.1,mat='trim'); s.box(W2-0.95,W2-0.25,-0.08,0.08,12.65,12.85,mat='trim')
    s.steps(((W2,-1.25),(W2,1.25)),0.5,w=1.8,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Nave eave 3.6/ridge 7.2m steep gable inferred; spire total ~13.1m from photo proportion.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
