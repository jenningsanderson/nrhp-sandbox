#!/usr/bin/env python3
"""Ramshorn Dude Ranch Lodge, SE corner of park 2.5 mi NW of Kelly,
Moose (98001041). Only the lodge is nominated; Teton Science School
campus buildings around it are not modelled.
Evidence read/seen: NPS nomination Section 7 + continuation pp.1-3
+ Photos (1995: view SE to north component/stone fireplace, view
SWS, west front, south gable with solar collector, interiors),
fetched cache-first paced to shared Wyoming NPS cache 2026-12-31.
Ca.1935 log lodge on concrete-wall foundation, irregular footprint:
two 1.5-story side-gabled components (central slightly higher than
south) plus 1-story side-gabled north library/lounge offset west,
its west roof slope continuing the central slope; saddle-notched
logs, cement daubing/lath stops, flush log ends, wood-shingle gable
roofs, enclosed eaves, large exterior cut/coursed limestone
fireplace in north wall, exterior stone chimney in central south
wall (mostly hidden by south component), shed-roof eyebrow dormer
in west slope of south component, recessed west front porch (log
columns, tongue-and-groove deck) offset north in central component
with entries to central and north components, rear east entry under
open gable on pole columns. Historic 3/6-light hopper, paired
6-light casement, 6x6 and 6x6x6 sliding-sash windows, 5-in white
butt-joint trim with triangular-cut upper members; south gable
half-story paired casements + emergency ladder + solar collector.
Match: supplied top candidate f8e936d0 (65.0 m2, dist 0.7 m) is a
small cabin south of the lodge and 3ace3ea7 'Dining Lodge' west is
the moved Hunter-Hereford residence/dining room, NOT this lodge.
Local Overture extract (2026-12-16.0) search found named 'Main
Lodge' b9abef8d v2 (OSM+Microsoft ML, height 6.11 m) about 57 m
north of the NRHP point: stepped outline 12.4 m wide south/central
block + 10.2 m wide north block offset west, 30.0 m N-S overall,
exactly the three-component plan. That footprint is used.
footprintProblem: wrong-building (supplied match; reassigned named
footprint identity firm). Local frame u east, v north; origin =
footprint ring vertex-mean, never NRHP point.
Stage 5 fix (judge stage 3, mean 3.00): two flat pale solar panels
tight to the south wall, open recessed porch with legible log
columns/deck/both entries, flattened eyebrow dormer, separated
three roof components, stone-mass chimneys with coursing.
No arguments; writes candidate.gltf (=rounds/stage-5.gltf).
No generator, no photo textures, no Mapillary, no Overpass.
PENDING-JUDGE (re-judge), publishable false."""
FOOTPRINTS=[{'gersId': 'b9abef8d-55c8-420e-a64d-eb6a0fe553cc', 'version': 2, 'outline': [[-110.597099, 43.6701421], [-110.5969447, 43.6701415], [-110.5969435, 43.6703225], [-110.5969993, 43.6703227], [-110.5969987, 43.6704125], [-110.5971252, 43.670413], [-110.5971255, 43.6703585], [-110.5971259, 43.6703043], [-110.5970979, 43.6703042], [-110.597099, 43.6701421]]}]
import sys
from pathlib import Path
REF="98001041"; NAME="Ramshorn Dude Ranch Lodge"
GERS="b9abef8d-55c8-420e-a64d-eb6a0fe553cc"
ANG=0; EAVE=4.3; TOTAL=6.5
WALL=[0.38,0.29,0.20,1]; ROOF=[0.42,0.36,0.30,1]; ACCENT=[0.16,0.19,0.22,1]
TEXTURE="clapboard"  # horizontal log coursing
ANCHOR=(-110.5970511, 43.6703024)
WKB="0103000000010000000a0000005b5eb9de36a65bc01d966137c7d5454050018b5734a65bc0a0185932c7d54540d383825234a65bc0f0a2af20cdd54540084f8d3c35a65bc01a225d22cdd545404a10093a35a65bc0302aa913d0d5454084679d4c37a65bc019e8da17d0d54540e486df4d37a65bc03d0cad4eced545400d068d4f37a65bc0206f0388ccd54540a8401cda36a65bc08baf2c87ccd545405b5eb9de36a65bc01d966137c7d54540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Outline local: south/central x[-3.85,8.64], north x[-6.01,4.21]
# offset west, y[-17.72,12.23] south to north.
SOUTH=(-3.85,8.64,-17.72,-8.5); CENT=(-3.85,8.64,-8.5,2.25)
NORTH=(-6.01,4.21,2.25,12.23)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(1.0,-2.0)
    # Massing: three side-gabled components, ridges N-S,
    # central highest, north 1-story offset west.
    s.walls(*SOUTH,0,3.9); s.roof_gable(*SOUTH,3.9,6.05,axis="v",over=0.45)
    s.walls(*CENT,0,EAVE); s.roof_gable(*CENT,EAVE,6.45,axis="v",over=0.65)
    s.walls(*NORTH,0,3.25); s.roof_gable(*NORTH,3.25,5.35,axis="v",over=0.38)
    # exterior limestone fireplace/chimney, north wall
    cu,cv=-0.9,12.62
    # Large cut/coursed limestone fireplace: broad tapered stone
    # mass down the north wall (roof-mat stone + trim/accent
    # coursing; trim alone reads as a pale cap), slab cap on top.
    for w,d,h0,h1 in [(2.65,1.05,0,2.0),(2.25,0.95,2.0,4.2),(1.75,0.85,4.2,6.12)]:
        s.box(cu-w/2,cu+w/2,cv-d/2,cv+d/2,h0,h1,"roof")
    for k in range(11):
        h=0.5+k*0.52; w=2.65-0.085*k; d=1.05-0.02*k
        s.box(cu-w/2,cu+w/2,cv+d/2,cv+d/2+0.06,h,h+0.08,"trim" if k%2 else "accent")
    s.box(cu-0.98,cu+0.98,cv-0.55,cv+0.55,6.12,6.38,"trim")
    # Central south stone chimney, same stone treatment, full mass
    # at the south/central junction (mostly hidden by south block).
    for w,h0,h1 in [(1.45,3.4,4.8),(1.25,4.8,6.28)]:
        s.box(5.5-w/2,5.5+w/2,-8.5-w/2,-8.5+w/2,h0,h1,"roof")
    for k in range(5):
        h=3.85+k*0.52
        s.box(4.82,6.18,-7.82,-7.76,h,h+0.08,"trim" if k%2 else "accent")
    s.box(4.78,6.22,-9.22,-7.78,6.28,6.46,"trim")
    s.cyl(2.4,7.5,0.09,5.0,5.9,mat="accent")        # stovepipe/vents
    s.cyl(2.4,-3.0,0.09,5.9,6.7,mat="accent")
    # Openings/features.
    # West front: north 3 sliding, central casement pairs + hoppers,
    # south half-story hoppers; recessed porch at central north end.
    nw=((NORTH[0],NORTH[3]),(NORTH[0],NORTH[2]))
    for t in (0.22,0.5,0.78): s.win(nw,t,1.45,1.15,2.5)
    cw=((CENT[0],CENT[3]),(CENT[0],CENT[2]))
    for t in (0.42,0.62): s.win(cw,t,1.7,1.15,2.5)      # casement pairs
    s.win(cw,0.82,0.85,1.5,2.35)
    for t in (0.38,0.58,0.78): s.win(cw,t,0.85,3.55,4.15)  # half hoppers
    sw=((SOUTH[0],SOUTH[3]),(SOUTH[0],SOUTH[2]))
    for t in (0.35,0.62): s.win(sw,t,0.85,3.3,3.9)
    # Recessed porch, opened up: pale deck, cheek walls, porch roof
    # slab, three fat log columns, and both entries as solid plank
    # doors with pale trim frames (no dark slot, no glazed cross).
    s.box(CENT[0]-1.35,CENT[0]+0.05,0.0,2.4,0,0.30,"trim")       # deck
    s.box(CENT[0]-1.30,CENT[0]+0.02,2.23,2.41,0.30,3.22,"wall")  # N cheek only
    s.box(CENT[0]-1.45,CENT[0]+0.10,-0.05,2.45,3.22,3.44,"roof")  # porch roof
    for v in (0.22,1.20,2.18):
        s.column(CENT[0]-1.18,v,0.30,3.22,r=0.21,mat="wall")      # log columns
    # entry 1: west wall of central component (solid plank + frame)
    s.box(CENT[0]-0.10,CENT[0]+0.04,0.62,1.78,0.28,2.58,"trim")
    s.box(CENT[0]-0.20,CENT[0]-0.08,0.72,1.68,0.36,2.50,"roof")
    for h in (0.62,1.42,2.22):
        s.box(CENT[0]-0.27,CENT[0]-0.19,0.72,1.68,h-0.08,h+0.08,"roof")
    # entry 2: south wall of north component, inside the porch
    s.box(CENT[0]+0.55,CENT[0]+1.65,CENT[3]-0.04,CENT[3]+0.10,0.28,2.58,"trim")
    s.box(CENT[0]+0.65,CENT[0]+1.55,CENT[3]-0.16,CENT[3]-0.03,0.36,2.50,"roof")
    for h in (0.62,1.42,2.22):
        s.box(CENT[0]+0.65,CENT[0]+1.55,CENT[3]-0.23,CENT[3]-0.15,h-0.08,h+0.08,"roof")
    # Eyebrow dormer flattened into the west slope of the south
    # component: low wide front, shallow shed cap merging upslope,
    # wide low window band (not a protruding box).
    s.box(-3.35,-1.70,-14.35,-11.85,4.28,4.66,"wall")
    s.roof_shed_u(-3.50,-1.45,-14.50,-11.70,4.62,5.30,over=0.10)
    s.box(-3.48,-3.34,-14.05,-12.15,4.36,4.70,"trim")
    s.box(-3.56,-3.46,-13.92,-12.28,4.40,4.66,"accent")
    for v in (-13.55,-13.10,-12.65):
        s.box(-3.60,-3.54,v-0.035,v+0.035,4.40,4.66,"trim")
    # East rear: north 3 sliding, central door + 3 sliding + half
    # hoppers, south sliding; open-gable rear porch on pole columns.
    ne=((NORTH[1],NORTH[2]),(NORTH[1],NORTH[3]))
    for t in (0.22,0.5,0.78): s.win(ne,t,1.45,1.15,2.5)
    ce=((CENT[1],CENT[2]),(CENT[1],CENT[3]))
    s.win(ce,0.42,1.05,0.25,2.45)
    for t in (0.60,0.74,0.88): s.win(ce,t,1.25,1.15,2.5)
    for t in (0.25,0.45,0.65,0.85): s.win(ce,t,0.8,3.55,4.15)
    s.win(((SOUTH[1],SOUTH[2]),(SOUTH[1],SOUTH[3])),0.5,1.4,1.15,2.5)
    for v in (-4.6,-2.2): s.column(CENT[1]+1.35,v,0,2.85,r=0.12,mat="wall")
    s.roof_gable(CENT[1]-0.1,CENT[1]+1.7,-4.9,-1.9,2.85,3.75,axis="u",over=0.25)
    s.steps(ce,0.42,w=1.6,top=0.3,n=2)
    # North component north wall is fireplace only; central north
    # exposure east of it: ground sliding + two half hoppers.
    cn=((CENT[0],CENT[3]),(CENT[1],CENT[3]))
    s.win(cn,0.82,1.4,1.15,2.5)
    s.win(cn,0.70,0.8,3.55,4.15); s.win(cn,0.94,0.8,3.55,4.15)
    # South gable: ground hopper W, modern window centre, 6x6x6 E,
    # half-story paired casements, ladder, solar collector.
    sg=((SOUTH[1],SOUTH[2]),(SOUTH[0],SOUTH[2]))
    s.win(sg,0.82,0.9,1.5,2.3); s.win(sg,0.52,1.5,1.25,2.35)
    s.win(sg,0.16,1.9,1.1,2.45)
    for t in (0.36,0.64): s.win(sg,t,1.15,4.15,5.05)
    for du in (-0.28,0.28):
        s.box(4.15+du-0.05,4.15+du+0.05,SOUTH[2]-0.22,SOUTH[2]-0.08,0.1,4.2,"accent")
    for k in range(10):
        s.box(3.87,4.43,SOUTH[2]-0.22,SOUTH[2]-0.08,0.35+k*0.4,0.45+k*0.4,"accent")
    # Fiberglass solar collector: two flat pale panels tight to the
    # east half of the south wall (0.09 m proud), framed, beneath
    # the half-story casements; emergency ladder stands in front.
    for u0,u1 in [(2.65,5.45),(5.65,8.35)]:
        s.box(u0-0.07,u1+0.07,SOUTH[2]-0.10,SOUTH[2]-0.02,0.52,1.68,"accent")
        s.box(u0,u1,SOUTH[2]-0.13,SOUTH[2]-0.04,0.60,1.60,"trim")
        s.box((u0+u1)/2-0.04,(u0+u1)/2+0.04,SOUTH[2]-0.15,SOUTH[2]-0.12,0.60,1.60,"accent")
    # Materials: concrete foundation, log-course lines,
    # flush corner stacks, enclosed-eave fascia bands.
    for r,h in [(SOUTH,3.9),(CENT,EAVE),(NORTH,3.25)]:
        s.band(*r,0,0.42,mat="trim",off=0.09)
        k=1
        while 0.48*k<h-0.25:
            s.band(*r,0.48*k,0.48*k+0.07,mat="accent",off=0.03); k+=1
        s.band(*r,h-0.24,h,mat="accent",off=0.14)
        for u in (r[0],r[1]):
            for v in (r[2],r[3]):
                s.box(u-0.18,u+0.18,v-0.18,v+0.18,0,h,"wall")
    # Component separation: ridge caps + dark junction step strips
    # at the south/central and central/north breaks, both fronts.
    for r,ridge in [(SOUTH,6.05),(CENT,6.45),(NORTH,5.35)]:
        um=(r[0]+r[1])/2
        s.box(um-0.13,um+0.13,r[2]-0.3,r[3]+0.3,ridge-0.04,ridge+0.10,"accent")
    for v,h in [(-8.5,3.9),(2.25,4.3)]:
        for u in (SOUTH[0],SOUTH[1]):
            s.box(u-0.10,u+0.10,v-0.09,v+0.09,0.42,h,"accent")
    # protruding joist ends dividing south gable half-story
    for k in range(9):
        u=-3.2+k*1.45
        s.box(u-0.11,u+0.11,SOUTH[2]-0.34,SOUTH[2]+0.05,3.55,3.78,"wall")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Overture Main Lodge height 6.11 m; modelled central ridge 6.45 m, south 6.05 m, north 5.35 m, limestone chimney cap 6.38 m, eaves 3.25-4.3 m photo-estimated.")
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC,build().B.g,HERE,"candidate",
        extras={"stage":5,"status":"pending-judge","footprintProblem":"wrong-building",
                "heldReason":"stage-5 fix pending re-judge; supplied candidate wrong cabin, reassigned to named Main Lodge footprint; anchor unverified"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
