#!/usr/bin/env python3
"""Reed House (Lombard St., Leipsic).
Evidence: Text K-1511: "two-story braced frame dwelling consists of a sixteen by twenty foot one-room plan with a later one-story frame wing from the east gable end", 3-bay facade center door flanked by 4/4 sash, green composition shingle, gable roof shallow boxed cornice, tetra-style front porch squared supports shed roof, gable-end chimney pile. Photos pp.1-3: screened full-width front porch, 3 upper windows, shingled walls, 1-story gable wing at side with door, single large chimney at main gable end by wing.
MATCH: Top candidate chosen: exact name "Reed House", score 44.8, dist 20.2 m, area 54.6 m2. Footprint = main block NW strip (porch included) + 1-story wing NE, matching 16x20 ft core + wing.
Frame u at 55 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001351"; NAME="Reed House"; GERS="2b782324-cf8b-405a-983d-cc1afdc90aa6"
ANG=55; EAVE=5.6; TOTAL=8.1
WALL=[0.30, 0.44, 0.34, 1]; ROOF=[0.32, 0.32, 0.34, 1]; ACCENT=[0.15, 0.16, 0.15, 1]; TEXTURE="shingle-wall"  # WALL = documented green composition shingle
ANCHOR=(-75.512904, 39.24220331428571)
FOOTPRINTS=[
 {'gersId': '2b782324-cf8b-405a-983d-cc1afdc90aa6', 'version': 1, 'outline': [[-75.5129252, 39.2422205], [-75.5129614, 39.2421807], [-75.5128958, 39.2421449], [-75.5128354, 39.2422114], [-75.5128804, 39.2422359], [-75.5129046, 39.2422093], [-75.5129252, 39.2422205]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000d5d237c4d3e052c0dcf5d214019f434010470d5cd4e052c0771cf5c6ff9e43405ed0e748d3e052c05432a59afe9e4340cace914bd2e052c0f4db7cc8009f43409a305008d3e052c064350296019f4340f3bdd06dd3e052c0be24dfb6009f4340d5d237c4d3e052c0dcf5d214019f4340",-75.512904,39.24220331428571)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-5.0,4.2,-4.4,2.7,0,0.3,mat='trim')
    s.walls(-4.9,0.5,-4.3,0.8,0,5.6)  # main block 20x16 ft, facade NW v=0.8, porch to v=2.6
    s.roof_gable(-4.9,0.5,-4.3,0.8,5.6,7.4,axis="u",over=0.3)  # ~35 deg per Photos 7-9
    s.walls(0.5,4.1,-4.3,0.4,0,3.1)  # 1-story east gable wing
    s.roof_gable(0.5,4.1,-4.3,0.4,3.1,4.4,axis="u",over=0.3)  # wing ridge well below main eave

def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    W((-4.9,0.8),(0.5,0.8),[0.2,0.8],0.95,0.9,2.6); W((-4.9,0.8),(0.5,0.8),[0.2,0.5,0.8],0.9,3.7,5.2)
    W((-4.9,0.8),(0.5,0.8),[0.5],1.1,0.3,2.6,"door")
    W((-4.9,-4.3),(0.5,-4.3),[0.3,0.7],0.9,0.9,2.5); W((-4.9,-4.3),(0.5,-4.3),[0.5],0.85,3.7,5.2)
    W((-4.9,0.8),(-4.9,-4.3),[0.5],0.85,1.0,2.5); W((-4.9,0.8),(-4.9,-4.3),[0.5],0.8,3.7,5.2)
    W((0.5,0.4),(4.1,0.4),[0.35],0.9,0.9,2.3); W((0.5,0.4),(4.1,0.4),[0.75],1.0,0.3,2.4,"door")
    W((4.1,0.4),(4.1,-4.3),[0.5],0.7,1.4,2.4); W((0.5,-4.3),(4.1,-4.3),[0.5],0.85,0.9,2.3)

def refine(s):
    s.band(-4.9,0.5,-4.3,0.8,5.35,5.6,mat='trim',off=0.07)  # shallow boxed cornice
    s.chimney(-4.55,-1.75,6.1,8.1,w=0.9,mat='wall')  # chimney pile at far gable end, opposite wing (Photos 7-9)
    # screened front porch, squared supports, shed roof (Photos pp.1-2)
    s.box(-4.9,0.5,0.8,2.6,0,0.35,mat='trim'); s.roof_shed_v(-4.9,0.5,0.8,2.6,3.25,2.8,over=0.12)
    for u in (-4.7,-3.1,-1.5,0.3): s.column(u,2.45,0.35,2.8,0.09)
    # panelled screening on front + both returns: dark screen planes,
    # white framing, mid-rail and X-braced lower panels (Photos 7-8)
    s.seg((-4.88,2.55),(0.48,2.55),0.4,2.78,mat='accent')
    s.seg((-4.88,0.85),(-4.88,2.55),0.4,2.78,mat='accent')
    s.seg((0.48,2.55),(0.48,0.85),0.4,2.78,mat='accent')
    for u in (-4.88,-3.54,-2.2,-0.86,0.48): s.box(u-0.055,u+0.055,2.49,2.61,0.35,2.82,mat='trim')
    for v in (0.85,1.7,2.55):
        s.box(-4.94,-4.82,v-0.055,v+0.055,0.35,2.82,mat='trim')
        s.box(0.42,0.54,v-0.055,v+0.055,0.35,2.82,mat='trim')
    s.box(-4.9,0.5,2.49,2.61,1.42,1.56,mat='trim'); s.box(-4.9,0.5,2.49,2.61,0.35,0.48,mat='trim')
    s.box(-4.94,-4.82,0.82,2.58,1.42,1.56,mat='trim'); s.box(0.42,0.54,0.82,2.58,1.42,1.56,mat='trim')
    for i in range(4):  # X braces in the four lower front panels
        a,b=-4.88+i*1.34,-4.88+(i+1)*1.34
        for o in ([(-.44,0.5),(-.36,0.5),(.44,1.4),(.36,1.4)],[(-.44,1.4),(-.36,1.4),(.44,0.5),(.36,0.5)]):
            s.B.poly(s.T(a,2.55),s.T(b,2.55),0.5,b-a,o,'trim',0.045)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage 5: eave 5.6/ridge 7.4 m (~35 deg), wing ridge 4.4 m, far-gable chimney 8.1 m, screened panelled porch, green shingle walls, per Photos 7-9; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
