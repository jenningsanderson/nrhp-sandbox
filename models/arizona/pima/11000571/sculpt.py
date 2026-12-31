#!/usr/bin/env python3
"""Hall, Arthur C. and Helen Neel, House (11000571), 4875 N. Campbell Ave., Tucson.
Evidence: 1941 Joesler Spanish Colonial Revival, plastered mud adobe, Mission-tile cross-gabled roof, east wing Contemporary shed/monitor, prominent brick-capped chimney + weathervane, steel casements. Section 7 read.
MATCH: identity_held: nearest 32.3m score7.7 area630m2; size/form converge, NRHP point offset from footprint, no nearer candidate. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 24m at -26.1deg, v depth 14m, front facade at +v (unless body notes otherwise).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="11000571"; NAME="Hall, Arthur C. and Helen Neel, House"; GERS="f1c14259-db77-41c5-af74-43c02f4e42dc"
ANG=-26.1; EAVE=3.6; TOTAL=6.0; W=24; D=14
WALL=[0.88, 0.82, 0.72, 1]; ROOF=[0.62, 0.3, 0.2, 1]; ACCENT=[0.12, 0.15, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-110.94194102,32.29751864)
FOOTPRINTS=[{'gersId': 'f1c14259-db77-41c5-af74-43c02f4e42dc', 'version': 2, 'outline': [[-110.9419783, 32.2976131], [-110.9420827, 32.2976106], [-110.9420794, 32.2975109], [-110.9420414, 32.2975118], [-110.9420392, 32.2974447], [-110.9419658, 32.2974464], [-110.9419634, 32.2973731], [-110.9417284, 32.2973787], [-110.9417332, 32.2975247], [-110.9418315, 32.2975224], [-110.941834, 32.2975981], [-110.9419777, 32.2975947], [-110.9419783, 32.2976131]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000ab025a5f49bc5bc03baea12f1826404027a83c154bbc5bc0b2f8a81a182640400f4f65074bbc5bc00dda50d614264040981e03684abc5bc04996dddd1426404033e3c85e4abc5bc02c6ffdaa12264040d53cec2a49bc5bc00e2840b912264040db41db2049bc5bc0e69a5d5210264040b9ed314745bc5bc07583578110264040ade3535b45bc5bc04820144a15264040eeb5a0f746bc5bc0e9e9c83615264040b2101d0247bc5bc0066dcdb117264040ecc3d55c49bc5bc041fb479517264040ab025a5f49bc5bc03baea12f18264040",-110.94194102,32.29751864)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)

    # shrunk 30x16 -> 20x11 main + east shed/monitor wing; identity still unconfirmed (see README)
    s.walls(-12,4,-5.5,5.5,0,3.6)
    s.walls(4,12,-6,3,0,3.2)
    s.roof_gable(-12,4,-5.5,5.5,3.6,6.0,axis='u',over=0.5)
    s.roof_gable(4,12,-6,3,3.2,5.0,axis='v',over=0.4)
    s.roof_shed_v(4,12,-6,3,4.6,3.4,over=0.3)  # monitor/shed slope over east wing
    for t in (0.16,0.38,0.66,0.88):
        s.win(((-12,5.5),(4,5.5)),t,1.4,1.0,2.8); s.win(((4,-5.5),(-12,-5.5)),t,1.3,1.1,2.7)
    # monitor clerestory glass band on east wing
    s.win(((4,3),(12,3)),0.5,6.4,2.55,3.15)
    s.win(((4,-6),(12,-6)),0.4,1.5,1.0,2.7); s.win(((12,-6),(12,3)),0.5,1.5,1.0,2.7)
    s.win(((-12,5.5),(4,5.5)),0.52,1.3,0.15,2.8,'door')
    s.chimney(-5,5.9,0,6.7,1.35,mat='wall')
    s.box(-5.85,-4.15,5.35,6.45,5.9,6.25,mat='roof')  # brick cap band
    s.column(-5,5.9,6.7,7.7,0.05,mat='accent'); s.box(-5.7,-4.3,5.83,5.97,7.35,7.52,mat='accent')
    s.cone(-4.15,5.9,0.22,7.35,7.52,mat='accent',seg=8)  # weathervane arrow head
    s.band(-12,4,-5.5,5.5,3.25,3.6,mat='trim',off=0.06)
    s.steps(((-12,5.5),(4,5.5)),0.52,w=2.0,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.0m from nomination form, documented dimensions and photo proportion; flat roofs pale behind parapets where applicable.",photo_credit="NRHP nomination text/photos or substitute cited in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
