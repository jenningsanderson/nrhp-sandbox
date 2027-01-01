#!/usr/bin/env python3
"""Antioch Dependent School District #15 (04001333), 0.5 mi. W of jct of Antioch Rd and OK 74, Elmore City.
Evidence: 1928 red-brick two-room school, concrete foundation, gabled asphalt roof with drop-wing break at south stage, wood-siding gables with large louvered vents, west facade large porch on four steel columns with two original doors with transoms, three paired 6/6 windows west, ribbon windows east, north exit door. Photos 1-3 viewed; 2003 metal building north is noncontributing.
MATCH: score34.9 dist5.1; footprint 384m2 merged school+2003 metal building north; school modelled as south ~7x20m sub-block, identity_held merged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east. No procedural generator; explicit dimensions from evidence."""
import sys
from pathlib import Path
REF="04001333"; NAME="Antioch Dependent School District #15"; GERS="83cb424a-baea-4cf1-9ed4-6a3fe35af7ed"
ANG=0; EAVE=3.6; TOTAL=5.6
WALL=[0.58, 0.3, 0.24, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="brick"
ANCHOR=(-97.41222684,34.72501669)
FOOTPRINTS=[
 {'gersId': '83cb424a-baea-4cf1-9ed4-6a3fe35af7ed', 'version': 4, 'outline': [[-97.4122402, 34.7249317], [-97.4122396, 34.7248677], [-97.4121495, 34.7248684], [-97.4121532, 34.7252443], [-97.4122513, 34.7252436], [-97.4122492, 34.7250232], [-97.4122663, 34.7250231], [-97.4122654, 34.7249315], [-97.4122402, 34.7249317]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000002d46b824625a58c0b6aadb8fca5c41406f073422625a58c09fb6fc76c85c414004e44ba8605a58c0b1f3db7cc85c414046bcd0b7605a58c0220e23ced45c4140f1ce4653625a58c010d143c8d45c414057f3774a625a58c0af6b6a8fcd5c41408cef3092625a58c01aac938ecd5c41406e916a8e625a58c08c2b2e8eca5c41402d46b824625a58c0b6aadb8fca5c4140",-97.41222684,34.72501669)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage1 massing: brick school 7m wide x 20m long, gable ridge along v, lower south stage wing
    s.walls(-3.5,3.5,-16,4,0,EAVE)
    s.roof_gable(-3.5,3.5,-16,4,EAVE,TOTAL,axis='v',over=0.45)
    s.walls(-3.5,3.5,-16,-11,0,3.0)
    # stage2 openings: west paired 6/6 + two doors, east ribbon, north door
    W=((-3.5,4),(-3.5,-16)); E=((3.5,-16),(3.5,4)); N=((-3.5,4),(3.5,4))
    for t in (0.18,0.5,0.82): s.win(W,t,1.7,1.2,2.9)
    for t in (0.42,0.58): s.win(W,t,1.05,0.15,2.6,'door')
    for t in (0.15,0.3,0.45,0.6,0.75,0.9): s.win(E,t,1.15,1.15,2.95)
    s.win(N,0.5,1.0,0.15,2.4,'door'); s.win(N,0.5,1.4,3.9,5.0)
    s.win(((-3.5,-16),(3.5,-16)),0.5,1.4,3.9,5.0)
    # stage3 porch on four steel columns, chimney, concrete base
    s.box(-6.2,-3.5,-4.2,1.2,0,0.25,mat='trim')
    s.roof_gable(-6.2,-3.5,-4.2,1.2,3.15,4.15,axis='u',over=0.25)
    for v in (-3.9,-1.6,0.7,1.0): s.column(-6.0,v,0.25,3.15,0.07,mat='accent')
    s.chimney(1.8,2.5,4.4,6.1,0.7)
    s.band(-3.5,3.5,-16,4,0,0.45,mat='trim',off=0.06)


    # stage5 fix (judge: west porch/paired 6/6 + east ribbon barely read; merged footprint unchanged)
    for v in (-3.9,-2.2,-0.5,1.0): s.column(-6.05,v,0.25,3.2,0.14,mat='accent')
    s.box(-6.45,-3.4,-4.45,1.45,3.05,3.3,mat='trim')
    s.steps(((-6.2,-4.2),(-6.2,1.2)),0.5,w=2.2,top=0.25,n=2)
    W5=((-3.62,4),(-3.62,-16)); E5=((3.62,-16),(3.62,4))
    for t in (0.18,0.5,0.82):
        s.win(W5,t-0.028,0.8,1.1,3.0); s.win(W5,t+0.028,0.8,1.1,3.0)
    s.box(3.5,3.66,-14.5,3.0,1.05,3.05,mat='accent')
    for v in range(-14,4,2): s.box(3.62,3.72,v-0.07,v+0.07,1.05,3.05,mat='trim')
    for vv in (-16.1,4.1):
        s.box(-0.85,0.85,vv-0.08,vv+0.08,3.95,5.05,mat='accent')
        for hh in (4.2,4.5,4.8): s.box(-0.85,0.85,vv-0.12,vv+0.12,hh,hh+0.09,mat='trim')

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.6m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
