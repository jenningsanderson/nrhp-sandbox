#!/usr/bin/env python3
"""Yates Center Carnegie Library (87000974), 218 N. Main, Yates Center.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. c.1912 one-story red-brick Eclectic library, west facade, corner lot one block north of courthouse square, ~52ft NS x32ft EW, raised foundation limestone water table/base, ridge hipped roof, 3-bay facade/rear 1 bay deep, five-sided projecting entry pavilion recessed door, oversized limestone voussoir arch, 'Library' tablet (lettering not modelled), dentilled limestone entablature curved pediment, dormers/pantiles removed 1930s (not modelled), flanking facade groups of four 4/2 windows 2/2 transoms limestone separators/sills/lintels recessed brick panels, foundation 3/1 windows; N/E/S groups of three (2 groupings N+S, 3 E), brick chimneys rear+north. Photo west/south viewed.
MATCH: IDENTITY_HELD assumptive: nearest candidate e6e3ad1e score 9.0 dist 31.0m (next 134m), area 218m2 height 4.76, footprint 12.7EWx18.0NS vs stated 32x52ft (9.8x15.8m) plus west pavilion - ML footprint inflated ~15% per dimension, orientation/facade-west/height/one-block-north-of-square converge, no footprint at NRHP point. Below score>=34 / <=25m bar; sculpted flagged identity_held for judge/coordinator verification, not confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u=EW width 12.7m, v=NS depth 18.0m (footprint axes ~cardinal, angle 0).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87000974"; NAME="Yates Center Carnegie Library"; GERS="e6e3ad1e-dfdd-44e9-80c4-26bb0a965b32"
ANG=0.0; EAVE=5.4; TOTAL=8.0; W=12.7; D=18.0
WALL=[0.58, 0.29, 0.21, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.84, 0.8, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-95.73216070000001,37.883163100000004)
FOOTPRINTS=[
 {'gersId': 'e6e3ad1e-dfdd-44e9-80c4-26bb0a965b32', 'version': 4, 'outline': [[-95.7320933, 37.8832443], [-95.7322327, 37.8832418], [-95.7322281, 37.8830819], [-95.7320887, 37.8830844], [-95.7320933, 37.8832443]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ba47db9ddaee57c0707033260ef14240f4e38ae6dcee57c0e7ba3a110ef1424095ad3fd3dcee57c04318e4d308f142405b11908adaee57c0cccddce808f14240ba47db9ddaee57c0707033260ef14240",-95.73216070000001,37.883163100000004)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
N=((-W2,D2),(W2,D2)); S=((W2,-D2),(-W2,-D2)); Wf=((-W2,-D2),(-W2,D2)); E=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix (judge 3/4/3/4/2): model shrunk to stated 32x52ft
    # (9.8x15.8m) centred on footprint anchor -- no longer inflated to the
    # 12.7x18.0m ML footprint; identity remains HELD (31m assumptive match,
    # footprintProblem too-big, unverified). Five-sided pavilion via prism,
    # recessed door under oversized voussoir arch, curved-pediment approx,
    # chimneys slimmed.
    w,d=4.9,7.9  # half-widths of stated 9.8 x 15.8 m
    s.box(-w,w,-d,d,0,1.15,mat='trim')  # limestone raised foundation/water table
    s.walls(-w,w,-d,d,0.9,EAVE)
    s.roof_hip(-w,w,-d,d,EAVE,7.9,3.6,over=0.45)
    # five-sided projecting entry pavilion (west)
    pav=[(-w+0.3,-2.7),(-w-1.5,-2.7),(-w-2.1,-1.35),(-w-2.1,1.35),(-w-1.5,2.7),(-w+0.3,2.7)]
    s.prism(pav,0,6.0,mat='wall',cap='trim')
    s.box(w-0.3,w+0.9,d-3.0,d-0.4,0,3.2,mat='wall')  # NE rear basement entry
    Ww=((-w,-d),(-w,d)); Nn=((-w,d),(w,d)); Ss=((w,-d),(-w,-d)); Ee=((w,d),(w,-d))
    for c in (0.20,0.80):  # west facade quad groups flanking pavilion
        for dt in (-0.082,-0.027,0.027,0.082): s.win(Ww,c+dt,0.68,2.15,4.75)
        s.win(Ww,c-0.04,0.62,0.30,1.0); s.win(Ww,c+0.04,0.62,0.30,1.0)
    for seg in (Nn,Ss):
        for c in (0.30,0.70):
            for dt in (-0.13,0,0.13): s.win(seg,c+dt,0.68,2.15,4.75)
            s.win(seg,c,0.62,0.30,1.0)
    for c in (0.20,0.50,0.80):
        for dt in (-0.062,0,0.062): s.win(Ee,c+dt,0.68,2.15,4.75)
    pf=((-w-2.1,-1.35),(-w-2.1,1.35))  # recessed entry face
    s.win(pf,0.5,2.5,3.95,5.35,'arch',mat='trim')  # oversized limestone voussoir arch
    s.win(pf,0.5,1.7,1.15,3.85,'door')
    s.win(((-w-1.5,-2.7),(-w-2.1,-1.35)),0.5,0.6,2.4,4.2)
    s.win(((-w-2.1,1.35),(-w-1.5,2.7)),0.5,0.6,2.4,4.2)
    s.band(-w,w,-d,d,1.02,1.22,mat='trim',off=0.09)
    s.band(-w,w,-d,d,4.95,5.4,mat='trim',off=0.10)  # dentilled entablature approx
    s.brackets(Ww,4.95,n=12); s.brackets(Ee,4.95,n=12)
    s.roof_gable(-w-2.1,-w+0.3,-2.7,2.7,6.0,6.55,axis='u',over=0.08,mat='trim',gable='trim')  # curved pediment approx
    s.box(-w-2.28,-w-2.05,-1.4,1.4,5.4,5.85,mat='trim')  # Library tablet, lettering not modelled
    s.chimney(w-1.0,-3.2,6.0,7.7,0.55); s.chimney(1.3,d-0.9,5.8,7.5,0.55)
    s.steps(pf,0.5,w=2.8,top=1.15,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 8.0m from nomination dimensions/form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
