#!/usr/bin/env python3
"""US Post Office (Philadelphia), Old (95000788), 523 Main St., Philadelphia.
Evidence: Stucco post office, roughly rectangular, flat roof hidden by parapet, mostly one story with west mezzanine, brick basement/water table, five-bay north facade window-window-door-window-window, middle three bays articulated by brick header arches, central entrance with semicircular fanlight, lanterns, 12/12 wooden sash, brick/limestone sills, rear loading deck. Photos 1-2 viewed.
MATCH: score 90.0 point-in-footprint, area 350.7 m2, OSM+ML sources. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along facade at 0deg, +v toward front (90deg from east). Blocks (ou,ov,W,D,eave,roof): [(0, 0, 18, 18, 5.4, 'flat')].
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent judge's largest discrepancy; still HELD pending re-judge."""
import math, sys
from pathlib import Path
REF='95000788'; NAME='US Post Office (Philadelphia), Old'; GERS='ed699107-ba23-44b2-bde5-815777d15b06'
ANG=0; EAVE=5.0; TOTAL=7.02; W=18; D=18
WALL=[0.88, 0.82, 0.7, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.45, 0.3, 0.25, 1]; TEXTURE='stucco'
ANCHOR=(-89.1089075,32.7707463)
FOOTPRINTS=[
 {'gersId': 'ed699107-ba23-44b2-bde5-815777d15b06', 'version': 2, 'outline': [[-89.109007, 32.7708313], [-89.1090032, 32.7706584], [-89.1088081, 32.7706614], [-89.1088118, 32.7708343], [-89.109007, 32.7708313]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000003f027ff8f94656c0d81d9c99aa62404033ca8ee8f94656c0a03138efa46240408ec23fb6f64656c011a56208a5624040cf9ac4c5f64656c04991c6b2aa6240403f027ff8f94656c0d81d9c99aa624040',-89.1089075,32.7707463)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5: taller west mezzanine volume stepped above the main block,
    # parapets (no dark roof slab), brick water table, three brick arches with
    # semicircular fanlight and lanterns, documented sash sizes, rear loading
    # deck; invented uniform window rhythm removed.
    s.walls(-3.0,9.0,-9.0,9.0,0,5.0)
    s.walls(-9.0,-3.0,-9.0,9.0,0,6.6)  # west mezzanine volume
    s.box(-2.85,8.85,-8.85,8.85,5.0,5.28,mat="roof"); s.band(-3.0,9.0,-9.0,9.0,5.0,5.42,mat="trim",off=0.09)
    s.box(-8.85,-3.15,-8.85,8.85,6.6,6.88,mat="roof"); s.band(-9.0,-3.0,-9.0,9.0,6.6,7.02,mat="trim",off=0.09)
    s.band(-9.0,9.0,-9.0,9.0,0.82,1.08,mat="accent",off=0.1)  # brick water table
    F=((-9.0,9.0),(9.0,9.0))
    for u in (-6.0,0.0,6.0): s.win(F,(u+9)/18,2.05,1.05,4.25,"arch",mat="accent")  # three brick arches
    s.win(F,0.5,1.7,0.15,2.8,"door")
    s.win(F,0.5,1.15,3.15,4.05,"disc",mat="roof")  # semicircular fanlight
    for u in (-1.65,1.65): s.box(u-0.16,u+0.16,9.0,9.32,2.75,3.3,mat="trim")  # lanterns
    for t in (0.22,0.5,0.78):  # side sash at documented scale
        s.win(((-9.0,-9.0),(-9.0,9.0)),t,1.0,1.5,3.9,mat="roof")
        s.win(((9.0,9.0),(9.0,-9.0)),t,1.0,1.5,3.9,mat="roof")
    s.win(((-9.0,9.0),(-9.0,-9.0)),0.5,1.0,4.9,6.1,mat="roof")  # mezzanine window
    Bk=((9.0,-9.0),(-9.0,-9.0))
    for t in (0.18,0.38,0.82): s.win(Bk,t,1.0,1.5,3.9,mat="roof")
    s.win(Bk,0.62,1.6,0.95,3.1,"door")  # rear loading door
    s.box(-0.5,4.5,-11.2,-9.0,0.15,0.95,mat="trim")  # rear loading deck
    s.steps(F,0.5,w=2.6,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave/total from nomination form, documented dimensions and photo proportion; Overture height not used.",photo_credit="NRHP nomination Photos PDF / Text PDF photos / MDAH substitute as noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
