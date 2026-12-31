#!/usr/bin/env python3
"""Moore House (511 W. Mt. Vernon St., Smyrna). Evidence: NPS Text Sec.7+continuation + Photos 1-6 viewed (north oblique, west oblique with diamond windows; stable/privy NOT modelled). 1868-69 two-story frame clapboard, grey/white trim, off-set double-pile 'house-on-house': 3-bay single-pile front section, wider rear section extending extra bay east, running hip-roofed porch across facade and filling ell on turned posts, front side-facing gable + centred cross gable, rear gables east/north, two-story shed-roofed rear kitchen section, bracketed deep eaves, 2/2 sash, three diamond windows west, corbelled brick chimney rear ridge. MATCH top exact-name score 64.3 dist 0.7m area 199. Frame u SE along footprint long axis (depth, front NW end u=-9.81), v NE; width v -3.24..4.85. Footprint is a crude 24.5x8.1m rectangle, far deeper than photo proportions; stage 5 compresses depth to u=6.4 and offsets front/rear sections per text/photos, footprint flagged too-big. Anchor unverified."""
import math, sys
from pathlib import Path
REF="82001022"; NAME='Moore House'; GERS="e39339da-3a27-4b85-b60a-d70ddc1516ca"
ANG=-43.2; EAVE=6.3; TOTAL=8.8
WALL=[0.62, 0.63, 0.6, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-75.6141616, 39.29593206)
FOOTPRINTS=[
 {'gersId': 'e39339da-3a27-4b85-b60a-d70ddc1516ca', 'version': 2, 'outline': [[-75.6142703, 39.2959715], [-75.6140633, 39.2958199], [-75.6139985, 39.2958729], [-75.6142056, 39.2960245], [-75.6142703, 39.2959715]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000dd59603450e752c02786e464e2a5434020cb27d04ce752c0c4002e6ddda54340c1525dc04be752c0e7a2c629dfa54340494101254fe752c04a287d21e4a54340dd59603450e752c02786e464e2a54340",-75.6141616,39.29593206)
T,_th=uv_transform(ANG)

def massing(s):
    # Stage-5 re-proportioning: the crude 24.5x8.1m footprint rectangle
    # stretched the depth; photo proportions are ~16m deep. Front single-pile
    # section is narrower (v to 3.5), rear section wider extending the extra
    # bay east (v to 4.85) -- the offset house-on-house / ell of the text.
    s.box(-9.81,6.4,-3.24,4.85,0,0.35,mat='trim')
    s.walls(-8.1,-3.0,-3.24,3.5,0,6.3)    # front 3-bay single-pile section
    s.roof_gable(-8.1,-3.0,-3.24,3.5,6.3,8.8,axis="v",over=0.45)  # side-facing gable
    s.walls(-3.0,3.6,-3.24,4.85,0,6.3)    # rear wider section, extra bay east
    s.roof_gable(-3.0,3.6,-3.24,4.85,6.3,8.6,axis="u",over=0.45)  # gable to north/east
    s.walls(3.6,6.4,-3.24,4.85,0,5.6)     # two-story shed-roofed rear kitchen
    s.roof_shed_u(3.6,6.4,-3.24,4.85,6.1,5.0,over=0.35)
    # running porch: across facade + filling the ell beside the front section
    s.box(-9.81,-8.1,-3.24,4.85,0,0.35,mat='trim'); s.box(-8.1,-1.2,3.5,4.85,0,0.35,mat='trim')
    s.roof_hip(-9.81,-7.9,-3.35,4.95,3.15,3.95,inset=1.4,over=0.15)
    s.roof_hip(-8.1,-1.1,3.4,4.95,3.15,3.8,inset=2.5,over=0.15)
    for v in (-3.0,-0.6,1.8,4.55): s.column(-9.55,v,0.35,3.15,0.11)
    for u in (-6.0,-3.2): s.column(u,4.6,0.35,3.15,0.11)
def openings(s):
    # facade u=-8.1 (behind porch): door left bay + regular 2/2 sash, 3 bays
    s.win(((-8.1,2.85),(-8.1,1.75)),0.5,1.05,0.15,2.6,"door")
    for v in (2.3,0.1,-2.1):
        s.win(((-8.1,v+0.55),(-8.1,v-0.55)),0.5,0.95,3.7,5.6)
    for v in (0.1,-2.1):
        s.win(((-8.1,v+0.55),(-8.1,v-0.55)),0.5,0.95,0.9,2.7)
    s.win(((-8.1,0.5),(-8.1,-0.3)),0.5,0.8,6.6,8.0)  # cross-gable attic light
    # second front door at extreme left (east) of rear section, into ell porch
    s.win(((-3.0,4.65),(-3.0,3.65)),0.5,1.0,0.15,2.6,"door")
    s.win(((-3.0,4.6),(-3.0,3.7)),0.5,0.9,3.7,5.6)
    # east side: front section (v=3.5, upper over porch) + rear/kitchen (v=4.85)
    for u in (-6.6,-4.4): s.win(((u-0.55,3.5),(u+0.55,3.5)),0.5,0.95,3.7,5.6)
    for u in (-1.5,1.5,5.0):
        s.win(((u-0.55,4.85),(u+0.55,4.85)),0.5,0.95,0.9,2.7); s.win(((u-0.55,4.85),(u+0.55,4.85)),0.5,0.95,3.7,5.6)
    # west side v=-3.24: three diamond windows (2 down, 1 up, photo) + attic pair
    for u,h in ((-5.5,1.9),(0.5,1.9),(-2.5,4.7)):  # true diamond outline, not a disc
        a,b=s.T(u-0.6,-3.24),s.T(u+0.6,-3.24)
        s.B.poly(a,b,0.5,1.25,[(0,h-0.68),(0.5,h),(0,h+0.68),(-0.5,h)],"trim",0.055)
        s.B.poly(a,b,0.5,1.05,[(0,h-0.58),(0.5,h),(0,h+0.58),(-0.5,h)],"accent",0.075)
    for u in (-6.1,-5.0): s.win(((u+0.3,-3.24),(u-0.3,-3.24)),0.5,0.55,6.7,7.45)
    for u in (2.2,5.0):
        s.win(((u+0.55,-3.24),(u-0.55,-3.24)),0.5,0.95,0.9,2.7); s.win(((u+0.55,-3.24),(u-0.55,-3.24)),0.5,0.95,3.7,5.6)
    for v in (0.2,1.6,3.2): s.win(((6.4,v-0.5),(6.4,v+0.5)),0.5,0.85,0.9,2.6)
def refine(s):
    # centred cross gable over facade (close-eaved, unbracketed per text)
    s.walls(-8.15,-5.6,-0.7,0.9,6.3,7.4,sides="EWN")
    s.roof_gable(-8.3,-5.4,-0.7,0.9,7.4,8.85,axis="u",over=0.18)
    s.band(-8.1,-3.0,-3.24,3.5,6.0,6.3,mat='trim',off=0.1)
    s.band(-3.0,3.6,-3.24,4.85,6.0,6.3,mat='trim',off=0.1)  # bracketed cornice/frieze
    s.brackets(((-8.1,-3.3),(-8.1,3.55)),6.05,n=9); s.brackets(((-3.0,4.9),(3.6,4.9)),6.05,n=9)
    s.chimney(2.8,0.8,7.8,9.5,w=0.75,mat='wall')  # corbelled brick, rear ridge
    s.steps(((-9.81,2.85),(-9.81,1.75)),0.5,w=1.6,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.3/ridge 8.8m from Photos 1-2 proportions (2-story + attic gables); Overture height 4.69m below eave, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
