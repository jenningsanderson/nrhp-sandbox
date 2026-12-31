#!/usr/bin/env python3
"""Miller Farmstead (12000869), 2913 KS 4, La Crosse.
Evidence read/viewed: NPS nomination Section 7 + photos embedded in Text PDF / Photos PDF (see README). Miller Farmstead (19 resources, 1881-1970); modelled resource is the house (resource 5, non-contributing due vinyl): 1881 two-story limestone section 28x36 ft with 2/2 wood windows and '1881 MILLER' date stone, c.1900-03 two-story wood-frame west addition 24.5x30 ft, 1885 east kitchen 10x15.5 ft + 1963 13x10 ft east addition, all additions vinyl-clad. Photo 2 (south elevation) viewed: twin south front gables (west addition left, stone section centre with 'M' in gable), low porch across west/centre, one-story east wing with shallow roof, two chimneys. Other farmstead buildings not modelled.
MATCH: identity_held / assumptive nearest: score 19.9, dist 20.1 m, area 254.1 m2, margin 19.9 over next candidate. 19.5x13.4 m envelope fits house-with-additions extent in Photo 2; rejected 137.3 m2 NW footprint (fits 38x33 ft horse barn + lean-to), 81.7 m2 N (first barn scale), 325.5 m2 NW (42x80 ft machine shed). NRHP point lies S of house in yard/drive. Complex: only house modelled. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 19.5m at 0.9deg, v depth 13.4m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="12000869"; NAME="Miller Farmstead"; GERS="cfe7fd9b-0102-49f5-a6f2-63dbeaf07d69"
ANG=0.9; EAVE=6.4; TOTAL=9.0; W=19.5; D=13.4
WALL=[0.93,0.92,0.89,1]; ROOF=[0.42,0.40,0.38,1]; ACCENT=[0.25,0.24,0.22,1]; TEXTURE="clapboard"
ANCHOR=(-99.2325269,38.5385269)
FOOTPRINTS=[
 {'gersId': 'cfe7fd9b-0102-49f5-a6f2-63dbeaf07d69', 'version': 4, 'outline': [[-99.2324173, 38.5385875], [-99.2326388, 38.5385849], [-99.2326365, 38.5384663], [-99.232415, 38.5384689], [-99.2324173, 38.5385875]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000093a1cfecdfce58c06744696ff0444340f771d98de3ce58c049cf9959f0444340c7d63384e3ce58c0c33fb676ec44434064062ae3dfce58c0e0b4858cec44434093a1cfecdfce58c06744696ff0444340",-99.2325269,38.5385269)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-9.5,-2.5,-4.0,5.0,0,6.2); s.roof_gable(-9.5,-2.5,-4.0,5.0,6.2,8.6,axis='v',over=0.35)
    # Stage 5 (judge fix): 1881 limestone centre in pale stone 'trim' with coursing,
    # distinct from white vinyl-clad additions ('wall' clapboard).
    s.walls(-2.5,4.5,-4.5,5.5,0,6.4,mat='trim'); s.roof_gable(-2.5,4.5,-4.5,5.5,6.4,9.0,axis='v',over=0.35,gable='trim')
    for h in (0.8,1.6,2.4,3.2,4.0,4.8,5.6):  # limestone coursing lines, behind window trim
        s.seg((-2.5,-4.5),(4.5,-4.5),h,h+0.07,mat='roof',off=0.035)
        s.seg((4.5,5.5),(-2.5,5.5),h,h+0.07,mat='roof',off=0.035)
    s.walls(4.5,9.5,-3.0,3.5,0,3.2); s.roof_gable(4.5,9.5,-3.0,3.5,3.2,4.6,axis='u',over=0.3)
    # Stage 2: openings/features
    S1=((-9.5,-4.0),(-2.5,-4.0)); S2=((-2.5,-4.5),(4.5,-4.5)); S3=((4.5,-3.0),(9.5,-3.0))
    N1=((-2.5,5.5),(4.5,5.5)); E=((9.5,-3.0),(9.5,3.5)); Wd=((-9.5,5.0),(-9.5,-4.0))
    for t in (0.3,0.7): s.win(S1,t,0.9,3.9,5.7); s.win(S2,t,0.9,3.9,5.8)
    s.win(S1,0.5,1.1,0.2,2.5,'door'); s.win(S1,0.18,0.9,0.9,2.7)
    s.win(S2,0.5,1.2,0.2,2.6,'door'); s.win(S2,0.15,0.9,0.9,2.7); s.win(S2,0.85,0.9,0.9,2.7)
    s.win(S3,0.35,1.4,0.9,2.5); s.win(S3,0.75,1.0,0.2,2.4,'door')
    for t in (0.25,0.55,0.85): s.win(N1,t,0.9,0.9,2.7); s.win(N1,t,0.9,3.9,5.8)
    # Stage 5: side/rear openings beyond the south front (west addition + east wing north)
    N2=((-2.5,5.0),(-9.5,5.0)); N3=((9.5,3.5),(4.5,3.5))
    for t in (0.3,0.7): s.win(N2,t,0.9,0.9,2.7); s.win(N2,t,0.9,3.9,5.7)
    s.win(N2,0.5,1.0,0.2,2.5,'door')
    for t in (0.3,0.7): s.win(N3,t,0.9,0.9,2.5)
    for t in (0.3,0.7): s.win(E,t,0.9,0.9,2.5); s.win(Wd,t,0.9,0.9,2.7); s.win(Wd,t,0.9,3.9,5.7)
    # Stage 3: materials/refinement
    s.box(-9.3,4.3,-6.0,-4.2,0.25,0.45,mat='trim')  # south porch deck
    s.box(-9.5,4.5,-6.1,-4.0,3.05,3.25,mat='roof')  # porch shed roof slab
    for u in (-9.0,-6.0,-3.0,0.0,3.0,4.2): s.column(u,-5.8,0.45,3.05,0.09)
    s.box(0.6,1.4,-4.62,-4.48,7.3,8.1,mat='accent')  # 'M' gable plaque (lettering not modelled)
    s.box(0.2,1.8,-4.6,-4.45,2.75,3.15,mat='trim')  # date-stone band over door
    s.chimney(-6.0,2.5,7.2,9.0,0.65); s.chimney(2.8,3.0,7.6,9.4,0.7)
    s.steps(((-2.5,-6.0),(4.5,-6.0)),0.5,w=2.0,top=0.45,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Twin south-gabled two-story blocks (west addition + limestone centre) + one-story east wing, south porch, chimneys, gable plaque/date-stone bands. Heights from photo proportion (2 stories + steep gables); Overture ML height 2.87 m rejected as implausibly low for two-story house.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
