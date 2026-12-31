#!/usr/bin/env python3
"""Arizona-Sonora Manufacturing Company Machine Shop (85001851), Grand Ave. at Arroyo Blvd., Nogales.
Evidence read/viewed: Text PDF not digitized; inventory form+photo in Photos PDF viewed. 1901 Arizona-Sonora Manufacturing Co. Machine Shop, 1.5-story 100x50ft Mission Revival fired-brick industrial, gable roof with monitor, corrugated sheet steel, parapet with rounded pediment at gable walls, large round-arch gable ventilators east/west, multiple freight doors north/south (paired windows modified), main original door west infilled, canopy over north loading dock, star tie-rod plates.
MATCH: Score38.4 dist1.6m area828.4m2 margin 2.8 over 45.7m2 fragment; footprint larger than 100x50ft=465m2 core incl. dock/canopy zone, modelled as 28x15m shop block + north dock canopy within it, openings on shop walls only.
Frame: u at 41.5deg, modelled block u[-11,17] v[-13,2] m about anchor;
openings placed only on modelled wall segments below, never on footprint bbox.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001851"; NAME='Arizona-Sonora Manufacturing Company Machine Shop'; GERS="5dd1c43c-5d54-4e77-9fe3-e036c3dbf1e2"
ANG=41.5; EAVE=5.2; TOTAL=7.4
WALL=[0.6, 0.36, 0.29, 1]; ROOF=[0.52, 0.53, 0.55, 1]; ACCENT=[0.3, 0.26, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-110.93813988,31.33984836)
FOOTPRINTS=[{'gersId': '5dd1c43c-5d54-4e77-9fe3-e036c3dbf1e2', 'version': 2, 'outline': [[-110.9381821, 31.3400845], [-110.9383845, 31.3399326], [-110.9382946, 31.3398452], [-110.9382786, 31.3398573], [-110.9382001, 31.3397811], [-110.938177, 31.3397984], [-110.9381304, 31.3397531], [-110.938116, 31.3397639], [-110.9380848, 31.3397335], [-110.9379147, 31.3398611], [-110.9379473, 31.3398927], [-110.9379685, 31.3398769], [-110.9381821, 31.3400845]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000544cef2c0bbc5bc063601dc70f573f40b1a4dc7d0ebc5bc021d8a7d205573f40dc40cb040dbc5bc0dcb3531800573f405962afc10cbc5bc08ece54e300573f40a7a66e780bbc5bc0854ce8e4fb563f4000378b170bbc5bc0ae3b2707fd563f408ad816540abc5bc0f136250ffa563f40adf6b0170abc5bc086dc56c4fa563f40fb37d49409bc5bc00adb4fc6f8563f4002bc60cb06bc5bc0beae152301573f40c7b71c5407bc5bc02ea63e3503573f40670b08ad07bc5bc0762a2a2c02573f40544cef2c0bbc5bc063601dc70f573f40",-110.93813988,31.33984836)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-11,17,-13,2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,6.9,axis='u',over=0.3)
    s.box(-7,13,-7.2,-3.8,6.55,7.15,mat='roof')
    s.box(U0,U1,2,8.5,3.4,3.62,mat='roof')
    # Stage 2
    for t in (0.16,0.38,0.62,0.86):
        s.win(F,t,2.6,0.15,3.6,'door'); s.win(Bk,t,2.6,0.15,3.6,'door')
    s.win(Lf,0.5,2.2,3.7,5.9,'arch'); s.win(Rt,0.5,2.2,3.7,5.9,'arch')
    s.win(Lf,0.5,1.6,0.15,3.2,'door')
    # Stage 3
    s.box(U0-0.25,U0+0.25,-8.5,-2.5,EAVE,6.55,mat='wall')
    s.box(U1-0.25,U1+0.25,-8.5,-2.5,EAVE,6.55,mat='wall')
    for u in (-9,-3,3,9,15): s.column(u,8.2,0,3.4,0.14)
    for t in (0.27,0.5,0.73): s.win(F,t,0.45,4.35,4.8,'disc')
    s.band(U0,U1,V0,V1,4.95,5.2,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.2m/total 7.4m monitor from photo proportion; Overture ML height 3.94m rejected as too low for 1.5-story shop.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
