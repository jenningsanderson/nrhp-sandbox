#!/usr/bin/env python3
"""Nelson, Perry, House (82002939), Co. Hwy. 22, West Concord.
Evidence: Italianate stone house: long rectangle with short south (front) wing, low hip roof/cornice extending east from wing to form porch (altered), random-range dressed ashlar with margin draft on west/south/east and rock-faced north, 6-over-6 sash in rectangular openings with heavy lintels and shutters, long wood/stone wing north; photos show two-story stone block, bracketed eaves, porch with balcony above.
MATCH: GERS 6d02ba47-5cf3-4fba-88cb-02b64d4414b3 v4 score 32.4 dist 7.6m area 305.9m2 margin 32.4; anchor=footprint ring vertex-mean, never NRHP point. Held: identity_held assumptive nearest (score<34, dist 7.6m); awaiting judge.
Frame: u at 0deg from east. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="82002939"; NAME="Nelson, Perry, House"; GERS="6d02ba47-5cf3-4fba-88cb-02b64d4414b3"
ANG=0; EAVE=6.8; TOTAL=8.3
WALL=[0.72, 0.63, 0.5, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.25, 0.3, 0.28, 1]; TEXTURE="stone"
ANCHOR=(-92.80508433,44.13863700)
FOOTPRINTS=[{'gersId': '6d02ba47-5cf3-4fba-88cb-02b64d4414b3', 'version': 4, 'outline': [[-92.805073, 44.138754], [-92.805073, 44.138627], [-92.805204, 44.138627], [-92.805204, 44.13853], [-92.804976, 44.13853], [-92.804976, 44.138754], [-92.805073, 44.138754]]}]
PTS_UV=[(0.91, 12.93), (0.91, -1.11), (-9.56, -1.11), (-9.56, -11.83), (8.65, -11.83), (8.65, 12.93)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000002079e750863357c03718eab0c21146402079e750863357c0daab8f87be114640f0a65b76883357c0daab8f87be114640f0a65b76883357c0e8c1dd59bb11464027840eba843357c0e8c1dd59bb11464027840eba843357c03718eab0c21146402079e750863357c03718eab0c2114640",-92.80508433,44.13863700)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-9.6,8.7,-11.8,12.9,0,EAVE); s.roof_hip(-9.6,8.7,-11.8,12.9,EAVE,TOTAL,6,over=.65)
    # Stage 2: openings/features
    F=((-9.6,-11.8),(8.7,-11.8)); E=((8.7,-11.8),(8.7,12.9)); W=((-9.6,12.9),(-9.6,-11.8)); B=((8.7,12.9),(-9.6,12.9))
    for t in (.12,.3,.68,.86):
        s.win(F,t,1.05,1.15,3.35); s.win(F,t,1.05,4.25,6.25)
    s.win(F,.5,1.25,.25,3.0,'door'); s.win(F,.5,1.1,4.25,6.25,'door')
    for t in (.15,.35,.55,.75,.9):
        s.win(E,t,1.0,1.15,3.3); s.win(E,t,1.0,4.25,6.2)
        s.win(W,t,1.0,1.15,3.3); s.win(W,t,1.0,4.25,6.2)
    for t in (.25,.5,.75): s.win(B,t,1.0,1.2,3.3); s.win(B,t,1.0,4.25,6.2)
    # Stage 3: materials/refinement
    s.box(-1.5,6.5,-13.6,-11.8,3.35,3.62,mat='trim')
    for u in (-1.2,1.5,4.2,6.2): s.column(u,-13.35,0,3.35,.13)
    s.rail(((-1.5,-13.6),(6.5,-13.6)),3.62,4.5,n=13)
    s.brackets(F,6.75,n=14); s.band(-9.6,8.7,-11.8,12.9,6.45,6.8,mat='trim',off=.09)
    s.chimney(-5,6,7.4,9.2,.8); s.chimney(4,-5,7.4,9.2,.8)
    s.steps(F,.5,w=2.0,top=.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 8.3m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF / substitute evidence noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
