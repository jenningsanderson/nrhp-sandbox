#!/usr/bin/env python3
"""Indian Stream Schoolhouse (11000730), Tabor Rd., Pittsburg.
Evidence: 1-1/2 story front-gable 3x4 bay wood-frame, faces east to Tabor Rd deeply set back, concrete foundation, asphalt roof, brick corbeled chimney near rear west end, square clapboard belfry with hipped roof at front east end, butt clapboards, 2/2 sash, double entry doors center front with window each side and two in gable peak, three windows each side, rear west shed addition. Text+embedded photos (Photos PDF is placeholder PNG; photo log in text).
MATCH: assumptive identity_held: REJECTED top 118ace56 point-in-footprint score90 (unnamed 90.2m2) in favour of 67249237 exact OSM name 'Indian Stream Schoolhouse', class school, 1 floor, score41.1 dist23.9m, 9.6x11.8m matching 3x4-bay plan; third similar rectangle a7ad9cde west also rejected as unnamed. GERS 67249237-8e5c-4ef2-b4ad-4a512ac26838 v1 score 41.1 dist 23.9m area 115.4m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 14deg.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="11000730"; NAME='Indian Stream Schoolhouse'; GERS="67249237-8e5c-4ef2-b4ad-4a512ac26838"
ANG=14; EAVE=4.2; TOTAL=7.2
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.32, 0.31, 0.3, 1]; ACCENT=[0.35, 0.3, 0.28, 1]; TEXTURE="clapboard"
ANCHOR=(-71.4443617,45.0465503)
FOOTPRINTS=[{'gersId': '67249237-8e5c-4ef2-b4ad-4a512ac26838', 'version': 1, 'outline': [[-71.4444191, 45.0464953], [-71.4442738, 45.0465216], [-71.4443042, 45.0466054], [-71.4444495, 45.0465791], [-71.4444191, 45.0464953]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f00dcf5c71dc51c07775d88ef38546400f5e60fb6edc51c05f47776bf48546406e1ee27a6fdc51c093686e2af78546404fce50dc71dc51c0ac96cf4df6854640f00dcf5c71dc51c07775d88ef3854640",-71.4443617,45.0465503)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-5.9,4.2,-4.8,4.8,0,4.2); s.roof_gable(-5.9,4.2,-4.8,4.8,4.2,7.2,axis='u')
    s.walls(-5.9,-4.2,-3.5,3.5,0,3.0); s.roof_shed_u(-5.9,-4.2,-3.5,3.5,2.6,3.4)  # rear shed (west, -u)
    F=((4.2,-4.8),(4.2,4.8))  # east front gable
    s.win(F,0.5,1.7,0.4,3.0,'door')
    for t in (0.18,0.82): s.win(F,t,0.95,1.3,3.4)
    for t in (0.38,0.62): s.win(F,t,0.8,4.9,6.3)
    for t in (0.25,0.5,0.75):
        s.win(((-5.9,-4.8),(4.2,-4.8)),t,0.95,1.3,3.5); s.win(((-5.9,4.8),(4.2,4.8)),t,0.95,1.3,3.5)
    s.walls(2.6,4.0,-0.9,0.9,6.4,8.2)  # square belfry at front ridge
    s.pyramid(3.3,0,1.05,1.05,8.2,9.1)
    s.chimney(-4.6,0,6.2,8.3,0.75)
    s.band(-5.9,4.2,-4.8,4.8,0,0.45,mat='accent',off=0.06)
    s.steps(F,0.5,w=2.2,top=0.4,n=3); s.column(4.9,0,0.4,5.6,0.06)  # flagpole post
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 7.2m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF / embedded nomination photos")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
