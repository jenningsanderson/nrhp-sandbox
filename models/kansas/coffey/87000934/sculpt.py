#!/usr/bin/env python3
"""Burlington Carnegie Free Library (87000934), 201 N. Third, Burlington.
Evidence: NPS nomination Section 7 + Photos PDF viewed. 1912 one-story red
brick Neo-Classical Carnegie library, 56 ft N-S x 36 ft E-W, rusticated
limestone raised foundation, ridge hipped roof (asphalt over pantiles),
three-bay west facade/rear, one bay deep, gable-roofed pedimented entry
pavilion projecting from facade center (double door, triangular-pane transom,
limestone lintel, 'Carnegie Free Library' entablature - lettering not
modelled, stone steps, lightposts on abutments), hipped rear center
extension, brick chimney on NE rear roof slope, paired 1/1 windows with
continuous limestone lintels on facade/rear bays, three single 1/1 on north
and south elevations, small foundation windows.
MATCH: nearest candidate 6f891a48 v4 score 22.2, dist 17.8 m, area 345.9 m2,
span 18.0x20.4 m (Microsoft ML) - assumptive <=25 m, identity_held: footprint
is oversize vs documented 11.0x17.1 m, so documented dimensions are modelled
inside it and footprint fit is flagged too-big for the judge.
Anchor = footprint ring vertex-mean. Frame: u east, v north, facade west (-u).
No procedural generator."""
import sys
from pathlib import Path
REF="87000934"; NAME="Burlington Carnegie Free Library"; GERS="6f891a48-723d-4561-b6af-f70137707915"
ANG=0.0; EAVE=5.2; TOTAL=6.9; W=11.0; D=17.1
WALL=[0.48,0.24,0.18,1]; ROOF=[0.34,0.32,0.30,1]; ACCENT=[0.18,0.20,0.22,1]; TEXTURE="brick"
ANCHOR=(-95.73428795,38.1961682)
FOOTPRINTS=[{'gersId':'6f891a48-723d-4561-b6af-f70137707915','version':4,'outline':[[-95.7343909,38.1960813],[-95.7341926,38.1960761],[-95.734185,38.1962551],[-95.7343833,38.1962603],[-95.7343909,38.1960813]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b87eb04200ef57c0b86d293119194340c67df502fdee57c07c838a0519194340ae0d15e3fcee57c02c161ae31e194340a10ed02200ef57c06700b90e1f194340b87eb04200ef57c0b86d293119194340",*ANCHOR)
T,_th=uv_transform(ANG)
# main block u -5.5..5.5 (E-W 11m), v -8.55..8.55 (N-S 17.1m); facade west
Wf=((-5.5,8.55),(-5.5,-8.55)); Ef=((5.5,-8.55),(5.5,8.55))
Nf=((5.5,8.55),(-5.5,8.55)); Sf=((-5.5,-8.55),(5.5,-8.55))
PV=((-7.3,2.2),(-7.3,-2.2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: massing
    s.walls(-5.5,5.5,-8.55,8.55,0,EAVE)
    s.roof_hip(-5.5,5.5,-8.55,8.55,EAVE,TOTAL,inset=4.2,over=0.4)  # stage5: ridge lowered, roof less dominant
    s.walls(-7.3,-5.5,-2.2,2.2,0,4.6)  # entry pavilion
    s.roof_gable(-7.3,-5.5,-2.2,2.2,4.6,5.8,axis='u',over=0.3)
    s.walls(5.5,7.0,-2.0,2.0,0,4.2)  # rear extension
    s.roof_hip(5.5,7.0,-2.0,2.0,4.2,5.2,inset=0.7,over=0.25)
    # STAGE2 openings
    s.win(PV,0.5,1.8,1.2,3.9,'door')
    for seg in (Wf,Ef):  # paired windows in north/south bays
        for t in (0.16,0.24,0.76,0.84): s.win(seg,t,0.85,2.0,4.3)
    for seg in (Nf,Sf):  # three singles
        for t in (0.25,0.5,0.75): s.win(seg,t,0.9,2.0,4.3)
    for seg in (Wf,Nf,Sf):  # foundation windows
        for t in (0.2,0.5,0.8): s.win(seg,t,0.7,0.35,1.0)
    # STAGE3 refinement
    s.band(-5.5,5.5,-8.55,8.55,0,1.2,mat='trim',off=0.1)  # rusticated limestone foundation
    s.band(-5.5,5.5,-8.55,8.55,4.85,EAVE,mat='trim',off=0.09)  # entablature
    s.band(-7.3,-5.5,-2.2,2.2,4.3,4.6,mat='trim',off=0.08)
    s.box(-7.45,-7.3,-2.3,2.3,4.6,4.85,mat='trim')  # pediment entablature band
    s.steps(PV,0.5,w=2.6,top=1.2,n=5)
    for v in (-1.7,1.7):  # lightposts on abutments
        s.box(-7.9,-7.35,v-0.3,v+0.3,0,1.2,mat='trim')
        s.column(-7.62,v,1.2,2.7,0.07)
        s.box(-7.8,-7.45,v-0.18,v+0.18,2.7,3.05,mat='trim')
    s.chimney(3.2,6.0,5.2,7.5,0.75)  # NE rear roof slope
    # Stage5 within-footprint improvements (footprintProblem too-big flag REMAINS; documented
    # 56x36 ft dims kept, model not inflated to fill the oversize footprint):
    s.win(((7.0,-2.0),(7.0,2.0)),0.5,1.0,2.0,3.8)  # rear extension east window (was blank box)
    s.win(((5.5,2.0),(7.0,2.0)),0.5,0.85,2.0,3.8); s.win(((7.0,-2.0),(5.5,-2.0)),0.5,0.85,2.0,3.8)
    for x0,x1 in ((-5.68,-5.5),(5.5,5.68)):  # continuous limestone lintel/sill courses, facade+rear
        s.box(x0,x1,-8.55,8.55,4.32,4.52,mat='trim'); s.box(x0,x1,-8.55,8.55,1.82,1.98,mat='trim')
    s.box(-7.54,-7.3,-2.0,2.0,4.26,4.58,mat='trim')  # 'Carnegie Free Library' entablature panel (lettering not modelled)
    s.win(PV,0.5,0.55,4.95,5.5,'disc',mat='trim')  # pediment tympanum medallion
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 6.9m (stage5 roof lowered; footprint too-big flag remains) from one-story raised-foundation form + photo proportion; documented 56x36ft.",photo_credit="NRHP nomination Photos PDF")
def main(): print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
