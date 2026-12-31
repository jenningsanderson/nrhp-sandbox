#!/usr/bin/env python3
"""St. John's Church (78000417), 105 Chapel St., Portsmouth.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos, cache-rockingham-5).
1807 brick church about 61x88ft, gable roof, Flemish bond, west facade projecting central pavilion central doorway/Palladian window/lunette, flanking doorways and arched windows, rusticated limestone trim, ogee brick cornice/modillions, pediment; sides five rectangular 1st-floor windows, four arched 2nd + circular bull's-eye forward bay in blind arch; square brick belfry arched louvered openings, octagonal wooden lantern arched windows Ionic columns, faceted dome short spire banneret weathervane. Photo west front + tower; interior not modelled.
MATCH: confident reassignment: REJECTED top a98bb106 'Saint John's Church Parish Hall' 437.9m2 south; chosen 527b4b78 named 'Saint John's Episcopal Church' 590.8m2 score44.9 dist12.9, 27x16m main body vs text 88x61ft plus east extension in footprint.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 34deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78000417"; NAME="St. John's Church"; GERS="527b4b78-163d-4dcc-a09c-8a1dfe4db65b"
ANG=34; EAVE=9.0; TOTAL=21.0
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="brick"
ANCHOR=(-70.755379436,43.078598964)
FOOTPRINTS=[
 {'gersId': '527b4b78-163d-4dcc-a09c-8a1dfe4db65b', 'version': 2, 'outline': [[-70.7553573, 43.0787326], [-70.7556373, 43.078595], [-70.7555726, 43.0785247], [-70.7555079, 43.0784544], [-70.7554936, 43.0784614], [-70.7553353, 43.0785392], [-70.7552274, 43.0785922], [-70.7552368, 43.0786023], [-70.7551807, 43.0786299], [-70.7552842, 43.0787423], [-70.7553407, 43.0787146], [-70.7553573, 43.0787326]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c000000df1225c657b051c08510ebe8138a4540d1c88c5c5cb051c08750a5660f8a45403cb02d4d5bb051c0d036ed180d8a4540a897ce3d5ab051c0181d35cb0a8a45409615d4015ab051c0cb7fed050b8a4540ebc0de6957b051c01dba8f920d8a4540c2024ea555b051c0405c284f0f8a4540162fbbcc55b051c0f8f1e1a30f8a454081446ee154b051c06f7e688b108a4540e08b8a9356b051c0eaa7493a148a45409ef5848057b051c0de5bec51138a4540df1225c657b051c08510ebe8138a4540",-70.755379436,43.078598964)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-17.6,9.8,-7.5,9.5,0,9.0); s.roof_gable(-17.6,9.8,-7.5,9.5,9.0,13.2,axis='u',over=0.35)
    s.walls(9.8,15.3,-6.2,8.8,0,7.0); s.roof_gable(9.8,15.3,-6.2,8.8,7.0,10.0,axis='u',over=0.3)
    s.walls(-19.2,-17.6,-2.5,4.5,0,8.6)
    F=((-19.2,-2.5),(-19.2,4.5)); Lf=((-17.6,-7.5),(9.8,-7.5)); Rt=((9.8,9.5),(-17.6,9.5))
    s.win(F,0.5,1.5,0.5,3.6,'door'); s.win(F,0.5,1.6,4.6,7.6,'arch'); s.win(F,0.5,1.4,8.0,9.2,'arch')
    for seg in (((-17.6,-7.5),(-17.6,-2.5)),((-17.6,4.5),(-17.6,9.5))):
        s.win(seg,0.5,1.3,0.5,3.6,'door'); s.win(seg,0.5,1.1,4.8,7.8,'arch')
    for seg in (Lf,Rt):
        for t in (0.12,0.32,0.52,0.72,0.92): s.win(seg,t,1.0,1.2,3.8)
        for t in (0.32,0.52,0.72,0.92): s.win(seg,t,1.0,5.0,8.0,'arch')
        s.win(seg,0.12,1.1,5.2,6.6,'disc')
    s.band(-17.6,9.8,-7.5,9.5,8.55,9.0,mat='accent',off=0.12)
    s.walls(-18.6,-15.6,-1.2,3.2,9.0,14.2,mat='wall'); s.box(-18.9,-15.3,-1.5,3.5,14.2,14.6,mat='trim')
    for seg in (((-18.6,-1.2),(-15.6,-1.2)),((-15.6,3.2),(-18.6,3.2)),((-18.6,3.2),(-18.6,-1.2)),((-15.6,-1.2),(-15.6,3.2))):
        s.win(seg,0.5,1.0,10.2,13.4,'arch')
    s.cyl(-17.1,1.0,1.7,14.6,17.6,mat='trim',seg=8); s.cone(-17.1,1.0,1.95,17.6,20.2,mat='roof',seg=8)
    s.box(-17.25,-16.95,0.85,1.15,20.2,21.0,mat='accent')
    s.steps(F,0.5,w=2.2,top=0.5,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 21.0m from nomination form/storeys + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
