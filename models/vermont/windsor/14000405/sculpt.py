#!/usr/bin/env python3
"""Parker, Aaron Jr. and Susan, Farm (14000405), Cavendish, Windsor County, VT.
Evidence: Federal brick farmhouse, five-bay by two-bay symmetrical massing, Flemish-bond front/common-bond elsewhere, slate roof, stone/brick materials (Section 7).
Evidence: Centered doorway multi-pane transom, blind arches, gable-peak paired six-pane windows flanking chimneys, rear three-bay elevation with gang windows.
Evidence: Earlier small timber house and farm outbuildings separate, not modelled. Photos in Text PDF.
Match: weak polygon reassigned: 83e5daa5 (165m2, 18.2x9m rect) is brick house; top 10.5m2 candidate is shed, rejected. Chosen 83e5daa5-8fef-4cd3-b911-e28dd864096c score 30.0 dist 150.7m.
Footprint problem: assumptive within farm polygon; size/plan converge, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 83.5 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate),
stage-5 fix round (judge HELD; pending re-judge)."""
import sys
from pathlib import Path
REF="14000405"; NAME='Parker, Aaron Jr. and Susan, Farm'; GERS="83e5daa5-8fef-4cd3-b911-e28dd864096c"
ANG=83.5; EAVE=5.8; TOTAL=8.4
WALL=[0.55, 0.3, 0.22]; ROOF=[0.42, 0.44, 0.48]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="brick"
ANCHOR=(-72.61161305, 43.416862825)
FOOTPRINTS=[
 {'gersId': '83e5daa5-8fef-4cd3-b911-e28dd864096c', 'version': 2, 'outline': [[-72.6115446, 43.4169395], [-72.611656, 43.4169488], [-72.6116815, 43.4167861], [-72.6115701, 43.4167769], [-72.6115446, 43.4169395]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000e842f68b232752c08e7406465eb54540bd19355f252752c0a00d0a945eb545405e8429ca252752c0b576363f59b5454088adeaf6232752c0389d09f258b54540e842f68b232752c08e7406465eb54540",-72.61161305,43.416862825)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-9.1,9.1,-4.5,4.5,0,5.8)
    s.roof_gable(-9.1,9.1,-4.5,4.5,5.8,8.4,axis='u')
    # stage-2 identity/openings
    W(((-9.1,-4.5),(9.1,-4.5)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,2.9)
    W(((9.1,4.5),(-9.1,4.5)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,2.9)
    W(((-9.1,4.5),(-9.1,-4.5)),[0.25, 0.75],1.05,1.0,2.9)
    W(((9.1,-4.5),(9.1,4.5)),[0.25, 0.75],1.05,1.0,2.9)
    W(((-9.1,-4.5),(9.1,-4.5)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,3.8,5.5)
    W(((9.1,4.5),(-9.1,4.5)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,3.8,5.5)
    W(((-9.1,4.5),(-9.1,-4.5)),[0.25, 0.75],1.05,3.8,5.5)
    W(((9.1,-4.5),(9.1,4.5)),[0.25, 0.75],1.05,3.8,5.5)
    s.win(((-9.1,-4.5),(9.1,-4.5)),0.5,1.25,0.25,2.85,'door')
    for u in (-7.5,7.5): s.chimney(u,0,7.8,9.4,w=0.8,mat='wall')
    # stage-3 materials/refinement
    s.band(-9.1,9.1,-4.5,4.5,5.3,5.8,mat='trim',off=0.09)
    def tri(mat,a,b,c):  # pediment/gable triangle in u/v/h coords
        s.B.g.triangle(mat,P(T(a[0],a[1]),a[2]),P(T(b[0],b[1]),b[2]),P(T(c[0],c[1]),c[2]))
    # stage-5: paired gable-peak windows, blind arches, transom
    for seg in (((-9.1,4.5),(-9.1,-4.5)),((9.1,-4.5),(9.1,4.5))):
        for t in (0.38,0.62): s.win(seg,t,0.55,6.45,7.55)  # paired six-pane, flanking chimney line
    for t in (0.1,0.3,0.7,0.9):  # blind arches on the front facade
        s.win(((-9.1,-4.5),(9.1,-4.5)),t,1.35,3.65,5.75,'arch',mat='wall')
    s.win(((-9.1,-4.5),(9.1,-4.5)),0.5,1.15,2.9,3.45,'arch')  # door transom
    for u in (-0.92,0.92): s.box(u-0.15,u+0.15,-4.72,-4.5,0,3.3,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.8m/ridge 8.4m from 2 stories; Overture height 5.6m under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
