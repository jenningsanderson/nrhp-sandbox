#!/usr/bin/env python3
"""Honokaa People's Theatre (15000684). Evidence: two-story clapboard
Classical Revival false-front theatre (1930), 50x134 ft rectangular
footprint, three-bay symmetric facade (20/12/20 ft bays) with pilasters,
stepped parapet lettered HONOKAA PEOPLE'S THEATRE 1930, flat metal canopy
projecting 7 ft between stories, recessed center entry, paired display
windows with transoms/kick plates in side bays, two 1/1 double-hung
windows per bay above, corrugated-metal front-facing gable roof with
louvered monitor over auditorium, corrugated side walls, elevated stage
roof at rear. Photos #1-#3 in nomination Text PDF viewed (Photos PDF is
a placeholder); pale blue-white facade, blue doors/base in photos.
Local frame: u across facade (ESE), v to rear (NNE), front at v=-20.4.
Sculpt origin = footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "15000684"; NAME = "Honokaa People's Theatre"
GERS = "56a07b1b-c0a1-4440-9b6c-dbfaf81acd2a"
FOOTPRINTS=[
 {'gersId': '56a07b1b-c0a1-4440-9b6c-dbfaf81acd2a', 'version': 2, 'outline': [[-155.4675414, 20.0794629], [-155.4677002, 20.0795159], [-155.4678314, 20.0791697], [-155.4676726, 20.0791166], [-155.4675414, 20.0794629]]},
]
ANG = -20; EAVE = 7.6; TOTAL = 10.0
WALL = [0.82,0.88,0.85,1]; ROOF = [0.52,0.55,0.54,1]
ACCENT = [0.06,0.16,0.34,1]  # dark blue glass/doors/base
TEXTURE = "clapboard"
ANCHOR = (-155.4676864, 20.079316275)
WKB = "01030000000100000005000000d5d06119f66e63c0cdbe3cae57143440a5ea6866f76e63c013036e275b14344057618e79f86e63c08a552877441434408747872cf76e63c01a9249fc40143440d5d06119f66e63c0cdbe3cae57143440"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)

install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)

    # Massing / roof: footprint 17.6x40.8 m (nomination 15.2x40.8 m;
    # extra width retained as footprint envelope, facade bays corrected
    # to 20/12/20 ft proportion in stage 5). Side/rear corrugated walls
    # in grey-green "roof" material, clapboard facade in "wall".
    s.walls(-8.8,8.8,-20.4,20.4,0,EAVE,mat="roof",sides="NEW")
    # front wall segmented to leave a true recessed center entry
    s.seg((-8.8,-20.4),(-1.7,-20.4),0,EAVE,"wall")
    s.seg((1.7,-20.4),(8.8,-20.4),0,EAVE,"wall")
    s.seg((-1.7,-20.4),(1.7,-20.4),3.65,EAVE,"wall")
    # entry alcove: scored-concrete cheeks, set-back rear wall, ceiling
    s.seg((-1.7,-20.4),(-1.7,-18.9),0,3.65,"trim")
    s.seg((1.7,-18.9),(1.7,-20.4),0,3.65,"trim")
    s.seg((-1.7,-18.9),(1.7,-18.9),0,3.65,"wall")
    s.box(-1.7,1.7,-20.4,-18.9,3.55,3.65,"trim")
    s.box(-1.7,1.7,-20.4,-18.9,0,0.08,"trim")
    # corrugated gable roof, ridge front-to-rear, behind parapet
    s.roof_gable(-8.8,8.8,-20.4,20.4,EAVE,9.5,axis="v",over=0.55)
    # stepped false-front parapet, raised box = narrow 12 ft center bay
    s.box(-8.8,-2.0,-20.75,-20.25,EAVE,9.15,"wall")
    s.box(2.0,8.8,-20.75,-20.25,EAVE,9.15,"wall")
    s.box(-2.0,2.0,-20.75,-20.25,EAVE,9.85,"wall")
    # contrasting sign band on center parapet (lettering not modelled)
    s.box(-1.8,1.8,-20.84,-20.72,8.85,9.45,"accent")
    # louvered monitor over auditorium; peak reconciled to 10.0 m total
    s.box(-1.9,1.9,-6.0,13.0,8.95,9.75,"wall")
    s.roof_gable(-1.9,1.9,-6.0,13.0,9.75,10.0,axis="v",over=0.25)
    # elevated, separately-gabled rear stage block, clearly above main roof
    s.box(-6.5,6.5,15.5,20.4,EAVE,9.35,"wall")
    s.roof_gable(-6.5,6.5,15.5,20.4,9.35,10.0,axis="v",over=0.4)
    s.box(-6.6,6.6,15.35,15.55,EAVE,9.35,"trim")  # junction strip
    # 6x16 ft dressing-room projection behind stage
    s.box(-2.45,2.45,20.4,22.25,0,3.0,"roof")
    s.roof_shed_v(-2.45,2.45,20.4,22.25,3.3,3.0,over=0.25)

    # Openings / features
    front=((-8.8,-20.4),(8.8,-20.4))
    # paired display windows in each 20 ft side bay (bays -8.45..-2, 2..8.45),
    # dark glass, transoms above, paneled kick plates below
    for cu in (-6.75,-3.75,3.75,6.75):
        s.win(front,(cu+8.8)/17.6,2.3,0.75,3.15)
        s.win(front,(cu+8.8)/17.6,2.3,3.25,3.65)
        s.box(cu-1.15,cu+1.15,-20.56,-20.4,0.35,0.75,"trim")
    # recessed entry: paired bi-fold doors set back 1.5 m, glazed upper
    # panels + four-pane transom (door() transom + extra mullions)
    entry=((-1.7,-18.9),(1.7,-18.9))
    s.win(entry,0.5,2.6,0.08,2.7,"door")
    for u in (-0.65,0.65):
        s.box(u-0.035,u+0.035,-19.02,-18.9,2.76,3.31,"trim")
    # two 1/1 windows per bay, re-spaced in corrected 20/12/20 bays
    for cu in (-6.85,-3.65,-0.85,0.85,3.65,6.85):
        s.win(front,(cu+8.8)/17.6,1.05,4.55,6.75)
    # side walls: Hilo (east, +u) three low lobby windows near front;
    # one upper window per side near front; documented exit doors both
    # sides. No invented high auditorium windows (stage-5 deletion).
    east=((8.8,-20.4),(8.8,20.4)); west=((-8.8,20.4),(-8.8,-20.4))
    for t in (0.08,0.14,0.20):
        s.win(east,t,1.0,1.2,2.9)
    s.win(east,0.12,0.9,4.8,6.4)
    s.win(west,0.88,0.9,4.8,6.4)  # t from rear: near front
    for seg in (east,west):
        for t in (0.45,0.85):
            s.win(seg,t,1.7,0.1,2.6,"door")
    # rear: dressing-room projection door/windows on its rear face
    back=((2.45,22.25),(-2.45,22.25))
    s.win(back,0.5,1.1,0.1,2.4,"door")
    s.win(back,0.18,0.9,1.4,2.6)
    s.win(back,0.82,0.9,1.4,2.6)
    rear=((8.8,20.4),(-8.8,20.4))
    s.win(rear,0.15,1.0,1.4,2.6)
    s.win(rear,0.85,1.0,1.4,2.6)

    # Materials / refinement
    # four pilasters demarcating corrected 20/12/20 ft bays, pale trim
    for u in (-8.45,-2.0,2.0,8.45):
        s.box(u-0.42,u+0.42,-20.85,-20.15,0,9.15,"trim")
    # flat metal canopy projecting 7 ft between stories, full facade
    s.box(-8.8,8.8,-22.55,-20.3,3.72,3.92,"trim")
    s.box(-8.8,8.8,-22.6,-22.35,3.5,3.95,"trim")
    s.box(-8.8,8.8,-22.62,-22.58,3.5,3.62,"accent")
    # cornice/architrave below parapet (center narrowed to center bay)
    s.box(-8.95,8.95,-20.9,-20.2,7.25,7.62,"trim")
    s.box(-2.15,2.15,-20.9,-20.2,9.5,9.88,"trim")
    # blue base on facade only (not wrapping sides/rear)
    s.box(-8.8,8.8,-20.52,-20.35,0,0.35,"accent")
    # coming-attraction display cases on all four pilasters
    for u in (-8.45,-2.0,2.0,8.45):
        s.box(u-0.35,u+0.35,-20.95,-20.8,1.3,2.6,"accent")
        s.box(u-0.26,u+0.26,-21.0,-20.94,1.42,2.48,"trim")
    # monitor louvers: pale wood-slat bands (trim) with thin shadow slats
    for u in (-2.02,2.02):
        s.box(u-0.06,u+0.06,-5.6,12.6,9.15,9.65,"trim")
        for h in (9.28,9.42,9.56):
            s.box(u-0.08,u+0.08,-5.6,12.6,h,h+0.04,"roof")

    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 7.6 m / total 10.0 m parapet+monitor (photos/text); see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge"}))
