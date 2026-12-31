#!/usr/bin/env python3
"""Redden Forest Lodge, Forester's House, and Stable (Redden State Forest, Georgetown).
Evidence: Text Sec.7: Redden Forest Lodge (S-825.3), 1900-02 rustic Shingle style, 'broad V-shaped structure with a rear porch extending off the bottom of the V... one-and-a-half story... frame and cypress shingle construction... central section is seven bays wide and each wing is also seven bays wide. In the center of each wing are four closely spaced six-over-six double hung sash windows with larger... windows at the end of each wing and evenly spaced on each side of the doorway in the central section. All have board-and-batten shutters... Five six-over-six windows are located in the rear walls of each wing while the central section has three windows and two doorways leading onto the rear porch. Both the main building and the rear porch are hip-roofed. The porch is supported by heavy bracketed timbers... Two gable-roofed dormers are located in the front roof slope of the central section with one dormer in the rear roof slope... Massive chimneys of brick extend through the roof at the point where the wings join the central section... brick foundation.' South wing rebuilt after early-1970s fire approximating original. Photos pp.1-2 viewed (front west, rear east with porch).
MATCH: Matched building ONLY: top candidate 'Redden Forest Lodge' score 44.4, polygon-overlap 1.00, area 442.7 m2 (dist 263.7 m is to the complex locator point, not the building). FLAGGED NOT MODELLED: Forester's House (S-825.2) and Stable (S-825.1), ~1400 ft west along entrance road (candidates 'Park Office'/'Education Center' etc. are other complex/forest buildings, rejected for this model). Footprint is the bent V bar + east rear porch.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80000940"; NAME="Redden Forest Lodge, Forester's House, and Stable"; GERS="03e59569-4b96-4b1b-bc92-fd1caf5a12c7"
ANG=0; EAVE=3.4; TOTAL=7.6
WALL=[0.45, 0.34, 0.24, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.18, 0.26, 0.2, 1]; TEXTURE="shingle-wall"
ANCHOR=(-75.40830855, 38.74106168)
FOOTPRINTS=[
 {'gersId': '03e59569-4b96-4b1b-bc92-fd1caf5a12c7', 'version': 2, 'outline': [[-75.4082566, 38.74127], [-75.4083419, 38.7412534], [-75.4083008, 38.741125], [-75.4083459, 38.7410188], [-75.4084818, 38.7409361], [-75.4084193, 38.7408736], [-75.4082998, 38.7409463], [-75.4082624, 38.7409341], [-75.4081625, 38.7411213], [-75.4082145, 38.7411382], [-75.4082566, 38.74127]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b00000013584ae020da52c0c2c073efe15e43408985104622da52c03f863364e15e434090bbad9921da52c0be9f1a2fdd5e43402a7dd75622da52c04fdc3bb4d95e4340b800d99024da52c080f67efed65e43408923b48a23da52c0223c35f2d45e4340a7fd7b9521da52c0cd4b0f54d75e4340ef0b9ef820da52c0dffeb7edd65e4340083d9b551fda52c03cef1010dd5e434031d0b52f20da52c07d68d59ddd5e434013584ae020da52c0c2c073efe15e4340",-75.40830855,38.74106168)
T,_th=uv_transform(ANG)

from sculpt_lib import Frame
# three bars of the broad V, each its own frame sharing one Builder (plan coords, ANG=0)
BARS=[((-6.0,-14.0),35),((0.0,-3.0),75),((2.5,14.5),100)]  # south(rebuilt) wing, central, north wing: (origin, deg)
RANGES=[(-8.0,10.0),(-10.0,10.0),(-10.0,8.0)]  # outer ends at footprint tips, inner ends extended so bars overlap into one continuous V
def _bar(s,i):
    o,deg=BARS[i]; return Frame(o[0],o[1],deg)
def massing(s):
    for i in range(3):
        f=_bar(s,i); a,b=RANGES[i]
        f.slab(s.B,a-0.2,b+0.2,-3.8,3.8,0,0.4,mat='accent')  # brick foundation
        f.walls(s.B,a,b,-3.6,3.6,3.4)
        f.hip(s.B,a,b,-3.6,3.6,3.4,6.6,3.3,over=0.5)  # broad overhanging hip roof
    # east rear porch: parallel to central bar (75 deg), west edge tucked into its
    # rear (v=-3.6, east) wall so it joins the building, not floating beside it
    f=Frame(5.5,-4.0,75)
    f.slab(s.B,-5.0,5.0,-2.2,2.2,0,0.55,mat='trim')
    f.hip(s.B,-5.0,5.0,-2.2,2.2,3.0,4.5,2.0,over=0.4)
def _win(s,f,u,v,du,dv,w=0.95,h0=1.0,h1=2.7):
    s.win((tuple(f.T(u-du,v-dv)),tuple(f.T(u+du,v+dv))),0.5,w,h0,h1,"rect")
    for sgn in (-1,1):  # board-and-batten shutters, rotated flush with the angled wall
        if dv==0: f.box_at(s.B,u+sgn*(w/2+0.24),v+(0.07 if v>0 else -0.07),0.42,0.12,h0,h1,mat='accent')
        else: f.box_at(s.B,u+(0.07 if u>0 else -0.07),v+sgn*(w/2+0.24),0.12,0.42,h0,h1,mat='accent')
def openings(s):
    for i in (0,2):  # wings: four closely spaced front (west, v=-3.9) + larger end window; five rear
        f=_bar(s,i)
        for u in (-2.4,-0.8,0.8,2.4): _win(s,f,u,3.6,0.55,0)
        _win(s,f,-6.4 if i==0 else 6.4,3.6,0.65,0,w=1.15,h0=0.9,h1=2.85)
        for u in (-6,-3,0,3,6): _win(s,f,u,-3.6,0.55,0)
        _win(s,f,-8.0 if i==0 else 8.0,0,0,0.6)  # end-wall window
    f=_bar(s,1)  # central: doorway + larger windows each side (front), 3 windows + 2 doors to rear porch
    s.win((tuple(f.T(-0.8,3.6)),tuple(f.T(0.8,3.6))),0.5,1.3,0.1,2.6,"door")  # board-and-batten Dutch door, front (west)
    for u in (-3.2,3.2,-6.2,6.2): _win(s,f,u,3.6,0.65,0,w=1.15,h0=0.9,h1=2.85)
    for u in (-4.5,0,4.5): _win(s,f,u,-3.6,0.55,0)  # rear windows onto porch
    for u in (-2.2,2.2): s.win((tuple(f.T(u-0.6,-3.6)),tuple(f.T(u+0.6,-3.6))),0.5,1.1,0.1,2.5,"door")
def refine(s):
    for x,y in ((2.2,5.5),(-0.8,-9.8)):  # brick chimneys at wing junctions, ~1 m above ridge (photo)
        s.box(x-0.58,x+0.58,y-0.58,y+0.58,3.5,7.6,mat='wall'); s.box(x-0.68,x+0.68,y-0.68,y+0.68,7.38,7.6,mat='trim')
    f=_bar(s,1)  # two front + one rear gable dormers, central section
    for u,v in ((-3.0,3.0),(3.0,3.0),(0.0,-3.0)):  # two front (west) + one rear dormer
        g=Frame(*f.T(u,v),75); g.walls(s.B,-0.8,0.8,-0.85,0.85,5.5,h0=4.0)
        g.gable(s.B,-0.8,0.8,-0.85,0.85,5.5,6.25,axis="v",over=0.15)
        s.win((tuple(g.T(-0.45,-0.85 if v<0 else 0.85)),tuple(g.T(0.45,-0.85 if v<0 else 0.85))),0.5,0.85,4.3,5.3,"rect")
    pf=Frame(5.5,-4.0,75)  # heavy porch timbers along its east (v=-2.2) edge
    for u in (-5,-2.5,0,2.5,5):
        x,y=pf.T(u,-2.0); s.column(x,y,0.55,3.0,0.17,mat='wall')
    x,y=f.T(0,4.6); s.box(x-1.1,x+1.1,y-0.7,y+0.7,0,0.4,mat='trim')  # front stoop
    s.pyramid(x,y,1.35,0.95,2.95,3.7)  # hooded stoop roof on brackets (approx.)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4/ridge 6.6 m (1.5 story), chimneys 7.6 m from Photos pp.1-2 proportions; Overture height 4.94 m between eave and ridge.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
