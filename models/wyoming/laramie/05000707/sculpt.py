#!/usr/bin/env python3
"""Storey Gymnasium, 2811 House Ave., Cheyenne (05000707).
Evidence: NPS nomination Section 7 + Photos PDF viewed 2026-12-31 (SW front,
NE rear + SE side, NE rear + NW side). Tall two-story red brick gym (1950),
overall 180 ft E-W x 240 ft N-S, flat roof, low terra-cotta-capped brick
parapet, regularly spaced multiple glass-block panels high in the walls,
protruding horizontal brick bands; surrounded on three sides (not south)
by one-story flat-roofed brick components with terra-cotta parapet/water
table and darker brick below; main entrance centered west (SW in the
rotated Cheyenne grid) with enclosed entry, three sets of twin-leaf steel
doors with transoms, canted flanking walls, flat canopy; ground four-light
steel windows; north one-story component with brick pilasters capped in
concrete and glass-block bays; south side small two-light windows above
first floor and brick-filled indentations; east/rear tall rectangular
brick chimney, taller central stage component, twin-leaf + pedestrian
doors, overhead garage door in north component.
Match: top candidate named 'Storey Gym', point-in-footprint, name-sim
0.77; footprintProblem: none (checked). Frame u NE / v NW (ANG 26, the
Cheyenne grid); front is the v-min (SW) face, rear/stage v-max (NE),
north component u-min, south side u-max. Origin = footprint ring
vertex-mean, never NRHP point. Stage 1 massing, 2 openings, 3 materials;
candidate = stage 3. No generator, no photo textures, no Mapillary.
Pending judge, publishable false."""
FOOTPRINTS=[{'gersId': '8ec4c009-8262-42bb-9235-14f0cf6ebb42', 'version': 2, 'outline': [[-104.8185532, 41.1457114], [-104.819115, 41.1455044], [-104.8190414, 41.1453913], [-104.8190506, 41.1453879], [-104.8189888, 41.1452931], [-104.8190306, 41.1452776], [-104.8189975, 41.1452268], [-104.8189851, 41.1452314], [-104.8189401, 41.1451623], [-104.8188849, 41.1450777], [-104.8188964, 41.1450734], [-104.8188627, 41.1450216], [-104.8188246, 41.1450357], [-104.8187559, 41.1449302], [-104.8187271, 41.1449408], [-104.8186707, 41.1449617], [-104.8186675, 41.1449567], [-104.8182622, 41.1451059], [-104.8182659, 41.1451117], [-104.8181694, 41.1451471], [-104.8182236, 41.1452308], [-104.8182845, 41.145325], [-104.8182495, 41.1453378], [-104.8183245, 41.1454536], [-104.8183578, 41.1454414], [-104.8184185, 41.1455352], [-104.8184259, 41.1455325], [-104.8184786, 41.1456138], [-104.8184876, 41.1456105], [-104.8185532, 41.1457114]]}]
REF="05000707"; NAME="Storey Gymnasium"
GERS="8ec4c009-8262-42bb-9235-14f0cf6ebb42"
ANG=26; EAVE=11.2; TOTAL=17.0
WALL=[0.84, 0.52, 0.38, 1]; ROOF=[0.28, 0.26, 0.24, 1]; ACCENT=[0.78, 0.84, 0.76, 1]
TEXTURE="brick"
HEIGHT_NOTE="Tall two-story gym block eave 11.2 m estimated from photos (footprint height 4.82 m is the one-story components); rear stage 13.0 m, east chimney 17.0 m; documented plan 180x240 ft."
ANCHOR=(-104.8186531, 41.1452631)
WKB="0103000000010000001e0000005002f62c63345ac0c3d3d0aba69244406f2a52616c345ac049b65fe39f9244407cc49e2c6b345ac0bc4f9f2e9c9244403a3135536b345ac0f8dd19129c92444094f2ff4f6a345ac0d06adcf698924440175b52ff6a345ac0b26bd674989244405e807d746a345ac05a40b2ca96924440531a7b406a345ac018ad48f19692444083b8bc8369345ac05b8ea1ad949244400c2c369c68345ac08070f4e791924440fa3372cc68345ac08042e2c391924440831a193f68345ac0579b5a1190924440428a4b9f67345ac05120a287909244400d7a257f66345ac0f399a2128d92444055b6590666345ac094ed8d6b8d92444061acca1965345ac01756e01a8e92444014b35e0c65345ac005ebeef08d92444065236b685e345ac0737a83d492924440a6fbef775e345ac02ce22a0593924440a1e52fe35c345ac0fccd1f2e949244402fb484c65d345ac09b2f40ec96924440b894f3c55e345ac0462575029a924440f99d26335e345ac0b1efd46d9a924440ff40b96d5f345ac0f18a3b399e9244404cdb64f95f345ac0033ee4d29d92444040fcfcf760345ac05a35bee5a0924440c2ac061761345ac0a80018cfa092444075de10f461345ac0536c1679a39244409e8bd01962345ac023ba675da39244405002f62c63345ac0c3d3d0aba6924440"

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
def frange(a,b,st):
    x=a
    while x<b: yield x; x+=st
def Wv(s,u,v,w,h0,h1,out=1,kind="rect",mat="accent"):
    seg=((u+w/2,v),(u-w/2,v)) if out>0 else ((u-w/2,v),(u+w/2,v))
    s.win(seg,0.5,w,h0,h1,kind,mat=mat)
def Wu(s,u,v,w,h0,h1,out=1,kind="rect",mat="accent"):
    seg=((u,v+w/2),(u,v-w/2)) if out>0 else ((u,v-w/2),(u,v+w/2))
    s.win(seg,0.5,w,h0,h1,kind,mat=mat)

BASE=[(29.3,40.9),(-23.1,40.9),(-23.0,27.0),(-23.8,15.3),(-27.7,15.3),(-27.7,9.1),
 (-26.5,0.5),(-26.4,-9.9),(-27.5,-16.3),(-23.9,-16.3),(-23.9,-29.3),(-15.9,-29.9),
 (21.8,-30.0),(30.8,-29.3),(30.8,-19.0),(34.0,-7.4),(34.0,6.9),(30.9,6.9),
 (30.9,18.4),(30.1,28.4),(29.3,28.4)]
GYM=(-20,27,-19,25); STAGE=(-10,16,25,40.5)
def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    # Stage 1: one-story perimeter components on the outline, tall gym
    # block inset, taller rear stage component, rear chimney.
    s.prism(BASE,0,4.3,mat="wall",cap="roof")
    s.prism([(GYM[0],GYM[2]),(GYM[1],GYM[2]),(GYM[1],GYM[3]),(GYM[0],GYM[3])],0,11.2,mat="wall",cap="roof")
    s.prism([(STAGE[0],STAGE[2]),(STAGE[1],STAGE[2]),(STAGE[1],STAGE[3]),(STAGE[0],STAGE[3])],0,13.0,mat="wall",cap="roof")
    s.box(22.8,25.2,30.5,32.9,0,17.0,"wall")
    if stage<2: return s
    # Stage 2: glass-block panels high in gym walls (front/south/north).
    for u in range(-16,25,4): Wv(s,u,GYM[2],2.4,8.5,10.5,out=-1)
    for v in range(-14,22,4): Wu(s,GYM[1],v,2.4,8.5,10.5,out=1)
    for v in range(-14,22,4): Wu(s,GYM[0],v,2.4,8.5,10.5,out=-1)
    for u in range(-6,14,4): Wv(s,u,STAGE[3],2.2,9.5,11.8,out=1)
    # South side: small two-light row above first floor + indentations.
    for v in frange(-15,23,3.8): Wu(s,GYM[1],v,1.1,4.9,6.1,out=1)
    # Front (SW): enclosed entry, 3 twin-leaf door sets, canopy, windows.
    s.box(-3,13,-29.6,-27.4,0,4.6,"wall")
    for u in (0,5,10): Wv(s,u,-29.6,3.4,0.2,3.8,out=-1,kind="door")
    s.box(-4.5,14.5,-31.4,-27.2,4.55,4.9,"trim")
    for u in list(frange(-19,-5,3.5))+list(frange(16,29,3.5)):
        Wv(s,u,-29.5,1.8,1.1,3.2,out=-1)
    # North one-story component: pilasters, glass-block bays, 3 doors.
    for v in frange(-13,26,5.2):
        s.box(-24.4,-23.7,v-0.45,v+0.45,0,4.3,"wall")
        s.box(-24.55,-23.55,v-0.6,v+0.6,4.3,4.6,"trim")
        Wu(s,-23.9,v+2.6,2.8,1.2,3.6,out=-1)
    for v in (-8,6,20): Wu(s,-23.9,v,1.1,0.1,2.6,out=-1,kind="door")
    # Rear (NE): stage doors, garage door in north component, windows.
    for u in (-14,20): Wv(s,u,40.9,2.2,0.1,3.0,out=1,kind="door")
    Wv(s,-19,40.9,3.6,0.1,3.4,out=1)
    for u in frange(-20,28,5.5): Wv(s,u,40.9,1.8,1.2,3.2,out=1)
    if stage<3: return s
    # Stage 3: terra-cotta parapet caps, water table, horizontal brick
    # bands on the gym, darker base band on one-story components.
    s.band(GYM[0],GYM[1],GYM[2],GYM[3],10.85,11.25,mat="trim",off=0.14)
    s.band(STAGE[0],STAGE[1],STAGE[2],STAGE[3],12.65,13.05,mat="trim",off=0.14)
    for h in (3.0,5.6,8.0):
        s.band(GYM[0],GYM[1],GYM[2],GYM[3],h,h+0.28,mat="trim",off=0.09)
    s.band(-23.9,30.8,-29.5,28.4,4.0,4.35,mat="trim",off=0.12)
    s.band(-23.9,30.8,-29.5,28.4,0.75,1.05,mat="trim",off=0.1)
    s.band(-23.9,30.8,-29.5,28.4,0,0.75,mat="roof",off=0.06)
    if stage<5: return s
    # Stage 5 fix (judge 3.3): west front rebuilt centred and legible.
    # In this frame west = u-min (SW) long face, north = v-max (NW),
    # south = v-min (SE), rear/east = u-max (NE). The stage-2 entry on
    # the south face is roofed over dark so no pale canopy floats there.
    s.box(-4.7,14.7,-31.6,-27.0,4.5,5.0,"roof")
    # Enclosed entry projection with canted flanking walls, centred on
    # the gym (v centre 3), three twin-leaf door sets with transoms,
    # flat canopy attached over them with a pale fascia.
    s.box(-26.2,-23.6,-3.8,9.8,0,4.7,"wall")
    s.prism([(-26.2,-3.8),(-23.6,-6.6),(-23.6,-3.8)],0,4.7,mat="wall",cap="roof")
    s.prism([(-26.2,9.8),(-23.6,12.6),(-23.6,9.8)],0,4.7,mat="wall",cap="roof")
    for v in (-0.5,2.8,6.1):
        s.box(-26.5,-26.15,v-1.6,v+1.6,0.05,4.0,"trim")
        s.box(-26.62,-26.45,v-1.38,v+1.38,0.12,3.25,"accent")
        s.box(-26.62,-26.45,v-1.38,v+1.38,3.35,3.9,"accent")
        s.box(-26.68,-26.6,v-0.07,v+0.07,0.12,3.9,"trim")
        s.box(-26.68,-26.6,v-1.38,v+1.38,1.65,1.78,"trim")
    s.box(-28.1,-23.3,-5.2,11.2,4.6,5.0,"roof")
    s.box(-28.2,-27.85,-5.2,11.2,4.15,5.05,"trim")
    s.box(-26.35,-26.1,-4.3,10.3,3.95,4.35,"trim")
    s.box(-28.1,-23.3,-5.2,-4.95,4.3,5.0,"trim")
    s.box(-28.1,-23.3,10.95,11.2,4.3,5.0,"trim")
    # Continuous rhythmic glass-block band high in the gym walls:
    # west, south and north faces plus the rear stage face, with pale
    # mullion divisions so it reads as multiple panels, not windows.
    s.box(-20.4,-20.05,-17.5,23.5,8.35,10.65,"accent")
    s.box(-18.5,25.5,-19.4,-19.05,8.35,10.65,"accent")
    s.box(-18.5,25.5,25.05,25.4,8.35,10.65,"accent")
    s.box(-8.5,14.5,40.55,40.9,9.35,11.65,"accent")
    for v in frange(-17.5,24,3.4):
        s.box(-20.48,-20.38,v-0.09,v+0.09,8.35,10.65,"trim")
    for u in frange(-18.5,26,3.4):
        s.box(u-0.09,u+0.09,-19.48,-19.38,8.35,10.65,"trim")
        s.box(u-0.09,u+0.09,25.38,25.48,8.35,10.65,"trim")
    s.box(-20.48,-20.38,-17.5,23.5,9.42,9.58,"trim")
    s.box(-18.5,25.5,-19.48,-19.38,9.42,9.58,"trim")
    # Ground-floor four-light window rhythm flanking the west entry.
    for v in list(frange(-15,-7.5,3.5))+list(frange(14,25,3.5)):
        s.box(-24.2,-23.85,v-0.95,v+0.95,1.05,3.35,"accent")
        s.box(-24.28,-24.18,v-0.06,v+0.06,1.05,3.35,"trim")
        s.box(-24.28,-24.18,v-0.95,v+0.95,2.14,2.26,"trim")
    # South two-light row just above the first floor (v-min gym face).
    for u in frange(-16,24,3.8):
        s.box(u-0.55,u+0.55,-19.35,-19.05,4.9,6.15,"accent")
    # North one-story component (v-max): concrete-capped brick
    # pilasters with glass-block bays between, three pedestrian doors.
    for u in frange(-20,27,5.4):
        s.box(u-0.5,u+0.5,40.85,41.35,0,4.3,"wall")
        s.box(u-0.65,u+0.65,40.8,41.45,4.3,4.62,"trim")
        s.box(u+1.15,u+4.25,40.9,41.18,1.15,3.65,"accent")
    for u in (-14,2,18):
        s.box(u-0.6,u+0.6,40.9,41.2,0.05,2.7,"accent")
    # Strengthened protruding bands, terra-cotta parapet caps and
    # darker water-table base; brighter brick is in WALL above.
    for h in (3.0,5.6,8.0):
        s.band(GYM[0],GYM[1],GYM[2],GYM[3],h,h+0.34,mat="trim",off=0.2)
    s.band(GYM[0],GYM[1],GYM[2],GYM[3],10.8,11.3,mat="trim",off=0.24)
    s.band(STAGE[0],STAGE[1],STAGE[2],STAGE[3],12.6,13.1,mat="trim",off=0.24)
    s.band(-23.9,30.8,-29.5,28.4,3.95,4.4,mat="trim",off=0.22)
    s.band(-23.9,30.8,-29.5,28.4,0,0.85,mat="roof",off=0.16)
    s.band(-23.9,30.8,-29.5,28.4,0.85,1.12,mat="trim",off=0.18)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,HEIGHT_NOTE)
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    # Final script builds the stage-5 candidate only; rounds/stage-1..3
    # on disk are the judged rounds and are not rewritten.
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
