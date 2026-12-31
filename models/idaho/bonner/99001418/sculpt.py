#!/usr/bin/env python3
"""Lamb Creek School (99001418), 28769 North Highway 57, Priest River, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-2).
Single-story gable-front peeled-log CCC school on concrete foundation, hand-planed logs without chinking, standing-seam metal roof, shingled front gable with exposed log rafters, front door flanked by wood sash windows, north side single sliding sash, south bank of five 1/1 sash, small 12ft rear addition in half-log siding linked by covered walkway to shed; converted to Priest Lake Library. Photos: west front, NW, north, SW.
MATCH: Nearest candidate 15.2m named 'Priest Lake Public Library' (the school's documented later use), area 361m2 merged with rear addition/shed; historic log school modelled at documented scale inset at west end, addition/shed demoted. Merged-footprint flag. Rejected blocks 425m+ away.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 37deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="99001418"; NAME='Lamb Creek School'; GERS="6e6d627e-abd1-4169-81ce-fa4bce2cc656"
ANG=37; EAVE=3.1; TOTAL=5.2
x0,x1,y0,y1=(-9, 3, -6, 6)
WALL=[0.42, 0.31, 0.21, 1]; ROOF=[0.6, 0.61, 0.62, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="log"
ANCHOR=(-116.93881684166666,48.52617273333333)
FOOTPRINTS=[
 {'gersId': '6e6d627e-abd1-4169-81ce-fa4bce2cc656', 'version': 2, 'outline': [[-116.9389328, 48.5261303], [-116.9388616, 48.5260679], [-116.9387426, 48.5261274], [-116.9387042, 48.5260938], [-116.9386685, 48.5261117], [-116.9387119, 48.5261497], [-116.9386779, 48.5261667], [-116.9388908, 48.5263532], [-116.939021, 48.526288], [-116.9389068, 48.5261879], [-116.9388582, 48.5262123], [-116.9388258, 48.5261839], [-116.9389328, 48.5261303]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000012499979173c5dc0a3f7d73c5843484018def64e163c5dc0dafc6431564348402b97d75b143c5dc0c7438424584348408be7c7ba133c5dc06ed0a80a5743484044520b25133c5dc080c5d0a0574348406db713db133c5dc06d2695df58434840977e784c133c5dc0435f306e59434840fa2070c9163c5dc08e12aa8a5f434840765089eb183c5dc07d23ba675d4348407dff8b0c173c5dc0840607205a4348403625b440163c5dc060a0b5ec5a43484007e9ceb8153c5dc0431779fe5943484012499979173c5dc0a3f7d73c58434840",-116.93881684166666,48.52617273333333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(-3.5,0))
    # gable-front log school at documented scale (roof no longer overscaled)
    s.walls(-9,2,-4.2,4.2,0,3.0)
    s.roof_gable(-9,2,-4.2,4.2,3.0,4.9,axis='u',over=0.4,gable='trim')  # shingled front gable
    s.brackets(((-9.35,-4.2),(-9.35,4.2)),3.05,n=7)  # exposed rafter ends
    s.B.c=tuple(T(3.8,0)); s.walls(2,5.5,-3.2,3.2,0,2.6,mat='trim'); s.roof_gable(2,5.5,-3.2,3.2,2.6,3.9,axis='u',over=0.3)  # rear half-log addition
    s.box(5.5,7.6,-1.1,1.1,2.35,2.55,mat='roof')  # covered walkway, seated on posts
    for u in (5.7,7.4):
     for v in (-0.95,0.95): s.column(u,v,0,2.38,0.09,mat='wall')
    s.B.c=tuple(T(8.6,0)); s.walls(7.6,9.6,-1.8,1.8,0,2.3,mat='trim'); s.roof_gable(7.6,9.6,-1.8,1.8,2.3,3.2,axis='u',over=0.25)  # shed
    s.B.c=tuple(T(-3.5,0))
    G=((-9,4.2),(-9,-4.2))
    s.win(G,0.5,1.2,0.15,2.5,'door')  # front door reads, flanked by sash
    for t in (0.18,0.82): s.win(G,t,1.1,1.0,2.5)
    s.win(G,0.5,0.7,3.35,4.25,'arch')  # gable vent seated in shingled gable
    for t in (0.14,0.32,0.5,0.68,0.86): s.win(((2,-4.2),(-9,-4.2)),t,1.15,1.0,2.5)  # south bank of five 1/1 sash
    s.win(((-9,4.2),(2,4.2)),0.45,1.15,1.05,2.45)  # north single sliding sash
    s.steps(G,0.5,2.0,0.35,2)
    s.band(-9,2,-4.2,4.2,0,0.45,mat='trim')  # concrete foundation
    s.chimney(-1,0,4.0,5.2,0.55,mat='trim')
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.1m/total 5.2m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
