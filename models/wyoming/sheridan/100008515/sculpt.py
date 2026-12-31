#!/usr/bin/env python3
"""First Congregational Church, 101 West Works St, Sheridan (100008515).

Stage 5 fix round (HELD stage 3, mean 2.40, wrong-shape/merged).
Evidence: NPS Text/Photos NOT digitized; match-file NRHP point misplaced
~11 km west with zero candidates. Substitute labelled evidence: Alliance
for Historic Wyoming profile + photo viewed (1911/12 brick Gothic Revival,
asymmetrical massing, peaked roofs, lancet/stained-glass windows, large
buttresses, crenelated corner entry tower; photo: tall narrow tower at
street corner with pale louvered belfry lancet, stone banding, arched
entry with tympanum, steep gabled nave front with large lancet and round
window, lower east side annex), St Peter's nomination mention (brick,
corner tower, large stained-glass units, stone banding), NPS weekly list
(101 West Works St, listed 2023-01-03) and the church's own address
100 W Works St with published location 44.79623,-106.957558.

Stage-5 identity fix: the stage-3 reassigned footprint 61977569
(anchor -106.95560,44.79614) lies ~160 m east of the church's published
location, east of Main St, and cannot be 100/101 W Works. The Overture
2026-12-16.0 footprint b6fe9edb v2 (24.2x20.1 m, height 8.32 m) is
centred on the published location on the south side of W Works, and its
outline step (north edge protruding west of u=2.3, recessed east annex
front) matches the photo's tower/nave front vs lower east annex. It is
therefore adopted as the defensibly identified footprint; the county
index still carries the old GERS and must be updated by the coordinator
(this round touches only the building dir). Zones remain inferred from
outline step + photo: tower NE corner (Main/Works, recessed north
front east of the outline step), nave centre, west annex; south wall
openings are regular inferred lancets, not documented. Heights are
photo-proportioned estimates. Anchor = footprint ring vertex-mean.
No arguments; builds stage 5 exactly. No photo textures."""
FOOTPRINTS=[{'gersId':'b6fe9edb-6a90-405a-a559-8efb3e86f2ad','version':2,'outline':[[-106.9575297,44.796218],[-106.9577266,44.7962171],[-106.957725,44.7960363],[-106.95742,44.7960377],[-106.9574213,44.7961888],[-106.9575294,44.7961883],[-106.9575297,44.796218]]}]
import sys
from pathlib import Path
REF="100008515"; NAME="First Congregational Church"; GERS="b6fe9edb-6a90-405a-a559-8efb3e86f2ad"
EAVE=7.6; TOTAL=20.0
WALL=[0.60,0.27,0.19,1]; ROOF=[0.34,0.30,0.28,1]; ACCENT=[0.22,0.30,0.42,1]; TEXTURE="brick"
ANCHOR=(-106.95755866666667,44.7961477)
WKB="01030000000100000007000000b79ca62a48bd5ac0473eaf78ea654640986082644bbd5ac00b822271ea654640f163cc5d4bbd5ac0e4767984e46546405322895e46bd5ac008f13790e46546409afffc6346bd5ac083b8bc83e9654640587d642948bd5ac09afa8a7fe9654640b79ca62a48bd5ac0473eaf78ea654640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR); T,_th=uv_transform(0)
# Footprint u -13.3..11.0, v -12.3..7.8; north front v=7.7 west of u=2.3,
# recessed to v=4.5 east (tower front). Tower u 4.7..10.9, nave
# u -4.5..4.7, west annex u -13.0..-4.5 (photo: tower left/east when
# facing south across Works, annex right/west). All massing inside the outline; only evidenced
# eaves/steps/window offsets project.
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(-1,0)
    # Massing: tall narrow crenelated NE tower, steep gabled nave, low
    # west annex. Tower front recessed to the outline step (v=4.4).
    s.walls(4.7,10.9,-4.0,4.4,0,18.6)                    # entry tower
    s.box(4.65,10.95,-4.05,4.45,18.6,19.15,"wall")       # tower parapet
    s.band(4.7,10.9,-4.0,4.4,18.35,18.6,mat="trim",off=0.07)  # stone coping
    s.walls(-4.5,4.7,-12.1,7.6,0,7.6)                    # nave
    s.roof_gable(-4.5,4.7,-12.1,7.6,7.6,12.8,axis="v",over=0.25)
    s.walls(-13.0,-4.5,-12.1,7.6,0,5.0)                  # west side annex
    s.roof_hip(-13.0,-4.5,-12.1,7.6,5.0,7.0,3.2,over=0.25)
    # Stepped corner buttresses, flush with the outline (photo: large).
    for u0,u1 in ((4.7,5.55),(10.05,10.9)):
        s.box(u0,u1,3.5,4.45,0,9.0,"wall"); s.box(u0,u1,3.8,4.45,9.0,13.5,"wall")
    for u0,u1 in ((-4.5,-3.65),(3.85,4.7)):
        s.box(u0,u1,6.75,7.65,0,5.6,"wall"); s.box(u0,u1,7.05,7.65,5.6,7.6,"wall")
    for v in (-9.5,-5.5,-1.5,2.5):                       # annex west buttresses
        s.box(-13.05,-12.35,v-0.4,v+0.4,0,4.4,"wall")
    # Stone banding (photo: tower bands at entry head, mid, belfry sill).
    for h in (4.55,9.15,12.35):
        s.band(4.7,10.9,-4.0,4.4,h,h+0.28,mat="trim",off=0.07)
    s.band(-4.5,4.7,-12.1,7.6,5.35,5.62,mat="trim",off=0.07)
    # Tower north: arched entry + tympanum, small lancet, pale louvered
    # belfry lancet with slats; east face repeats louver + lancets.
    s.win(((4.7,4.4),(10.9,4.4)),0.5,2.0,0.9,4.3,"gothic")
    s.win(((4.7,4.4),(10.9,4.4)),0.5,1.5,4.35,5.15,"disc",mat="trim")
    s.win(((4.7,4.4),(10.9,4.4)),0.5,1.05,6.3,8.7,"gothic")
    s.win(((4.7,4.4),(10.9,4.4)),0.5,2.8,12.9,17.7,"gothic",mat="trim")
    for i in range(5):
        h=13.7+i*0.78; s.box(6.55,9.05,4.38,4.5,h,h+0.14,"accent")
    s.win(((10.9,-4.0),(10.9,4.4)),0.62,2.4,12.9,17.7,"gothic",mat="trim")
    for i in range(5):
        h=13.7+i*0.78; s.box(10.88,11.0,-0.05,2.15,h,h+0.14,"accent")
    s.win(((10.9,-4.0),(10.9,4.4)),0.62,1.0,6.3,8.7,"gothic")
    s.win(((10.9,-4.0),(10.9,4.4)),0.62,1.0,1.8,4.2,"gothic")
    s.steps(((4.7,4.4),(10.9,4.4)),0.5,w=3.2,top=0.9,n=5)
    # Nave north gable front: dominant large lancet, round window above,
    # flanking lancets, gable cross.
    s.win(((-4.5,7.6),(4.7,7.6)),0.5,3.4,2.1,9.1,"gothic")
    s.win(((-4.5,7.6),(4.7,7.6)),0.5,1.15,10.15,11.3,"disc")
    for t in (0.09,0.91):
        s.win(((-4.5,7.6),(4.7,7.6)),t,1.05,1.7,5.0,"gothic")
    s.box(-0.05,0.25,7.35,7.62,12.8,13.95,"trim")
    s.box(-0.4,0.6,7.35,7.62,13.35,13.62,"trim")
    # Nave east and south lancets, regular rhythm.
    for v in (-9.8,-6.2,-2.6):
        s.win(((4.7,v-1.4),(4.7,v+1.4)),0.5,1.5,2.0,6.2,"gothic")
    for u in (-2.2,0.1,2.4):
        s.win(((u-1.4,-12.1),(u+1.4,-12.1)),0.5,1.5,2.0,6.2,"gothic")
    # West annex: lancets west (photo) and north, regular south windows.
    for v in (-9.0,-4.6,-0.2,4.2):
        s.win(((-13.0,v-1.3),(-13.0,v+1.3)),0.5,1.45,1.5,4.3,"gothic")
    for u in (-10.6,-6.8):
        s.win(((u-1.3,7.6),(u+1.3,7.6)),0.5,1.45,1.5,4.3,"gothic")
    for u in (-11.0,-8.8,-6.6):
        s.win(((u-1.1,-12.1),(u+1.1,-12.1)),0.5,1.3,1.5,3.9)
    # Tower crenellations on all parapet edges.
    for i in range(4):
        u=4.75+i*1.62; s.box(u,u+0.85,3.85,4.48,19.15,20.0,"wall")
        s.box(u,u+0.85,-4.08,-3.45,19.15,20.0,"wall")
    for i in range(5):
        v=-3.95+i*1.72; s.box(10.35,10.98,v,v+0.9,19.15,20.0,"wall")
        s.box(4.62,5.25,v,v+0.9,19.15,20.0,"wall")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Red brick Gothic Revival, dark peaked roofs, blue-grey stained glass, pale belfry louvers, stone banding/trim. Nave eave 7.6 m, ridge 12.8 m, tower 20.0 m (photo-proportioned).")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
      extras={"held":True,"heldReason":"HELD stage3 mean 2.40; stage5 PENDING-REJUDGE; NPS not digitized, footprint rematched b6fe9edb (index update owed), zones inferred; see README"}))
