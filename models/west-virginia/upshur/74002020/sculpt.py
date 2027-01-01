#!/usr/bin/env python3
"""French Creek Presbyterian Church (Rte. 2, French Creek).
Evidence: 1866 frame church, white weatherboard, stone foundation, central rectangular unit 50x40 ft, gable roof, 4 windows each side (4/2 sash), 2 entrance doors south gable end with 4-section overlights, belfry with slightly arched roof, 1950s NW Sunday-school addition similar in style. Photo: plain white 1-room church, 4 tall side windows, square belfry at front gable.
MATCH: Dist 5.7 m score 34.3, 370 m2 footprint = church + 1950s addition merged (flagged); both volumes modelled, addition lower.
Frame u at 11 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="74002020"; NAME='French Creek Presbyterian Church'; GERS="d4935c55-1afd-45ff-874c-567db5bdd919"
ANG=11; EAVE=4.8; TOTAL=9.4
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.32, 0.32, 0.34, 1]; ACCENT=[0.2, 0.24, 0.28, 1]; TEXTURE="siding"
ANCHOR=(-80.3018443625, 38.885028575)
FOOTPRINTS=[
 {'gersId': 'd4935c55-1afd-45ff-874c-567db5bdd919', 'version': 1, 'outline': [[-80.3018037, 38.8851223], [-80.3019847, 38.8850945], [-80.3019649, 38.8850164], [-80.3019165, 38.8850238], [-80.3018879, 38.8849111], [-80.3016897, 38.8849416], [-80.301721, 38.8850645], [-80.3017865, 38.8850544], [-80.3018037, 38.8851223]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, P, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000f45377c0501354c0ebba01b04b7143401d99a2b7531354c04bafcdc64a7143408e829664531354c03a36a73748714340dc679599521354c04097ba7548714340b863a021521354c0062f55c44471434090c250e24e1354c0596f2fc4457143400de198654f1354c0e02c25cb49714340f5f75278501354c028976b7649714340f45377c0501354c0ebba01b04b714340",-80.3018443625,38.885028575)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-5 fix: tall square belfry w/ slightly arched cap, lower/cleaner
    # addition roof junction, four-section overlights
    s.box(-6.3,11.4,-12.1,1.9,0,0.5,mat='trim')  # stone foundation, nave
    s.box(-9.6,4.9,1.8,8.7,0,0.5,mat='trim')  # foundation, addition
    s.walls(-6.2,11.3,-12.0,1.8,0.5,4.8)  # 1866 central unit 50x40ft
    s.roof_gable(-6.2,11.3,-12.0,1.8,4.8,7.8,axis='u',over=0.25)
    s.walls(-9.5,4.8,1.8,8.6,0.5,3.6)  # 1950s NW addition, lowered
    s.roof_gable(-9.5,4.8,1.8,8.6,3.6,5.4,axis='u',over=0.22)
    s.seg((-9.5,1.86),(4.8,1.86),3.42,3.66,mat='trim',off=0.05)  # valley flashing line
    s.walls(9.9,12.1,-6.2,-4.0,4.6,8.6)  # tall square belfry projecting at front gable
    s.box(9.75,12.25,-6.35,-3.85,5.55,5.85,mat='trim')  # belfry skirt flashing
    s.band(9.9,12.1,-6.2,-4.0,8.3,8.6,mat='trim',off=0.09)
    s.pyramid(11.0,-5.1,1.38,1.38,8.6,9.05)  # slightly arched cap, 2 shallow stages
    s.pyramid(11.0,-5.1,0.88,0.88,9.05,9.4)
    W(((-6.2,-12.0),(11.3,-12.0)),[0.18,0.4,0.62,0.84],1.05,1.3,3.9)
    W(((-6.2,1.8),(11.3,1.8)),[0.18,0.4,0.62,0.84],1.05,1.3,3.9)
    W(((11.3,-12.0),(11.3,1.8)),[0.32,0.68],1.15,0.5,3.2,'door')
    for vc in (-7.584,-2.616):  # four-section overlight over each door
        W(((11.3,-12.0),(11.3,1.8)),[(vc+o+12.0)/13.8 for o in (-0.48,-0.16,0.16,0.48)],0.26,3.35,3.95)
    W(((-9.5,8.6),(4.8,8.6)),[0.2,0.45,0.7,0.9],1.0,1.1,3.1)
    W(((-9.5,1.8),(-9.5,8.6)),[0.5],1.0,1.1,3.1)
    for seg in [((12.1,-6.2),(12.1,-4.0)),((9.9,-6.2),(9.9,-4.0)),
                ((9.9,-6.2),(12.1,-6.2)),((9.9,-4.0),(12.1,-4.0))]:
        W(seg,[0.5],1.0,6.85,8.3,'arch')  # belfry openings all faces
    s.band(-6.2,11.3,-12.0,1.8,4.55,4.8,mat='trim',off=0.06)
    s.band(-9.5,4.8,1.8,8.6,3.38,3.6,mat='trim',off=0.06)
    s.steps(((11.3,-12.0),(11.3,1.8)),0.32,w=1.8,top=0.5,n=3)
    s.steps(((11.3,-12.0),(11.3,1.8)),0.68,w=1.8,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.8 m / total 9.4 m from nomination description + photo proportion; Overture height None not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
