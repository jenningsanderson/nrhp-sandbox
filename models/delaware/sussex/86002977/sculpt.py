#!/usr/bin/env python3
"""Sussex National Bank of Seaford (130 High St., Seaford).
Evidence: NPS Text description + Photos 1,3 viewed (front/east side). 1887 two-bay one-story rectangular brick commercial building, low hipped roof, elaborate brick cornice, heavy corner brackets, rosettes on entablature, two spires and a gable at the clipped entrance corner with wooden door/large glass pane/arched brick surround, two chimneys on west side of roof, large showcase window on facade, three three-quarter segmental-arch windows on east side. Painted brick in photos.
MATCH: REASSIGNED to candidate 26ca687d (exact Overture name 'Sussex National Bank of Seaford', score 28.8, dist 36.2 m, 103.2 m2): 7.1x14.4 m rectangle with clipped SE corner matches two-bay one-story form + clipped entrance exactly, and its centroid matches published coordinates 38.64056,-75.61361. Top candidates 60bc09c3/89c5e65f (218/205 m2, point-in/near) rejected as larger neighbouring buildings; NRHP point is offset NE. Identity confident.
Frame u at 26 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86002977"; NAME="Sussex National Bank of Seaford"; GERS="26ca687d-2713-4ad9-8345-f75ac31d538b"
ANG=26; EAVE=4.6; TOTAL=6.9
WALL=[0.88, 0.84, 0.78, 1]; ROOF=[0.38, 0.39, 0.42, 1]; ACCENT=[0.13, 0.16, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-75.61364221666666, 38.6405217)
FOOTPRINTS=[
 {'gersId': '26ca687d-2713-4ad9-8345-f75ac31d538b', 'version': 1, 'outline': [[-75.6136588, 38.6406082], [-75.6137343, 38.6405799], [-75.6136623, 38.6404625], [-75.6136043, 38.6404842], [-75.6135996, 38.6404927], [-75.613594, 38.6405027], [-75.6136588, 38.6406082]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000c4398f2f46e752c054461273ff514340bebb3a6c47e752c0cb7cac85fe51434071523d3e46e752c03ee8d9acfa514340d74bf84a45e752c0684de262fb514340adb5413745e752c0d3e92faafb51434066c1c41f45e752c0f6bf12fefb514340c4398f2f46e752c054461273ff514340",-75.61364221666666,38.6405217)
T,_th=uv_transform(ANG)

def massing(s):
    pts=[(-4.3,-5.2),(1.1,-5.2),(2.9,-3.7),(2.9,9.2),(-4.3,9.2)]
    s.prism(pts,0,4.6,mat='wall')
    s.roof_hip(-4.3,2.9,-5.2,9.2,4.6,6.0,inset=2.6,over=0.3)
def openings(s):
    [s.win(((-4.3,-5.2),(1.1,-5.2)),t,1.05,0.55,3.45) for t in (0.22,0.46,0.70)]  # large showcase window, three panes
    s.win(((1.1,-5.2),(2.9,-3.7)),0.5,1.15,0.1,3.3,"arch",mat='trim')  # clipped-corner door
    for v in (0.2,3.6,7.0): s.win(((2.9,-3.7),(2.9,9.2)),(v+3.7)/12.9,1.0,1.15,3.65,"arch")  # east side, three
    s.win(((-4.3,9.2),(-4.3,-5.2)),0.55,0.9,1.4,3.4,"arch")
    for u in (-2.6,0.6): s.win(((2.9,9.2),(-4.3,9.2)),(2.9-u)/7.2,0.9,1.2,3.5,"arch")
def refine(s):
    s.band(-4.3,2.9,-5.2,9.2,3.85,4.62,mat='trim',off=0.18)  # elaborate brick cornice/entablature
    s.seg((1.1,-5.2),(2.9,-3.7),3.85,4.62,mat='trim',off=0.18)
    s.brackets(((-4.3,-5.2),(1.1,-5.2)),3.85,n=7); s.brackets(((2.9,-3.7),(2.9,9.2)),3.85,n=13)
    for u,v in ((-4.3,-5.2),(2.9,9.2),(-4.3,9.2)): s.box(u-0.3,u+0.3,v-0.3,v+0.3,3.3,4.62,mat='trim')  # heavy corner brackets
    s.prism([(0.85,-5.45),(3.15,-3.45),(2.0,-4.45)],4.55,6.15,mat='wall',cap='roof')  # gable at clipped corner
    for u,v in ((0.95,-5.35),(3.05,-3.55)):
        s.box(u-0.22,u+0.22,v-0.22,v+0.22,4.55,5.55,mat='trim'); s.cone(u,v,0.34,5.55,6.9)  # two spires
    s.chimney(-3.1,1.8,5.2,6.6,0.7); s.chimney(-3.1,6.2,5.2,6.6,0.7)  # west-side chimneys
    s.steps(((1.1,-5.2),(2.9,-3.7)),0.5,w=1.7,top=0.3,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave/cornice 4.6 m, low hip top 6.0 m, corner spires 6.9 m from Photos 1,3 proportions (one tall story); Overture height null.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
