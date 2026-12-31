#!/usr/bin/env python3
"""Methodist Episcopal Church (01000219), Swanton, Franklin County, VT.
Evidence: 1895 2.5-story 3x5-bay gable-front Queen Anne church, red-painted brick veneer, steep slate roof, corner tower (Section 7).
Evidence: Four-story NW tower with buttresses, belfry Roman arches and mansard roof; paired side windows, stained glass above.
Evidence: East rear 1959 2x3-bay annex, gable roof below church eave; photo confirms tower and annex.
Match: confident nearest footprint 2.9m; overlapping duplicate rejected. Chosen ef799c49-f018-43f6-8fa9-2a077d797d77 score 37.1 dist 2.9m.
Footprint problem: merged/duplicate: long rectangle merges church + 1959 annex; modelled as two masses, tower at corner
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 25.2 deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (independent judge stage 3, mean 2.30 HELD): four-story corner tower with Roman-arch belfry and mansard, paired stained-glass side windows, annex lowered below church eave."""
import sys
from pathlib import Path
REF="01000219"; NAME='Methodist Episcopal Church'; GERS="ef799c49-f018-43f6-8fa9-2a077d797d77"
ANG=25.2; EAVE=7.4; TOTAL=17.4
WALL=[0.44, 0.2, 0.16, 1]; ROOF=[0.32, 0.36, 0.42, 1]; ACCENT=[0.15, 0.17, 0.34, 1]; TEXTURE="brick"
ANCHOR=(-73.124316525, 44.9186843)
FOOTPRINTS=[
 {'gersId': 'ef799c49-f018-43f6-8fa9-2a077d797d77', 'version': 2, 'outline': [[-73.1240748, 44.9187031], [-73.1241427, 44.9188048], [-73.1245583, 44.9186655], [-73.1244903, 44.9185638], [-73.1240748, 44.9187031]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007f106ed7f04752c0ee9d2c1098754640602239f4f14752c033b44b659b754640813c60c3f84752c0543bc3d496754640d5ca29a6f74752c00e25a47f937546407f106ed7f04752c0ee9d2c1098754640",-73.124316525,44.9186843)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    s.walls(-18.1,2.0,-6.2,6.2,0,7.4)
    s.roof_gable(-18.1,2.0,-6.2,6.2,7.4,11.6,axis='u')
    s.walls(2.0,18.1,-5.4,5.4,0,4.7)  # 1959 annex below church eave
    s.roof_gable(2.0,18.1,-5.4,5.4,4.7,7.1,axis='u')
    W(((-18.1,-6.2),(2.0,-6.2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.2,1.0,3.2,'arch')
    W(((2.0,6.2),(-18.1,6.2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.2,1.0,3.2,'arch')
    W(((-18.1,6.2),(-18.1,-6.2)),[0.167, 0.5, 0.833],1.2,1.0,3.2,'arch')
    W(((2.0,-6.2),(2.0,6.2)),[0.167, 0.5, 0.833],1.2,1.0,3.2,'arch')
    W(((-18.1,-6.2),(2.0,-6.2)),[0.075,0.125,0.275,0.325,0.475,0.525,0.675,0.725,0.875,0.925],0.72,4.3,7.0,'arch')  # paired stained glass
    W(((2.0,6.2),(-18.1,6.2)),[0.075,0.125,0.275,0.325,0.475,0.525,0.675,0.725,0.875,0.925],0.72,4.3,7.0,'arch')
    W(((-18.1,6.2),(-18.1,-6.2)),[0.167, 0.5, 0.833],1.2,4.4,7.0,'arch')
    W(((2.0,-6.2),(2.0,6.2)),[0.167, 0.5, 0.833],1.2,4.4,7.0,'arch')
    W(((2.0,-5.4),(18.1,-5.4)),[0.167, 0.5, 0.833],1.2,1.0,3.0,'arch')
    W(((18.1,5.4),(2.0,5.4)),[0.167, 0.5, 0.833],1.2,1.0,3.0,'arch')
    W(((2.0,5.4),(2.0,-5.4)),[0.25, 0.75],1.2,1.0,3.0,'arch')
    W(((18.1,-5.4),(18.1,5.4)),[0.25, 0.75],1.2,1.0,3.0,'arch')
    W(((2.0,-5.4),(18.1,-5.4)),[0.167, 0.5, 0.833],1.1,3.1,4.4,'rect')
    W(((18.1,5.4),(2.0,5.4)),[0.167, 0.5, 0.833],1.1,3.1,4.4,'rect')
    s.win(((-18.1,6.2),(-18.1,-6.2)),0.5,1.25,0.25,2.85,'door')
    # four-story corner tower: brick shaft, Roman-arch belfry, mansard cap
    s.box(-18.1,-13.9,-6.2,-2.0,0,12.0,mat='wall')
    s.box(-17.8,-14.2,-5.9,-2.3,12.0,14.7,mat='trim')
    s.roof_hip(-17.8,-14.2,-5.9,-2.3,14.7,17.4,1.15)  # mansard
    for seg in (((-18.1,-6.2),(-13.9,-6.2)),((-18.1,-2.0),(-18.1,-6.2))):
        s.win(seg,0.32,0.85,12.45,14.35,'arch'); s.win(seg,0.68,0.85,12.45,14.35,'arch')  # paired Roman arches
    for u,v in ((-18.1,-6.2),(-13.9,-6.2),(-18.1,-2.0)):  # tower buttresses
        s.box(u-0.45,u+0.45,v-0.45,v+0.45,0,3.2,mat='wall'); s.box(u-0.33,u+0.33,v-0.33,v+0.33,3.2,7.4,mat='wall')
    s.win(((-18.1,-6.2),(-18.1,6.2)),0.5,2.2,4.6,7.2,'arch'); s.win(((-18.1,-6.2),(-18.1,6.2)),0.5,1.5,0.3,3.4,'door')
    s.band(-18.1,2.0,-6.2,6.2,7.0,7.4,mat='trim',off=0.08); s.chimney(0.5,0,10.2,12.4,w=0.8,mat='wall'); s.dormer(-8,-5.4,'S',8.2,w=1.4,h=1.4,depth=1.5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4m/ridge 11.6m/tower 15.0m from 2.5 stories + photos; Overture height 5.9m under-reads.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
