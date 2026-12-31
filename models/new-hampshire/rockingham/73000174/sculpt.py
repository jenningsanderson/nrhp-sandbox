#!/usr/bin/env python3
"""Weare, Gov. Meshech, House (73000174), Exeter Rd. (NH 88), Hampton Falls.
Evidence: NPS Text Section 7 + Photos viewed. 1723 rectangular 2-story frame clapboard house, gable roof, two interior chimneys, 5 bays wide originally 2 deep, rear wall moved out 1957 doubling rear tier, present rear 2-story service wing 1924-25, center west front door segmental pediment, black shutters in photo, white walls.
MATCH confident: score37.4 dist2.6m area217.5m2, main 13.2m 5-bay front + rear wing in footprint; next candidate 25.8m roof fragment rejected.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -56.0deg.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="73000174"; NAME="Weare, Gov. Meshech, House"; GERS="ef1a87ce-f4a3-41fe-9009-d01890df1186"
ANG=-56.0; EAVE=5.8; TOTAL=8.8
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.34, 0.33, 0.32, 1]; ACCENT=[0.3, 0.28, 0.26, 1]; TEXTURE="clapboard"
ANCHOR=(-70.8659529,42.91743136)
FOOTPRINTS=[
 {'gersId': 'ef1a87ce-f4a3-41fe-9009-d01890df1186', 'version': 2, 'outline': [[-70.8658537, 42.9174658], [-70.8659772, 42.9174688], [-70.8660123, 42.9175073], [-70.8661539, 42.9174379], [-70.8660644, 42.9173398], [-70.865941, 42.9174002], [-70.8659599, 42.9174209], [-70.8658558, 42.9174184], [-70.8658556, 42.9174221], [-70.8658552, 42.9174324], [-70.8658537, 42.9174658]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000b827a3256ab751c06819f3846f7545403a45a22b6cb751c0d98c1d9e6f754540c29bdabe6cb751c0aeab13e1707545406273c4106fb751c0334ee89a6e754540b68e60996db751c0db28fc636b754540ffd0cc936bb751c0042ca85e6d7545406f8912e36bb751c05d154d0c6e7545405303722e6ab751c0d45f54f76d754540be439b2d6ab751c057105e166e75454094c4ed2b6ab751c03925c56c6e754540b827a3256ab751c06819f3846f754540",-70.8659529,42.91743136)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5: slim main depth 13.9->10.4m (5-by-2-bay, doubled rear tier)
    # inside the L footprint; lower connector to the rear service wing.
    s.walls(-9.75,3.4,-13.2,-2.8,0,EAVE)
    s.roof_gable(-9.75,3.4,-13.2,-2.8,EAVE,TOTAL,axis='u',over=0.35)
    s.walls(0.64,3.4,-2.8,-1.12,0,4.6)
    s.roof_shed_v(0.64,3.4,-2.8,-1.12,4.6,5.2,over=0.2)
    s.walls(0.64,5.0,-1.12,7.6,0,5.2)
    s.roof_gable(0.64,5.0,-1.12,7.6,5.2,7.4,axis='v',over=0.3)
    F=((-9.75,-13.2),(3.4,-13.2)); Bk=((5.0,7.6),(0.64,7.6)); Lf=((-9.75,-2.8),(-9.75,-13.2)); Rt=((3.4,-13.2),(3.4,-2.8))
    for t in (0.12,0.31,0.69,0.88):
        s.win(F,t,0.9,1.0,2.9); s.win(F,t,0.9,3.8,5.4)
    s.win(F,0.5,1.2,0.3,3.1,'door'); s.win(F,0.5,0.9,3.8,5.4)
    for t in (0.3,0.7):
        s.win(Bk,t,0.85,1.0,2.8); s.win(Bk,t,0.85,3.6,5.0)
        # symmetric side fenestration, both floors, both gable sides
        s.win(Lf,t,0.85,1.0,2.9); s.win(Lf,t,0.85,3.8,5.4)
        s.win(Rt,t,0.85,1.0,2.9); s.win(Rt,t,0.85,3.8,5.4)
    s.win(Lf,0.5,0.65,6.3,7.4); s.win(Rt,0.5,0.65,6.3,7.4)
    # white chimneys (trim), not dark accent
    s.chimney(-6.2,-8.0,7.4,9.9,w=0.95,mat='trim'); s.chimney(0.2,-8.0,7.4,9.9,w=0.95,mat='trim')
    s.band(-9.75,3.4,-13.2,-2.8,5.45,5.8,mat='trim',off=0.08)
    # segmental-pediment door surround replaces columned flat porch:
    # pilasters + stepped arc pediment over the centre door (u=-3.18)
    s.box(-4.05,-3.82,-13.38,-13.2,0.3,3.25,mat='trim'); s.box(-2.53,-2.3,-13.38,-13.2,0.3,3.25,mat='trim')
    s.box(-4.15,-2.2,-13.42,-13.2,3.25,3.45,mat='trim')
    s.box(-3.95,-2.4,-13.42,-13.2,3.45,3.62,mat='trim')
    s.box(-3.65,-2.7,-13.42,-13.2,3.62,3.78,mat='trim')
    # dark shutters on both floors
    for u in (-8.15,-5.65,-0.65,1.85):
        for h0,h1 in ((1.0,2.9),(3.8,5.4)):
            s.box(u-0.62,u-0.42,-13.34,-13.2,h0,h1,mat='accent'); s.box(u+0.42,u+0.62,-13.34,-13.2,h0,h1,mat='accent')
    s.steps(F,0.5,w=1.8,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.8/total 8.8m from 2-story form + photo proportion; Overture ML height 4.15m rejected as inconsistent.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
