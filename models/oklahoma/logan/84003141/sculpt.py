#!/usr/bin/env python3
"""Logan County Courthouse (84003141), 301 E. Harrison St., Guthrie.
Evidence: Text+photo: large four-story buff brick Beaux Arts/Neo-Classical Revival, stone foundation rusticated raised basement, two monumental Ionic brick columns define central porch, projecting modillion cornice surmounted by attic story, central portico pediment stone tympanum shield/wreath, flanking pavilions, tall windows. Front photo facing east viewed.
MATCH: score 60.2 dist 0.7m name-sim Logan County District Courthouse. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -90deg, modelled 34.7x26.4m at centre (0.47,-1.13), front N, eave 13.0m total 16.5m.
Gaps: attic/pediment simplified; side elevations follow front rhythm. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003141"; NAME='Logan County Courthouse'; GERS="218af512-28c3-4fdb-b987-d328784b3d66"
ANG=-90; EAVE=13.0; TOTAL=16.5; W=34.7; D=26.4; CU=0.47; CV=-1.13
WALL=[0.72, 0.58, 0.42, 1]; ROOF=[0.45, 0.46, 0.48, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-97.422453,35.876706)
FOOTPRINTS=[{'gersId': '218af512-28c3-4fdb-b987-d328784b3d66', 'version': 2, 'outline': [[-97.422609, 35.8768567], [-97.4226117, 35.8767859], [-97.4225776, 35.8767845], [-97.4225767, 35.876771], [-97.4225942, 35.8767703], [-97.4225977, 35.8766499], [-97.4225767, 35.8766506], [-97.4225776, 35.8766145], [-97.4226073, 35.8766131], [-97.422609, 35.8765458], [-97.4225216, 35.8765451], [-97.4225234, 35.8765691], [-97.422512, 35.876572], [-97.4225111, 35.8765557], [-97.422415, 35.876555], [-97.4224158, 35.8765699], [-97.4224071, 35.8765727], [-97.4224071, 35.8765444], [-97.4223284, 35.8765451], [-97.4223284, 35.8766138], [-97.4223547, 35.8766138], [-97.4223564, 35.8766506], [-97.4223354, 35.8766499], [-97.4223346, 35.8766648], [-97.4223424, 35.8766648], [-97.4223442, 35.8767342], [-97.4223346, 35.8767328], [-97.4223354, 35.8767554], [-97.4223555, 35.876754], [-97.4223582, 35.8767859], [-97.4223188, 35.8767852], [-97.4223232, 35.8768581], [-97.422412, 35.8768585], [-97.4224126, 35.8768477], [-97.4224148, 35.8768425], [-97.422419, 35.8768332], [-97.4224187, 35.8768481], [-97.4225176, 35.8768469], [-97.4225176, 35.8768316], [-97.4225238, 35.8768323], [-97.4225234, 35.8768574], [-97.422609, 35.8768567]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000002a000000b27f9e060c5b58c0a5e320d73cf041400c9af1110c5b58c0060c37853af041406b01eb820b5b58c0e29178793af041404da3247f0b5b58c0658a39083af04140ad1e8bc80b5b58c0534d5a023af04140593739d70b5b58c055455d1036f041404da3247f0b5b58c067823c1636f041406b01eb820b5b58c0865968e734f0414041237dff0b5b58c062dfa9db34f04140b27f9e060c5b58c01c391ca732f04140a17609980a5b58c00afc3ca132f04140dd32969f0a5b58c09297906a33f04140b98ac56f0a5b58c06f4be48233f041409b2cff6b0a5b58c0aa4f28fa32f04140c095ecd8085b58c0991249f432f04140139447dc085b58c03994467133f041404906cab7085b58c08088c38833f041404906cab7085b58c0f8be5d9b32f04140028bb26d075b58c00afc3ca132f04140028bb26d075b58c0741c89e134f04140f6f301dc075b58c0741c89e134f04140675023e3075b58c067823c1636f041405bbc0e8b075b58c055455d1036f0414008beb387075b58c0f6c65a8d36f04140b5ed6aa8075b58c0f6c65a8d36f04140f0a9f7af075b58c0722486d338f0414008beb387075b58c04eaac7c738f041405bbc0e8b075b58c0b3cb5c8539f0414049f25cdf075b58c08f519e7939f04140a30cb0ea075b58c0060c37853af041401a9f6e45075b58c0f4ce577f3af04140e415e357075b58c0c95ddfe23cf04140075c57cc085b58c01c5c3ae63cf04140c69adbce085b58c05289a18b3cf041402bd615d8085b58c0179f02603cf04140618db3e9085b58c00506ff113cf04140016e71e8085b58c0a587fc8e3cf04140017f42870a5b58c0ab8ceb843cf04140017f42870a5b58c0b80c93043cf0414006b243a10a5b58c0c949720a3cf04140dd32969f0a5b58c0b72000dd3cf04140b27f9e060c5b58c0a5e320d73cf04140",-97.422453,35.876706)
T,_th=uv_transform(ANG)
F=((-16.880000000000003, 12.07), (17.82, 12.07)); Bk=((17.82, -14.329999999999998), (-16.880000000000003, -14.329999999999998)); Lf=((-16.880000000000003, 12.07), (-16.880000000000003, -14.329999999999998)); Rt=((17.82, -14.329999999999998), (17.82, 12.07))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-16.88,17.82,-14.33,12.07,0,13.0)
    s.box(-16.88,17.82,-14.33,12.07,13.0,13.28,mat='roof')  # flat roof/parapet cap
    for t in (0.08, 0.22, 0.36, 0.64, 0.78, 0.92): s.win(F,t,1.1,0.95,3.35,'rect')
    for t in (0.08, 0.22, 0.36, 0.5, 0.64, 0.78, 0.92): s.win(Bk,t,1.1,0.95,3.35,'rect')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(Lf,t,1.1,0.95,3.35,'rect'); s.win(Rt,t,1.1,0.95,3.35,'rect')
    for t in (0.08, 0.22, 0.36, 0.5, 0.64, 0.78, 0.92): s.win(F,t,1.1,5.15,7.55,'rect')
    for t in (0.08, 0.22, 0.36, 0.5, 0.64, 0.78, 0.92): s.win(Bk,t,1.1,5.15,7.55,'rect')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(Lf,t,1.1,5.15,7.55,'rect'); s.win(Rt,t,1.1,5.15,7.55,'rect')
    for t in (0.08, 0.22, 0.36, 0.5, 0.64, 0.78, 0.92): s.win(F,t,1.1,9.35,11.75,'rect')
    for t in (0.08, 0.22, 0.36, 0.5, 0.64, 0.78, 0.92): s.win(Bk,t,1.1,9.35,11.75,'rect')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(Lf,t,1.1,9.35,11.75,'rect'); s.win(Rt,t,1.1,9.35,11.75,'rect')
    s.win(F,0.5,1.6,0.15,2.75,'door')  # main entry
    s.column(-4.33,13.67,1.4,11.6,0.55,mat='wall')  # monumental Ionic column
    s.column(2.07,13.67,1.4,11.6,0.55,mat='wall')  # monumental Ionic column
    s.roof_gable(-6.53,7.47,11.07,14.47,12.2,15.4,axis='u',over=0.2)  # pediment
    s.box(-6.53,7.47,12.07,14.27,0.6,1.4,mat='trim')  # portico podium
    s.band(-16.88,17.82,-14.33,12.07,12.20,12.52,mat='trim',off=0.08)
    s.band(-16.88,17.82,-14.33,12.07,0,1.60,mat='accent',off=0.09)  # raised stone basement
    s.steps(((-16.880000000000003, 12.07), (17.82, 12.07)),0.5,w=2.6,top=0.65,n=4)
    s.chimney(-11.53,-7.13,12.40,16.35,0.75,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.0m/total 16.5m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
