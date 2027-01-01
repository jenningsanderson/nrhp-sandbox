#!/usr/bin/env python3
""" High Gate (801 Fairmont Ave., Fairmont).
Evidence: Section7: High Gate immense multigabled 2-story, first floor random-range ashlar stone, second/gables stucco between timbers, Indiana limestone doors/windows/grotesques, carved chestnut vergeboards gables/dormers, seven huge chimneys red tile roof, service wing 45deg southwest, east front four lateral gables two dormers, west porte-cochere + four-story octagonal tower. Footprint 1240m2 72x47m merged estate/service - flag merged/oversize; model main multigable block + tower + service wing inside footprint, not full trace.
MATCH: Top candidate score 90.0, dist 0.0m, area 1240.6m2, name None, evidence ['point-in-footprint', 'dist 0.0m']; flag: merged/oversize estate footprint; partial trace.
Frame u at 20 deg from east, v 90 deg CCW, front read on -v (inference where nomination orientation not tied to footprint); anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions from evidence. Gaps labelled. Held pending independent judge (no self-judge)."""
import math, sys
from pathlib import Path
REF="82004326"; NAME='High Gate'; GERS="766c6afb-02cb-4721-bbb0-422363e0652c"
ANG=20; EAVE=7.4; TOTAL=17.0
WALL=[0.60, 0.52, 0.40, 1]; ROOF=[0.58, 0.26, 0.2, 1]; ACCENT=[0.20, 0.13, 0.09, 1]; TEXTURE="stone"  # stage-6 ashlar/timber
ANCHOR=(-80.15258701590909, 39.474935068181814)
FOOTPRINTS=[
 {'gersId': '766c6afb-02cb-4721-bbb0-422363e0652c', 'version': 1, 'outline': [[-80.1523195, 39.4750217], [-80.1523412, 39.4750297], [-80.1522856, 39.4751206], [-80.1522913, 39.4751226], [-80.152262, 39.4751707], [-80.152372, 39.4752107], [-80.1524013, 39.4751627], [-80.1524289, 39.4751728], [-80.1524864, 39.4750787], [-80.152515, 39.4750891], [-80.1525439, 39.4750418], [-80.152559, 39.4750473], [-80.1525889, 39.4750582], [-80.1525849, 39.4750648], [-80.1526258, 39.4750797], [-80.1526718, 39.4750044], [-80.1526309, 39.4749895], [-80.1526173, 39.4750118], [-80.1525898, 39.4750017], [-80.1525723, 39.4749954], [-80.1525968, 39.4749552], [-80.1529116, 39.474868], [-80.1529032, 39.4748499], [-80.1529249, 39.4748438], [-80.1529154, 39.4748233], [-80.1529626, 39.4747461], [-80.1529019, 39.474724], [-80.1529292, 39.4746794], [-80.152804, 39.4746338], [-80.1527885, 39.4746591], [-80.1527547, 39.4746468], [-80.1527031, 39.4747313], [-80.1527751, 39.4747575], [-80.1527733, 39.4747581], [-80.152798, 39.4748113], [-80.1526, 39.4748661], [-80.1524701, 39.4748188], [-80.1524397, 39.4748686], [-80.1524179, 39.4748607], [-80.1523831, 39.4749177], [-80.1523687, 39.4749124], [-80.1523426, 39.4749551], [-80.152357, 39.4749604], [-80.1523195, 39.4750217]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000002c000000c2c2499abf0954c0f631d582cdbc434056f54df5bf0954c07910f1c5cdbc4340b6e9190cbf0954c0f45377c0d0bc4340c83d0224bf0954c0954b3ed1d0bc43401b9b1da9be0954c03b42bc64d2bc4340df347d76c00954c0c99a47b4d3bc43408bd761f1c00954c0b863a021d2bc4340c71d2565c10954c071f95976d2bc43406d455156c20954c05ac3fb60cfbc4340904946cec20954c0d19739b8cfbc4340136d7d47c30954c0d29d712bcebc434078edd286c30954c0ccc69459cebc4340e3ce3b04c40954c02b5904b5cebc434042d774f3c30954c08abd61eccebc4340a7e1009fc40954c02b3f5f69cfbc43405f01f15fc50954c062bab5f1ccbc4340fbf664b4c40954c0c138b874ccbc434072135a7bc40954c0671bc92fcdbc4340012d0208c40954c0af850fdbccbc4340a2b19bbec30954c00e6036a6ccbc43405a5e5e25c40954c05688fd54cbbc4340754bbc4dc90954c05ef58079c8bc43400add802ac90954c02381abe1c7bc43409f0f8585c90954c0acda7faec7bc43408183ac5dc90954c07c708802c7bc4340b620a523ca0954c0a7b3ee7ac4bc4340c3ff0c25c90954c02b508bc1c3bc43409f268e97c90954c0de8a694bc2bc4340acac6d8ac70954c0c149e4ccc0bc43401dad6a49c70954c0d89f1fa1c1bc4340dc33a6bbc60954c05693f139c1bc4340dc1f39e3c50954c09cf1c7fec3bc434029893611c70954c0ef0390dac4bc4340eecca909c70954c06c8198dfc4bc43403b394371c70954c0b8a2de9dc6bc4340a857ca32c40954c052bd9069c8bc43408b47f311c20954c053c3c8dcc6bc43402c877192c10954c0db72897ec8bc4340cdf40137c10954c0ed53443cc8bc4340a3bd0ba5c00954c051e56a1acabc4340c7dba568c00954c0813bf5edc9bc434068322dfbbf0954c0c2c82654cbbc434044149337c00954c092729c80cbbc4340c2c2499abf0954c0f631d582cdbc4340",-80.15258701590909,39.474935068181814)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # Stage-5 rebuild: immense multigabled house. First floor random-range ashlar
    # (wall/stone), second floor + gables stucco (trim) with dark timbering (accent).
    # Main block inside merged estate footprint (partial trace, labelled in README).
    s.walls(-17,15,-8,8,0,3.6,mat='wall')          # ashlar first floor
    s.walls(-17,15,-8,8,3.6,7.4,mat='trim')        # stucco second floor
    s.roof_gable(-17,15,-8,8,7.4,12.3,axis='u',over=0.4,gable='trim')  # red-tile main roof
    # Four lateral gables on the front (east front read on -v)
    for _c in (-12.75,-4.25,4.25,12.75):
        s.walls(_c-3.25,_c+3.25,-10.5,-1.5,0,3.6,mat='wall')
        s.walls(_c-3.25,_c+3.25,-10.5,-1.5,3.6,7.4,mat='trim')
        s.roof_gable(_c-3.25,_c+3.25,-10.5,-1.5,7.4,11.7,axis='v',over=0.35,gable='trim')
        # half-timbering on stucco gable front: verticals + rails (accent)
        for _du in (-2.6,-1.3,0,1.3,2.6):
            s.box(_c+_du-0.11,_c+_du+0.11,-10.64,-10.48,3.6,9.6,mat='accent')
        for _h in (3.6,5.45,7.3):
            s.box(_c-3.25,_c+3.25,-10.64,-10.48,_h,_h+0.22,mat='accent')
        s.box(_c-3.5,_c+3.5,-10.75,-10.4,7.25,7.5,mat='accent')  # carved vergeboard eave (approx.)
        s.box(_c-0.13,_c+0.13,-10.65,-10.4,11.55,12.25,mat='accent')  # gable finial
        # limestone-trimmed paired windows, both floors + gable window
        W(((_c+3.25,-10.62),(_c-3.25,-10.62)),[0.38,0.62],0.95,1.0,3.0)
        W(((_c+3.25,-10.62),(_c-3.25,-10.62)),[0.38,0.62],0.95,4.35,6.9)
        W(((_c+3.25,-10.62),(_c-3.25,-10.62)),[0.5],0.85,8.15,9.7)
    # Two rear lateral gables
    for _c in (-8.5,6.0):
        s.walls(_c-3.0,_c+3.0,2.0,10.0,0,3.6,mat='wall')
        s.walls(_c-3.0,_c+3.0,2.0,10.0,3.6,7.4,mat='trim')
        s.roof_gable(_c-3.0,_c+3.0,2.0,10.0,7.4,11.4,axis='v',over=0.35,gable='trim')
        for _du in (-2.0,0,2.0):
            s.box(_c+_du-0.11,_c+_du+0.11,9.98,10.14,3.6,9.2,mat='accent')
        W(((_c-3.0,10.0),(_c+3.0,10.0)),[0.35,0.65],0.95,1.0,3.0)
        W(((_c-3.0,10.0),(_c+3.0,10.0)),[0.35,0.65],0.95,4.35,6.9)
    # Half-timber rails on main upper walls front/rear between gables
    for _v in (-8.14,8.0):
        s.box(-17,15,_v,_v+0.14,5.45,5.67,mat='accent')
    for _u in (-16,-8.5,0,8.5,14):
        s.box(_u-0.11,_u+0.11,-8.14,-8.0,3.6,7.4,mat='accent')
    # Windows between front gables + ends/rear
    W(((15,-8),(-17,-8)),[0.234,0.5,0.766],1.05,1.0,3.0)
    W(((15,-8),(-17,-8)),[0.234,0.5,0.766],1.05,4.35,6.9)
    W(((-17,8),(15,8)),[0.1,0.3,0.7,0.9],1.05,1.0,3.0)
    W(((-17,8),(15,8)),[0.1,0.3,0.7,0.9],1.05,4.35,6.9)
    W(((15,8),(15,-8)),[0.3,0.7],1.05,1.0,3.0)
    W(((15,8),(15,-8)),[0.3,0.7],1.05,4.35,6.9)
    W(((15,-8),(-17,-8)),[0.5],1.9,0.15,3.2,'door')  # limestone entry
    # Two front dormers with vergeboards (between lateral gables) + rear dormer
    s.dormer(-8.5,-7.7,'S',7.7,w=1.45,h=1.65,depth=1.6)
    s.dormer(8.5,-7.7,'S',7.7,w=1.45,h=1.65,depth=1.6)
    s.dormer(-1.0,7.7,'N',7.7,w=1.45,h=1.65,depth=1.6)
    # Seven huge chimneys: six on main ridge + one on service wing
    for _u,_h in [(-14.5,13.6),(-9.5,14.1),(-4.5,13.8),(0.5,14.3),(5.5,13.8),(10.5,14.0)]:
        s.chimney(_u,0,9.6,_h,w=1.55,mat='wall')
    # Four-story octagonal tower, east end
    s.cyl(17.6,-4.5,3.05,0,13.1,mat='wall',seg=8)
    s.cyl(17.6,-4.5,3.22,9.6,10.05,mat='trim',seg=8)
    s.cone(17.6,-4.5,3.45,13.1,16.3,mat='roof',seg=8)
    s.cyl(17.6,-4.5,0.18,16.3,17.0,mat='accent',seg=8)
    for _h in (2.0,5.0,8.0,11.0):
        W(((20.65,-7.55),(14.55,-7.55)),[0.5],0.85,_h,_h+1.6)
    # Porte-cochere, west: stone piers, half-timber gable canopy
    s.box(-23.5,-17,-4.6,4.6,0,0.3,mat='trim')
    for _u,_v in [(-22.9,-4.0),(-22.9,4.0),(-19.8,-4.0),(-19.8,4.0)]:
        s.box(_u-0.32,_u+0.32,_v-0.32,_v+0.32,0.3,4.1,mat='wall')
    s.box(-23.6,-16.9,-4.75,4.75,4.1,4.45,mat='accent')
    s.roof_gable(-23.5,-17,-4.6,4.6,4.45,6.6,axis='u',over=0.3,gable='trim')
    for _v in (-3.0,0,3.0):
        s.box(-23.64,-23.48,_v-0.11,_v+0.11,4.45,6.1,mat='accent')
    # Service wing to southwest/rear-west (45-degree angle not in frame; labelled gap)
    s.walls(-25,-16,6.5,14.5,0,3.2,mat='wall')
    s.walls(-25,-16,6.5,14.5,3.2,6.2,mat='trim')
    s.roof_gable(-25,-16,6.5,14.5,6.2,9.9,axis='v',over=0.35,gable='trim')
    s.chimney(-20.5,10.5,7.6,11.6,w=1.45,mat='wall')  # seventh huge chimney
    W(((-25,14.5),(-16,14.5)),[0.25,0.5,0.75],0.95,1.0,2.9)
    W(((-25,14.5),(-16,14.5)),[0.25,0.5,0.75],0.95,3.9,5.8)
    W(((-25,6.5),(-25,14.5)),[0.3,0.7],0.95,1.0,2.9)
    s.band(-17,15,-8,8,0,0.8,mat='trim',off=0.06)
    # --- stage-6 fix: random-range ashlar joints, dense half-timber, vergeboards ---
    for _c in (-12.75,-4.25,4.25,12.75):  # front gables
        for _r,_h in enumerate([0.45,1.15,1.85,2.55,3.2]):  # ashlar courses, staggered joints
            s.box(_c-3.25,_c+3.25,-10.66,-10.50,_h,_h+0.09,mat='accent')
            for _k in range(5):
                _u=_c-2.6+_k*1.3+(_r%2)*0.65
                s.box(_u-0.05,_u+0.05,-10.66,-10.50,_h-0.62,_h,mat='accent')
        for _du in (-1.95,-0.65,0.65,1.95):  # denser timber studs, 2nd floor + gable
            s.box(_c+_du-0.10,_c+_du+0.10,-10.66,-10.48,3.6,8.9,mat='accent')
        for _h in (4.5,6.35,8.2):  # timber rails
            s.box(_c-3.25,_c+3.25,-10.66,-10.48,_h,_h+0.20,mat='accent')
        for _k in range(4):  # diagonal braces (stepped) + vergeboard steps up gable slopes
            _u=_c-2.9+_k*0.42; s.box(_u,_u+0.34,-10.66,-10.48,3.75+_k*0.42,4.05+_k*0.42,mat='accent')
            _u=_c+2.56-_k*0.42; s.box(_u,_u+0.34,-10.66,-10.48,3.75+_k*0.42,4.05+_k*0.42,mat='accent')
            s.box(_c-3.45+_k*0.78,_c-2.75+_k*0.78,-10.72,-10.42,7.45+_k*1.02,7.72+_k*1.02,mat='accent')
            s.box(_c+2.75-_k*0.78,_c+3.45-_k*0.78,-10.72,-10.42,7.45+_k*1.02,7.72+_k*1.02,mat='accent')
        for _du in (-0.78,0.78):  # limestone sills/lintels, both floors
            for _h in (0.82,3.0,4.17,6.9):
                s.box(_c+_du-0.62,_c+_du+0.62,-10.70,-10.46,_h,_h+0.18,mat='trim')
    for _v,_sgn in [(-8.16,1),(8.0,1)]:  # main upper walls: studs between gables
        for _u in range(-16,15,2):
            s.box(_u-0.10,_u+0.10,_v,_v+0.16,3.6,7.4,mat='accent')
    for _h in (0.45,1.15,1.85,2.55,3.2):  # ashlar courses, service wing + porte-cochere piers
        s.box(-25,-16,14.50,14.66,_h,_h+0.09,mat='accent')
    for _u in (-23,-20.5,-18):  # service-wing timber studs (upper)
        s.box(_u-0.10,_u+0.10,14.48,14.66,3.2,6.2,mat='accent')
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2 stories steep multigable red tile + 4-story tower.',photo_credit="NRHP nomination Text/Photos PDFs (see README; substitutes labelled)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
