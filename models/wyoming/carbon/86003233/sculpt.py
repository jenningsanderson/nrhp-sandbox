#!/usr/bin/env python3
"""Elk Mountain Hotel, Bridge St and CR 402, Elk Mountain (86003233).
Evidence: NPS Section 7 + continuation + Photos in shared Wyoming
cache 2026-12-30 (hotel front/east side looking west, east side
looking SE; Garden Spot Pavilion photos). 1905 two-story front-gabled
wood-frame Folk Victorian hotel, stone foundation, symmetrical
3-bay south facade, 1/1 sash flanking central doors both stories,
gable window with sidelights, full-facade two-tier porch with rough
columns and spindle balustrade, side elevations five bays deep,
enclosed shed entrance east, stucco chimney east + central chimney,
hipped rear extension with hipped dormer and shed addition east/north,
cedar shiplap/asbestos/clapboard siding. Garden Spot Pavilion (2nd
contributing building, ~100 m NE) is a separate footprint, unmodelled.
Match: top candidate d2bf5752 v2 named 'Elk Mountain Hotel', 74.9 m,
484.7 m2, polygon-overlap 0.51, name-sim 1.00; outline merges main
block + rear extensions (36 m long), hence footprintProblem: too-big.
Frame u east-ish / v north-ish (front v<0 south); origin footprint
ring vertex-mean, never NRHP point. No args; candidate = stage 5
(stage-3 judge fix round), rounds/stage-1..3 retained, stage-5 copy
written. No generic generator, no photo textures, no Mapillary.
Pending re-judge, publishable false."""
FOOTPRINTS=[{'gersId': 'd2bf5752-4bb9-4e7e-a335-b639fa87ad06', 'version': 2, 'outline': [[-106.4126227, 41.6876196], [-106.4126733, 41.6876082], [-106.4125619, 41.6873325], [-106.4124228, 41.6873638], [-106.4125019, 41.6875597], [-106.4124209, 41.687578], [-106.4124609, 41.6876769], [-106.4126304, 41.6876387], [-106.4126227, 41.6876196]]}]
REF="86003233"
GERS="d2bf5752-4bb9-4e7e-a335-b639fa87ad06"
ANCHOR=(-106.4125368, 41.6875472)
WKB="0103000000010000000900000095850a69689a5ac0570b47eb03d84440acdb453d699a5ac010bba58b03d84440d704076a679a5ac02c7de882fad74440fc879922659a5ac026ba7889fbd744406c825e6e669a5ac017c6ccf401d84440f66ba11a659a5ac07cb94f8e02d844403d1867c2659a5ac07adbf1cb05d8444077555689689a5ac063fb7f8b04d8444095850a69689a5ac0570b47eb03d84440"
NAME="Elk Mountain Hotel"; ANG=15; EAVE=6.9; TOTAL=11.3
WALL=[0.86,0.84,0.78,1]; ROOF=[0.34,0.32,0.31,1]; ACCENT=[0.20,0.24,0.28,1]; TEXTURE="clapboard"

import sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def build(stage=5):
    fix=stage>=5  # stage-5 judge fix; stages 1-3 values retained below
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(-2,-5)
    # Stage 5 (judge fixes 1-2): main block narrowed 12 -> 10 m inside
    # the merged outline and front gable steepened (ridge 10.1 -> 11.0
    # over eave 6.9); porch deepened 2.1 -> 2.7 m; rear extension
    # shrunk/lowered and stepped down, shed addition distinguished.
    mx0,mx1=(-7,3) if fix else (-8,4)
    ridge=11.0 if fix else 10.1
    pv=-23.7 if fix else -23.1          # porch front line
    rx0,rx1,rv1=( -7,6.5,10.8) if fix else (-8.6,8.6,11.6)
    rev,rtop=(4.3,6.0) if fix else (5.4,7.6)
    # 1 massing: main front-gabled block, two-tier porch, rear hipped
    # extension (+ east shed addition at stage 5) inside merged outline
    s.prism([(mx0,-21),(mx1,-21),(mx1,1),(mx0,1)],0,EAVE,mat="wall")
    s.roof_gable(mx0,mx1,-21,1,EAVE,ridge,axis="v",over=0.4)
    s.prism([(rx0,1),(rx1,1),(rx1,rv1),(rx0,rv1)],0,rev,mat="wall")
    s.roof_hip(rx0,rx1,1,rv1,rev,rtop,4.2 if not fix else 3.6,over=0.35)
    if fix:
        # lower shed addition east of rear range, stepped down again
        s.prism([(6.5,3),(8.3,3),(8.3,11.2),(6.5,11.2)],0,3.35,mat="wall")
        s.roof_shed_u(6.5,8.3,3,11.2,3.85,3.4,over=0.22)
        # hipped dormer on rear range east slope (hand-built)
        s.prism([(4.6,5.2),(6.35,5.2),(6.35,6.8),(4.6,6.8)],3.55,4.95,mat="wall")
        s.roof_hip(4.6,6.35,5.2,6.8,4.95,5.6,0.7,over=0.14)
    s.box(mx0-0.1,mx1-0.1,pv,-21,0.05,0.38 if fix else 0.3,"trim")
    s.box(mx0-0.1,mx1-0.1,pv,-21,3.3,3.68 if fix else 3.6,"trim")
    if fix:
        # real pitched porch roof instead of flat slab
        s.roof_shed_v(mx0-0.25,mx1+0.25,pv,-21,6.45,7.2,over=0.18)
        s.box(mx0-0.25,mx1+0.25,pv-0.12,pv+0.05,6.18,6.5,"trim")
    else:
        s.box(mx0-0.1,mx1-0.1,pv,-21,6.55,6.85,"roof")
    if stage<2: return s
    # 2 openings/features: 3-bay south facade both stories, gable
    # window, porch columns/rails, 5-bay sides, dormers, chimneys,
    # rear extension windows and east enclosed entrance
    bays=(-5.2,-2,1.2) if fix else (-5.6,-2,1.6)
    for u in bays:
        if u!=-2:
            s.win(((u-0.5,-21),(u+0.5,-21)),0.5,0.95,1.2,3.0,"rect")
            s.win(((u-0.5,-21),(u+0.5,-21)),0.5,0.95,4.3,6.2,"rect")
    s.win(((-2.55,-21),(-1.45,-21)),0.5,1.05,0.3,2.9,"door")
    s.win(((-2.55,-21),(-1.45,-21)),0.5,1.05,3.65,6.25,"door")
    if not fix:
        s.win(((-0.85,-21),(0.15,-21)),0.5,0.8,0.3,2.9,"rect")
    s.win(((-2.5,-21),(-1.5,-21)),0.5,0.95,7.6 if fix else 7.5,9.7 if fix else 9.3,"rect")
    if fix:
        # heavy rough-hewn porch posts (square) + denser spindle rails
        for u in (-6.75,-4.4,-2,0.4,2.75):
            s.box(u-0.17,u+0.17,pv+0.03,pv+0.37,0.35,3.3,"trim")
            s.box(u-0.15,u+0.15,pv+0.05,pv+0.35,3.68,6.45,"trim")
        s.rail(((mx0+0.1,pv+0.2),(mx1-0.1,pv+0.2)),3.72,4.62,n=38)
        s.rail(((mx0+0.1,pv+0.2),(-3.3,pv+0.2)),0.42,1.2,n=13)
        s.rail(((-0.7,pv+0.2),(mx1-0.1,pv+0.2)),0.42,1.2,n=13)
    else:
        for u in (-7.7,-4.9,-2,0.9,3.7):
            s.column(u,-22.9,0,3.35,r=0.13,mat="trim")
            s.column(u,-22.9,3.6,6.55,r=0.11,mat="trim")
        s.rail(((-7.9,-22.9),(3.9,-22.9)),3.65,4.55,n=22)
        s.rail(((-7.9,-22.9),(-3.4,-22.9)),0.25,1.05,n=9)
        s.rail(((-0.6,-22.9),(3.9,-22.9)),0.25,1.05,n=9)
    # five-bay sides; east chimney + enclosed entrance checked against
    # east photo: entrance in bay 2 from rear-ish, chimney just north
    for u in (mx0,mx1):
        for v in (-17.5,-13.5,-9.5,-5.5,-1.5):
            s.win(((u,v-0.48),(u,v+0.48)),0.5,0.92,1.25,3.05,"rect")
            s.win(((u,v-0.48),(u,v+0.48)),0.5,0.92,4.35,6.25,"rect")
    if fix:
        s.dormer(1.9,-10,"E",7.7,w=1.3,h=1.6,depth=2.2)
        s.dormer(-5.9,-10,"W",7.7,w=1.3,h=1.6,depth=2.2)
        s.box(mx1,mx1+1.7,-8.5,-5.5,0,3.1,"wall")
        s.roof_shed_u(mx1,mx1+1.7,-8.5,-5.5,3.55,3.05,over=0.2)
        s.win(((mx1+1.7,-7.6),(mx1+1.7,-6.4)),0.5,1.0,0.3,2.6,"door")
        s.chimney(mx1+0.35,-11,0,9.0,w=0.85,mat="trim")
        s.chimney(-2,-3,9.2,11.3,w=0.8,mat="wall")
        s.win(((6.35,5.55),(6.35,6.45)),0.5,0.8,3.8,4.8,"rect")
        # large rear-range windows east + north (east-side photo)
        for v in (2.0,):  # exposed east strip south of shed addition
            s.win(((rx1,v-0.85),(rx1,v+0.85)),0.5,1.6,1.15,3.45,"rect")
        for u in (-5,-2,1,4):
            s.win(((u-0.85,rv1),(u+0.85,rv1)),0.5,1.6,1.15,3.45,"rect")
        for v in (4.2,7.2,10.0):
            s.win(((8.3,v-0.75),(8.3,v+0.75)),0.5,1.4,1.0,2.9,"rect")
        for v in (4,7.5):
            s.win(((rx0,v-0.55),(rx0,v+0.55)),0.5,1.05,1.2,3.2,"rect")
    else:
        s.dormer(2.6,-10,"E",7.6,w=1.3,h=1.6,depth=2.2)
        s.dormer(-6.6,-10,"W",7.6,w=1.3,h=1.6,depth=2.2)
        s.box(4,5.6,-8.5,-5.5,0,3.1,"wall")
        s.roof_shed_u(4,5.6,-8.5,-5.5,3.55,3.05,over=0.2)
        s.chimney(4.35,-11,0,8.6,w=0.85,mat="trim")
        s.chimney(-2,-3,8.6,10.4,w=0.8,mat="wall")
        for u in (-6,-2.5,1,4.5,7):
            s.win(((u-0.65,11.6),(u+0.65,11.6)),0.5,1.25,1.5,3.6,"rect")
        for v in (4,7.5):
            s.win(((8.6,v-0.8),(8.6,v+0.8)),0.5,1.55,1.5,3.6,"rect")
            s.win(((-8.6,v-0.55),(-8.6,v+0.55)),0.5,1.05,1.5,3.6,"rect")
    if stage<3: return s
    # 3 materials: stone foundation band, corner boards, eave trim,
    # gable sidelights
    s.band(mx0,mx1,-21,1,0,0.8,mat="trim",off=0.1)
    s.band(rx0,rx1,1,rv1,0,0.7,mat="trim",off=0.09)
    if fix:
        s.band(6.5,8.3,3,11.2,0,0.6,mat="trim",off=0.08)
    s.band(mx0,mx1,-21,1,EAVE-0.35,EAVE,mat="trim",off=0.12)
    for u in (mx0,mx1):
        s.box(u-0.16,u+0.16,-21.16,-20.84,0,EAVE,"trim")
    for u in (-3.35,-0.65):
        s.win(((u-0.28,-21),(u+0.28,-21)),0.5,0.5,7.7 if fix else 7.6,9.6 if fix else 9.2,"rect")
    s.steps(((-3,pv),(-1,pv)),0.5,w=2.2,top=0.38 if fix else 0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Two-story hotel; eave 6.9 m, steepened front-gable ridge 11.0 m, chimney 11.3 m from photos (see README).")

if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    # stages 1-3 retained as judged; candidate = stage-5 fix round.
    # Garden Spot Pavilion queued separately on its own footprint.
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"pending-rejudge after stage-5 fix; footprint too-big (merged outline)"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
