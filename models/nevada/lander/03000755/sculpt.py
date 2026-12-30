#!/usr/bin/env python3
"""St. George's Episcopal Church (03000755), 156 Main St., Austin.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1877-78 NE-facing Gothic Revival tan-brick church, one-story nave, metal front-gable roof flared eaves, two-story bell tower east front corner with buttresses, paired 2/2 lancet windows quatrefoil recesses, louvered belfry, bracketed cornice dogtooth band, spire cross finial flared base gabled trefoil vents, centered double-leaf entry gabled stoop, bricked lancet above, side 4/4 lancet windows buttresses belt courses, rear flue. Photos 1-3 viewed.
MATCH: score 58.1 name-sim0.96 dist5.9m margin38.4; 8.0x17.8m nave+tower rectangle. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 8.0m at -49.8deg, v depth 17.8m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="03000755"; NAME="St. George's Episcopal Church"; GERS="4f56fff0-6cd5-43b6-9a68-ba7c50ad949b"
ANG=-49.8; EAVE=5.0; TOTAL=13.0; W=8.0; D=17.8
WALL=[0.68, 0.5, 0.36, 1]; ROOF=[0.32, 0.32, 0.35, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-117.069709675,39.490896774999996)
FOOTPRINTS=[
 {'gersId': '4f56fff0-6cd5-43b6-9a68-ba7c50ad949b', 'version': 1, 'outline': [[-117.069661, 39.490976], [-117.0698188, 39.4908723], [-117.0697584, 39.4908175], [-117.0696005, 39.4909213], [-117.069661, 39.490976]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a033695375445dc07a8f334dd8be434057a945e977445dc093814de7d4be4340c3a7efeb76445dc0f9669b1bd3be434042d2a75574445dc074345882d6be4340a033695375445dc07a8f334dd8be4340",-117.069709675,39.490896774999996)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,9.2,axis='v',over=0.45)
    s.walls(W2-3.2,W2+0.4,D2-3.2,D2+0.4,0,7.6)  # east front corner tower
    # Stage 2: openings/features
    s.win(F,0.38,1.5,0.25,3.2,'gothic')
    for t in (0.16,0.38,0.6,0.82):
        s.win(Lf,t,0.85,1.7,4.4,'gothic'); s.win(Rt,t,0.85,1.7,4.4,'gothic')
    s.win(F,0.38,0.8,5.6,7.0,'gothic')  # bricked gable lancet (panel)
    s.win(Bk,0.5,0.8,5.6,7.0,'gothic')
    # Stage 3: materials/refinement
    for seg in [((W2-3.2,D2+0.4),(W2+0.4,D2+0.4)),((W2+0.4,D2+0.4),(W2+0.4,D2-3.2))]:
        s.win(seg,0.5,1.15,1.6,4.3,'gothic'); s.win(seg,0.5,1.0,5.2,7.1,'gothic')
    s.pyramid(W2-1.4,D2-1.4,2.15,2.15,7.6,12.6)
    s.box(W2-1.48,W2-1.32,D2-1.48,D2-1.32,12.6,13.5,mat='trim'); s.box(W2-1.72,W2-1.08,D2-1.48,D2-1.32,13.05,13.2,mat='trim')  # cross
    s.roof_gable(-1.7,0.7,D2,D2+1.5,3.55,4.6,axis='v',over=0.18)  # entry stoop gable
    s.column(-1.45,D2+1.3,0.4,3.55,0.09); s.column(0.45,D2+1.3,0.4,3.55,0.09)
    s.band(-W2,W2,-D2,D2,4.72,5.0,mat='trim',off=0.08)
    s.band(W2-3.2,W2+0.4,D2-3.2,D2+0.4,7.25,7.6,mat='trim',off=0.1)
    for v in (-6,-2,2,6):
        s.box(-W2-0.32,-W2,v-0.3,v+0.3,0,3.4,mat='wall'); s.box(W2,W2+0.32,v-0.3,v+0.3,0,3.4,mat='wall')  # buttresses
    s.chimney(-2.6,-D2+0.9,7.8,9.8,0.6)
    s.steps(F,0.38,w=2.0,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.0m/total 13.0m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
