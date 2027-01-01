#!/usr/bin/env python3
"""Lincoln National Bank (219 Main St., Hamlin).
Evidence: c.1907 free-standing temple-front Classical Revival bank, rusticated cut sandstone blocks, front-gabled (east) moderately pitched terra-cotta roof with raking cornice, slightly overhanging eaves and wide cornice band, two zoned stories, symmetrical 3-bay east facade with central double entry + transom, tall first-floor windows with heavy stone jack arches/keystones, upper windows with heavy stone lintels/sills, full-height corner pilasters + bay pilasters with two molded capitals each, wide smooth string course between stories (former bank name remnants, lettering not modelled), 1/1 double-hung wood sash; south elevation 6 bays/7 pilasters, no first-floor openings, off-centre upper door to fire escape, basement window; north 6 bays, six first-floor windows + western side door with stoop/shed roof, six second-floor windows; rear west 2 windows+transom first floor, 2 smaller second, basement door/window; interior stone chimney in western roof slope + second chimney on rear ridgeline. Nomination Text read (Section 7); Photos PDF 1 page, exterior photos in Text PDF viewed (east front, west rear).
MATCH: Top candidate score 90.0, point-in-footprint, 196.6 m2, margin ~70 over next (LC Public Library 20.1, correctly not chosen); 219 Main St., narrow tall temple-front plan E-W. Accepted, high confidence.
Frame u at -11 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README."""
import math, sys
from pathlib import Path
REF="15000842"; NAME='Lincoln National Bank'; GERS="611f26c8-c3ad-4ed4-b062-89b43f4972e1"
ANG=-11; EAVE=8.6; TOTAL=11.4
WALL=[0.72, 0.6, 0.44, 1]; ROOF=[0.55, 0.28, 0.18, 1]; ACCENT=[0.2, 0.24, 0.27, 1]; TEXTURE="ashlar"
ANCHOR=(-82.10626886, 38.27641664)
FOOTPRINTS=[
 {'gersId': '611f26c8-c3ad-4ed4-b062-89b43f4972e1', 'version': 2, 'outline': [[-82.1063541, 38.2764647], [-82.1063755, 38.2763818], [-82.106141, 38.2763445], [-82.1061196, 38.2764275], [-82.1063541, 38.2764647]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ea526d81ce8654c0cd7ffe31632343401f662fdbce8654c0d51a947a60234340f1f09e03cb8654c0f9f6ae415f234340bcdddca9ca8654c0861bf0f961234340ea526d81ce8654c0cd7ffe3163234340",-82.10626886,38.27641664)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    # massing: temple-front stone block (u east to Main St, v north)
    s.walls(-8.4,12.6,-5.7,3.8,0,8.6)
    s.roof_gable(-8.4,12.6,-5.7,3.8,8.6,11.4,axis='u',over=0.4)  # front-gabled terra-cotta roof
    # openings/features
    W(((12.6,-5.7),(12.6,3.8)),[0.18,0.82],1.35,1.15,4.25)  # east tall first-floor windows, jack arches
    W(((12.6,-5.7),(12.6,3.8)),[0.5],1.7,0.55,3.35,'door')  # central double entry + transom
    W(((12.6,-5.7),(12.6,3.8)),[0.18,0.5,0.82],1.25,5.65,7.65)  # east upper windows
    ts=[(i+0.5)/6 for i in range(6)]
    W(((-8.4,3.8),(12.6,3.8)),ts,1.2,1.35,4.25)  # north six first-floor windows
    W(((-8.4,3.8),(12.6,3.8)),ts,1.15,5.65,7.65)  # north six second-floor windows
    W(((-8.4,3.8),(-5.2,3.8)),[0.5],1.1,0.55,3.0,'door')  # north-west side door
    W(((-8.4,-5.7),(12.6,-5.7)),[0.42],1.1,5.5,7.6,'door')  # south upper door to fire escape
    W(((8.0,-5.7),(12.6,-5.7)),[0.5],0.95,0.35,1.25)  # south basement window (east end)
    W(((-8.4,-5.7),(-8.4,3.8)),[0.3,0.7],1.25,1.35,4.25)  # rear west first-floor windows
    W(((-8.4,-5.7),(-8.4,3.8)),[0.3,0.7],1.05,5.65,7.45)  # rear smaller upper windows
    W(((-8.4,-5.7),(-8.4,3.8)),[0.5],1.0,0.2,2.3,'door')  # rear basement door
    # materials/refinement
    s.band(-8.4,12.6,-5.7,3.8,4.65,5.05,mat='trim',off=0.1)  # wide smooth string course
    s.band(-8.4,12.6,-5.7,3.8,8.05,8.6,mat='trim',off=0.12)  # wide cornice band / raking cornice read
    s.band(-8.4,12.6,-5.7,3.8,0,0.55,mat='trim',off=0.07)  # stone foundation/plinth
    for v in (-5.45,-2.55,0.65,3.55):  # east facade pilasters with capitals
        s.box(12.6,12.88,v-0.32,v+0.32,0,8.6,mat='trim')
        s.box(12.6,12.95,v-0.42,v+0.42,4.35,4.65,mat='trim'); s.box(12.6,12.95,v-0.42,v+0.42,7.75,8.05,mat='trim')
    for i in range(7):  # north/south seven pilasters, six bays
        u=-8.4+21.0*i/6
        s.box(u-0.3,u+0.3,3.8,4.05,0,8.6,mat='trim'); s.box(u-0.3,u+0.3,-5.95,-5.7,0,8.6,mat='trim')
    s.chimney(-5.5,-0.95,9.6,12.0,w=0.85)  # western-slope stone chimney
    s.chimney(-7.6,-0.95,10.4,12.2,w=0.8)  # rear ridgeline chimney
    s.steps(((12.6,-5.7),(12.6,3.8)),0.5,w=2.4,top=0.55,n=4)  # two stone steps read (4 tread approx.)
    s.box(-7.6,-5.0,3.8,5.0,0.45,0.65,mat='trim')  # north side-door stoop
    s.roof_shed_v(-7.7,-4.9,3.8,5.15,3.35,3.05,over=0.08)  # stoop shed roof
    s.box(-1.6,0.6,-6.7,-5.7,5.35,5.5,mat='accent')  # south fire-escape platform approx.
    s.rail(((-1.6,-6.65),(0.6,-6.65)),5.5,6.4,n=7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6 m / total 11.4 m (front gable ridge) from two tall zoned stories + photo proportion; Overture height 6.13 m not used as eave (below two-story stone facade in photos).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
