#!/usr/bin/env python3
"""St. Paul's Episcopal Church and Lodge (226 W. Main St., Vernal).
Evidence: St. Paul's Episcopal Church (1901) and Lodge: church is rectangular Gothic Revival, steeply pitched gable roof, brick walls, sandstone sills/foundation/water table, large pointed-arch stained-glass window centered in south gable facing Main St flanked by two brick buttresses, five buttresses along each side, rear wall wood-shingle siding, small concrete-block rear addition. Two-story brick Craftsman Lodge next door is a separate contributing building, NOT modelled (flagged complex).
MATCH: Score 38.4, 1.6 m, 265 m2, 11.1x24.4 m long N-S church; 359 m2 footprint west rejected as Lodge/neighbour. Church only modelled.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow documented bay rhythm;
gaps/inference labelled in Evidence.
Stage 5 fix round (judge HELD): see README stage-5 note."""
import math, sys
from pathlib import Path
REF="85000049"; NAME="St. Paul's Episcopal Church and Lodge"; GERS="e8c6ef31-f00c-44e0-8eb4-83888db3e941"
ANG=0; EAVE=5.6; TOTAL=11.0
WALL=[0.58, 0.36, 0.28, 1]; ROOF=[0.3, 0.26, 0.24, 1]; ACCENT=[0.45, 0.55, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-109.533039175, 40.45593295)
FOOTPRINTS=[
 {'gersId': 'e8c6ef31-f00c-44e0-8eb4-83888db3e941', 'version': 1, 'outline': [[-109.5329755, 40.4560422], [-109.533104, 40.4560422], [-109.533104, 40.4558255], [-109.5329732, 40.4558219], [-109.5329755, 40.4560422]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006f8445451c625bc0464c3f975f3a444079573d601e625bc0464c3f975f3a444079573d601e625bc068976f7d583a44403fe99f3b1c625bc079a63c5f583a44406f8445451c625bc0464c3f975f3a4440",-109.533039175,40.45593295)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-5.4909,5.5883,-12.2755,12.0765,0,0.7,mat='trim')  # sandstone foundation
    s.walls(-5.1909,5.2883,-11.9755,11.7765,0.7,5.6)
    s.roof_gable(-5.1909,5.2883,-11.9755,11.7765,5.6,11.0,axis='v',over=0.45)  # steep gable, ridge N-S
    s.walls(-3.9909,4.0883,11.7765,13.6765,0.7,3.2,mat='trim'); s.box(-3.9909,4.0883,11.7765,13.6765,3.2,3.45,mat='roof')  # rear concrete-block addition
    W((5.2883,-11.9755),(-5.1909,-11.9755),[0.5],3.05,1.35,7.65,'gothic')  # great south stained-glass window, centred/enlarged
    W((5.2883,-11.9755),(5.2883,11.7765),[0.2,0.39,0.58,0.77],1.12,1.65,4.85,'gothic')  # east windows between buttresses
    W((-5.1909,11.7765),(-5.1909,-11.9755),[0.23,0.42,0.61,0.8],1.12,1.65,4.85,'gothic')  # west windows between buttresses
    W((5.2883,-11.9755),(-5.1909,-11.9755),[0.82],1.1,0.7,3.0,'door')
    for v in (-9.5,-5.0,-0.5,4.0,8.5): s.box(5.0,5.95,v-0.48,v+0.48,0.7,2.6,mat='wall'); s.box(5.05,5.78,v-0.4,v+0.4,2.6,4.9,mat='wall'); s.box(-5.85,-4.9,v-0.48,v+0.48,0.7,2.6,mat='wall'); s.box(-5.78,-5.05,v-0.4,v+0.4,2.6,4.9,mat='wall')  # five stepped buttresses each side
    s.box(-3.55,-2.45,-12.45,-11.55,0.7,3.0,mat='wall'); s.box(-3.4,-2.6,-12.35,-11.65,3.0,5.6,mat='wall'); s.box(2.45,3.55,-12.45,-11.55,0.7,3.0,mat='wall'); s.box(2.6,3.4,-12.35,-11.65,3.0,5.6,mat='wall')  # stepped front buttresses flanking window
    s.box(-0.09,0.09,-12.1755,-11.9755,10.9,12.0,mat='trim'); s.box(-0.45,0.45,-12.1755,-11.9755,11.45,11.65,mat='trim')  # gable cross
    s.band(-5.1909,5.2883,-11.9755,11.7765,0.95,1.25,mat='trim',off=0.08)  # water table
    s.walls(-5.1909,5.2883,11.45,11.85,3.2,5.6,mat='roof')  # rear wood-shingle gable wall band
    s.band(-5.1909,5.2883,-11.9755,11.7765,4.95,5.22,mat='trim',off=0.08)  # sandstone sill/eave course
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6/ridge 11.0 m steep Gothic photo proportion; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
