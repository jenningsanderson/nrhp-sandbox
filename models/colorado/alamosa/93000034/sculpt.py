#!/usr/bin/env python3
"""Denver and Rio Grande Railroad Depot (93000034), 610 State St., Alamosa.
Evidence (text+photos): Two-story L-plan depot 1908 south +1930 west sections, 1-story freight extension east, buff face brick tiled hipped roofs, wooden canopies both facades posts, main entrance east. Photo 1 viewed: long depot hip roof canopy.
MATCH: dist2.9m score37.1 named Welcome Center; chosen GERS 438b5bbf-325a-461d-ba14-918fa717c87f v3 score37.1 dist2.9m area737.5m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 34.6m at 180.0deg, v depth 21.3m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='93000034'; NAME='Denver and Rio Grande Railroad Depot'; GERS='438b5bbf-325a-461d-ba14-918fa717c87f'
ANG=180.0; EAVE=7.2; TOTAL=9.2; W=34.6; D=21.3
WALL=[0.78, 0.68, 0.55, 1]; ROOF=[0.62, 0.36, 0.28, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='buff brick'
ANCHOR=(-105.86505833000001, 37.466745079999995)
FOOTPRINTS=[{"gersId":'438b5bbf-325a-461d-ba14-918fa717c87f',"version":3,"outline":[[-105.8651509, 37.4667683], [-105.8651458, 37.4669039], [-105.8652733, 37.4669052], [-105.8652735, 37.4666418], [-105.8650622, 37.466643], [-105.8650647, 37.4666552], [-105.8647394, 37.4666568], [-105.8647389, 37.4667538], [-105.8650671, 37.4667538], [-105.8650675, 37.466769], [-105.8651509, 37.4667683]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b000000b866e1a15e775ac09ea74b10bfbb424064517d8c5e775ac0fb6fca81c3bb4240876643a360775ac08a2ab28cc3bb42401c261aa460775ac029f922ebbabb42405f80d82d5d775ac023f433f5babb424024db54385d775ac011418b5bbbbb424003a4ece357775ac05f3af768bbbb42400fc5d3e157775ac05124a996bebb42401ed665425d775ac05124a996bebb4240475513445d775ac0b0e42a16bfbb4240b866e1a15e775ac09ea74b10bfbb4240',-105.86505833000001,37.466745079999995)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,9.2,6.8,over=0.45)
    # Stage 2: openings/features
    s.win(F,0.12,1.05,0.9,3.15,"rect")
    s.win(F,0.247,1.05,0.9,3.15,"rect")
    s.win(F,0.373,1.05,0.9,3.15,"rect")
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(F,0.627,1.05,0.9,3.15,"rect")
    s.win(F,0.753,1.05,0.9,3.15,"rect")
    s.win(F,0.88,1.05,0.9,3.15,"rect")
    s.win(Bk,0.12,1.05,0.9,3.15,"rect")
    s.win(Bk,0.272,1.05,0.9,3.15,"rect")
    s.win(Bk,0.424,1.05,0.9,3.15,"rect")
    s.win(Bk,0.576,1.05,0.9,3.15,"rect")
    s.win(Bk,0.728,1.05,0.9,3.15,"rect")
    s.win(Bk,0.88,1.05,0.9,3.15,"rect")
    s.win(Lf,0.18,1.0,0.9,3.15,"rect"); s.win(Rt,0.18,1.0,0.9,3.15,"rect")
    s.win(Lf,0.308,1.0,0.9,3.15,"rect"); s.win(Rt,0.308,1.0,0.9,3.15,"rect")
    s.win(Lf,0.436,1.0,0.9,3.15,"rect"); s.win(Rt,0.436,1.0,0.9,3.15,"rect")
    s.win(Lf,0.564,1.0,0.9,3.15,"rect"); s.win(Rt,0.564,1.0,0.9,3.15,"rect")
    s.win(Lf,0.692,1.0,0.9,3.15,"rect"); s.win(Rt,0.692,1.0,0.9,3.15,"rect")
    s.win(Lf,0.82,1.0,0.9,3.15,"rect"); s.win(Rt,0.82,1.0,0.9,3.15,"rect")
    s.win(F,0.12,1.05,4.6,6.75,"rect")
    s.win(F,0.247,1.05,4.6,6.75,"rect")
    s.win(F,0.373,1.05,4.6,6.75,"rect")
    s.win(F,0.5,1.05,4.6,6.75,"rect")
    s.win(F,0.627,1.05,4.6,6.75,"rect")
    s.win(F,0.753,1.05,4.6,6.75,"rect")
    s.win(F,0.88,1.05,4.6,6.75,"rect")
    s.win(Bk,0.12,1.05,4.6,6.75,"rect")
    s.win(Bk,0.272,1.05,4.6,6.75,"rect")
    s.win(Bk,0.424,1.05,4.6,6.75,"rect")
    s.win(Bk,0.576,1.05,4.6,6.75,"rect")
    s.win(Bk,0.728,1.05,4.6,6.75,"rect")
    s.win(Bk,0.88,1.05,4.6,6.75,"rect")
    s.win(Lf,0.18,1.0,4.6,6.75,"rect"); s.win(Rt,0.18,1.0,4.6,6.75,"rect")
    s.win(Lf,0.308,1.0,4.6,6.75,"rect"); s.win(Rt,0.308,1.0,4.6,6.75,"rect")
    s.win(Lf,0.436,1.0,4.6,6.75,"rect"); s.win(Rt,0.436,1.0,4.6,6.75,"rect")
    s.win(Lf,0.564,1.0,4.6,6.75,"rect"); s.win(Rt,0.564,1.0,4.6,6.75,"rect")
    s.win(Lf,0.692,1.0,4.6,6.75,"rect"); s.win(Rt,0.692,1.0,4.6,6.75,"rect")
    s.win(Lf,0.82,1.0,4.6,6.75,"rect"); s.win(Rt,0.82,1.0,4.6,6.75,"rect")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.42,3.65,mat="trim",off=0.06)
    s.prism([(-7.0,D2),(7.0,D2),(7.0,D2+1.9),(-7.0,D2+1.9)],3.05,3.25,mat="roof",cap="roof")  # porch/canopy roof
    s.prism([(-7.0,D2),(7.0,D2),(7.0,D2+1.9),(-7.0,D2+1.9)],0.28,0.48,mat="trim",cap="trim")  # porch deck
    s.column(-7.0,D2+1.65,0.48,3.05,0.12)
    s.column(-3.5,D2+1.65,0.48,3.05,0.12)
    s.column(0.0,D2+1.65,0.48,3.05,0.12)
    s.column(3.5,D2+1.65,0.48,3.05,0.12)
    s.column(7.0,D2+1.65,0.48,3.05,0.12)
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 9.2m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
