#!/usr/bin/env python3
"""Beede Farm (12000502), 178 Mill Bridge Rd., Sandwich.
Evidence: text+embedded photos (Photos PDF not digitized). House ca1830: 1.5-story side-gable 5x2-bay main house facing south, stone/split-granite foundation, centered brick ridge chimney, single rear gable dormer, 9/6 sash louvered blinds, center entry plain pilasters 5-light transom, windows close to eave; later 1.5-story side-gable west wing recessed lower roofline, 3-window groups + entry; 1-story side-gable 2-bay garage west; 2006 1-story rear addition north of wing. Barn ca1810-20: front-gable bank barn behind/north of house facing south, 4 bays, clapboard facade/east, off-center-east wagon entrance both gable ends with multi-pane transom, man doors at facade corners, 9-pane 1st + 6/6 upper/peak windows, east 9-pane stall windows, west blank + 1-story shed addition. Both footprints polygon-overlap 1.00 in NRHP polygon (point 102-118m away is polygon centroid). Embedded photo 25 viewed: white house+barn, dark roofs/shutters.
MATCH confident: 55b7fa19-9bce-4bf2-84c6-e54355691f3e v1 score 30.0 dist 117.7m area 388.3m2 name=None evidence=['polygon-overlap 1.00']; dc5b1dec-caaa-4936-9973-849ea4b7145b v2 score 30.0 dist 101.8m area 233.3m2 name=None evidence=['polygon-overlap 1.00']. Overture 2026-12-16.0. Anchor = primary footprint ring vertex-mean, never NRHP point [-71.47979726968927, 43.793998177627216].
Frame: u at 5deg from east, v 90deg CCW; explicit dimensions in build(), no generator."""
import math, sys
from pathlib import Path
REF="12000502"; NAME="Beede Farm"; GERS="55b7fa19-9bce-4bf2-84c6-e54355691f3e"
ANG=5; EAVE=3.4; TOTAL=6.2
WALL=[0.93, 0.91, 0.85, 1]; ROOF=[0.32, 0.31, 0.32, 1]; ACCENT=[0.18, 0.2, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-71.47940066999999, 43.79287393)
FOOTPRINTS=[{'gersId': '55b7fa19-9bce-4bf2-84c6-e54355691f3e', 'version': 1, 'outline': [[-71.4791413, 43.7928085], [-71.4791595, 43.7928879], [-71.4793546, 43.7928647], [-71.4793788, 43.7929706], [-71.4794877, 43.7929576], [-71.4794782, 43.7929159], [-71.4795588, 43.7929063], [-71.4795398, 43.7928232], [-71.4794609, 43.7928325], [-71.4794471, 43.7927721], [-71.4791413, 43.7928085]]}, {'gersId': 'dc5b1dec-caaa-4936-9973-849ea4b7145b', 'version': 2, 'outline': [[-71.4791729, 43.7929948], [-71.4791907, 43.7931437], [-71.4793655, 43.7931328], [-71.4793477, 43.7929839], [-71.4791729, 43.7929948]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b0000006d6a4540aade51c0d3beb9bf7ae5454055849b8caade51c072f2c7597de54540fa8beabeadde51c091532a977ce5454054196b24aede51c041d8840f80e5454065952dedafde51c0ad8e77a27fe54540470955c5afde51c03c7da9447ee5454094a06417b1de51c06ca521f47de545405888b3c7b0de51c04ac1093b7be545407d4dc57cafde51c05c5a0d897be545405faae342afde51c03357618e79e545406d6a4540aade51c0d3beb9bf7ae54540",-71.47940066999999,43.79287393)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(4.0,19.5,-9.5,-1.5,0,3.4)  # main house, south facade v=-9.5
    s.roof_gable(4.0,19.5,-9.5,-1.5,3.4,6.2,axis='u',over=0.35)
    s.walls(-5.0,4.0,-4.5,3.0,0,3.0)  # west wing, recessed
    s.roof_gable(-5.0,4.0,-4.5,3.0,3.0,5.4,axis='u',over=0.3)
    s.walls(-12.0,-5.0,-4.5,4.5,0,2.8)  # garage
    s.roof_gable(-12.0,-5.0,-4.5,4.5,2.8,5.0,axis='u',over=0.3)
    s.walls(-5.5,2.5,3.0,10.0,0,2.9)  # 2006 rear addition
    s.roof_gable(-5.5,2.5,3.0,10.0,2.9,4.8,axis='u',over=0.25)
    s.walls(5.3,19.4,11.7,28.3,0,4.6)  # barn, gable front south v=11.7
    s.roof_gable(5.3,19.4,11.7,28.3,4.6,7.8,axis='v',over=0.35)

    F=((4.0,-9.5),(19.5,-9.5))
    for t in (0.12,0.3,0.7,0.88): s.win(F,t,0.9,1.2,2.9)
    s.win(F,0.5,1.1,0.5,2.9,'door')
    for seg in (((19.5,-1.5),(19.5,-9.5)),((4.0,-9.5),(4.0,-1.5))):
        s.win(seg,0.5,0.85,1.2,2.8); s.win(seg,0.5,0.7,4.0,5.2)
    WF=((-5.0,-4.5),(4.0,-4.5))
    for t in (0.18,0.3,0.42,0.68,0.8,0.9): s.win(WF,t,0.8,1.1,2.6)
    s.win(WF,0.55,1.05,0.4,2.7,'door')
    GF=((-12.0,-4.5),(-5.0,-4.5))
    for t in (0.28,0.72): s.win(GF,t,2.2,0.3,2.5,'door')
    BF=((5.3,11.7),(19.4,11.7))  # barn south gable
    s.win(BF,0.62,3.4,0.5,3.9,'door')  # wagon entrance off-center east
    s.win(BF,0.62,3.0,4.0,4.7)  # transom
    for t in (0.08,0.92): s.win(BF,t,0.95,0.5,2.7,'door')
    for t in (0.25,0.88): s.win(BF,t,0.85,1.4,2.8)
    for t in (0.38,0.62): s.win(BF,t,0.8,5.0,6.3)
    s.win(BF,0.5,0.7,6.7,7.5)
    E=((19.4,11.7),(19.4,28.3))
    for t in (0.18,0.42,0.66,0.88): s.win(E,t,0.8,1.6,2.7)
    Bk=((19.4,28.3),(5.3,28.3))
    s.win(Bk,0.38,3.4,0.5,3.9,'door')
    for t in (0.15,0.7,0.88): s.win(Bk,t,0.85,1.4,2.8)

    s.chimney(11.7,-5.5,5.2,7.3,1.0,mat='accent')  # centered ridge chimney
    s.dormer(11.7,-2.6,'N',3.9,w=1.4,h=1.4,depth=2.0)  # rear dormer
    s.walls(3.6,5.0,14.0,26.0,0,2.6)  # barn west shed addition
    s.roof_shed_u(3.6,5.0,14.0,26.0,2.5,3.1,over=0.15)
    for t in (0.25,0.55,0.85): s.win(((3.6,26.0),(3.6,14.0)),t,0.75,1.1,2.2)
    s.band(4.0,19.5,-9.5,-1.5,0,0.55,mat='accent',off=0.06)
    s.steps(((4.0,-9.5),(19.5,-9.5)),0.5,w=1.7,top=0.5,n=2)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"House eave 3.4m/total 6.2m 1.5-story cape form; barn eave 4.6m/ridge 7.8m.",photo_credit="NRHP nomination (see README evidence)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
