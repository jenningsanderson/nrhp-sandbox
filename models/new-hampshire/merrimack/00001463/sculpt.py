#!/usr/bin/env python3
"""Durgin, Gershom, House (00001463), 391 Franklin Hwy., Andover.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
c.1815 Cape, 1.5-story frame clapboard rectangular plan, granite foundation, standing-seam metal gable roof, two interior brick chimneys on ridge, five bays by two, south center entry six-panel door with four-pane transom, flat casings/cornerboards, close eaves, 9/6 first-story and 6/6 second-story sash, one-bay enclosed gabled entry pavilion centrally on east elevation; barn behind NE corner (separate footprint, not modelled). Photo viewed (south front, metal roof, two chimneys).
MATCH: REASSIGNED within top pair: chosen 80464e2c 109.8m2 11.7x9.4m dist9.7m as house (five-bay Cape plan); REJECTED top ed20471f 78.9m2 8.7x9.1m dist9.3m NE of house as the 2.5-story barn described behind NE corner. identity_held: assumptive nearest-pair convergence, scores 30.3 vs 30.7.
Anchor = footprint ring vertex-mean (-71.7703198,43.4430621), never NRHP point [-71.77013132199994, 43.44301524900004].
Frame: u at -4.4deg, dimensions explicit in build(). No procedural generator."""
import math, sys
from pathlib import Path
REF="00001463"; NAME="Durgin, Gershom, House"; GERS="80464e2c-7296-4da8-b5d1-990430cf4b1a"
ANG=-4.4; EAVE=3.0; TOTAL=5.6
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.45, 0.47, 0.48, 1]; ACCENT=[0.5, 0.28, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-71.7703198,43.4430621)
FOOTPRINTS=[
 {'gersId': '80464e2c-7296-4da8-b5d1-990430cf4b1a', 'version': 1, 'outline': [[-71.7703968, 43.4430238], [-71.7702519, 43.4430156], [-71.7702428, 43.4431003], [-71.7703877, 43.4431085], [-71.7703968, 43.4430238]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005b3c612e4ef151c0c12cfe00b5b84540a40ba0ce4bf151c015cf34bcb4b84540b0fe74a84bf151c084acb882b7b84540672f36084ef151c0310a82c7b7b845405b3c612e4ef151c0c12cfe00b5b84540",-71.7703198,43.4430621)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-5.85,5.85,-4.7,4.7,0,3.0)
    s.roof_gable(-5.85,5.85,-4.7,4.7,3.0,5.6,axis='u',over=0.25)
    s.walls(5.85,6.9,-1.0,1.0,0,2.6)  # east entry pavilion (slight footprint overhang, documented feature)
    s.roof_gable(5.85,6.9,-1.0,1.0,2.6,3.5,axis='u',over=0.15)

    F=((-5.85,-4.7),(5.85,-4.7)); Bk=((5.85,4.7),(-5.85,4.7))
    for t in (0.12,0.31,0.69,0.88): s.win(F,t,0.85,1.0,2.55)
    s.win(F,0.5,1.05,0.1,2.45,'door')
    for t in (0.12,0.31,0.5,0.69,0.88): s.win(Bk,t,0.8,1.0,2.5)
    for seg in (((-5.85,4.7),(-5.85,-4.7)),((5.85,-4.7),(5.85,4.7))):
        for t in (0.28,0.72): s.win(seg,t,0.8,1.0,2.5)
        s.win(seg,0.5,0.7,3.7,4.8)
    s.win(((6.9,-1.0),(6.9,1.0)),0.5,0.95,0.1,2.3,'door')

    s.chimney(-3.2,0,4.6,6.3,w=0.8,mat='accent'); s.chimney(3.2,0,4.6,6.3,w=0.8,mat='accent')
    s.band(-5.85,5.85,-4.7,4.7,0,0.5,mat='trim',off=0.05)  # granite foundation
    s.box(-0.75,0.75,-4.95,-4.7,2.45,2.7,mat='trim')  # transom head
    s.steps(F,0.5,w=1.6,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.0m/ridge 5.6m from 1.5-story Cape form and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
