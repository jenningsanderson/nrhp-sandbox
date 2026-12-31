#!/usr/bin/env python3
"""Burton Hardware Store (High St. and Spring Alley, Seaford).
Evidence: NPS Text Section 7 + Photos pp.1-6 viewed (exterior p.3, interior timbers p.1). Burton Brothers hardware store c.1900, High St + Spring Alley: roughly square two-story frame building, low-pitched roof, facade two identical storefronts facing High Street (east hardware, west ex-theatre/appliance), original plate-glass street level, elaborate pressed-metal cornice imitating cast-iron/wood, three second-story windows on each facade element bracketed with tin trim/urn panels, second pressed-steel cornice over sign above storefronts, pressed sheet-metal imitation rusticated cement blocks on facade and east (Spring Alley) wall, west party wall unembellished.
MATCH: top candidate point-in-footprint score 90, 201 m2, clean rotated rectangle 19.3x12.6 m at frame -65 deg (facade NE long side, alley end SE). Brimming Horn candidate rejected by name/distance. Identity confident by point+form; anchor unverified.
Frame u at -65 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78000927"; NAME="Burton Hardware Store"; GERS="11bc6d73-c7e6-4f39-8e71-8665144bf81c"
ANG=-65; EAVE=7.6; TOTAL=8.5
WALL=[0.79, 0.76, 0.69, 1]; ROOF=[0.36, 0.35, 0.34, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="ashlar"
ANCHOR=(-75.61043502, 38.64144878)
FOOTPRINTS=[
 {'gersId': '11bc6d73-c7e6-4f39-8e71-8665144bf81c', 'version': 2, 'outline': [[-75.6104287, 38.6415284], [-75.6105568, 38.6414776], [-75.6104254, 38.6413367], [-75.6103355, 38.6413728], [-75.6104287, 38.6415284]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000008cc2894311e752c044ba449a1d5243406d16d45c13e752c0ec8e20f01b5243407469b23511e752c0be1c2c52175243409f05a1bc0fe752c0a0450081185243408cc2894311e752c044ba449a1d524340",-75.61043502,38.64144878)
T,_th=uv_transform(ANG)

# Actual footprint corners in frame: facade v~4.3 u-7.7..11.3, west end
# depth to v-8.25, east (Spring Alley) end only to v-4.48, rear edge diagonal.
FP=[(-7.74,4.22),(-7.36,-8.25),(11.58,-4.48),(11.27,4.29)]
def massing(s):
    s.prism([(-7.9,4.45),(-7.55,-8.45),(11.8,-4.65),(11.45,4.5)],0,0.3,mat='trim',cap='trim')
    s.prism(FP,0,7.6,mat='wall',cap='roof')  # walls on footprint, flat deck at cornice
    # low-pitched roof largely hidden behind parapet cornice (text/Photo p.3):
    # shallow inset raised deck, top 8.05, no prominent hip
    s.prism([(-6.9,3.5),(-6.6,-7.4),(10.7,-3.9),(10.5,3.5)],7.6,8.05,mat='roof',cap='roof')
def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    # two identical storefronts: plate glass + door each
    for c in (-2.75,6.75):
        for du in (-3.65,-1.85,1.85,3.65):  # plate panes clear of centre door (c+/-0.65)
            s.win(((c+du-0.8,4.3),(c+du+0.8,4.3)),0.5,1.55,0.45,3.15,"rect")
        s.win(((c-0.65,4.3),(c+0.65,4.3)),0.5,1.25,0.2,3.15,"door")
        W((-7.7,4.3),(11.6,4.3),[(c-2.9+7.7)/19.3,(c+7.7)/19.3,(c+2.9+7.7)/19.3],1.05,4.75,6.75)  # 3 upper windows each element
    W((11.27,4.29),(11.58,-4.48),[0.22,0.5,0.78],0.85,4.75,6.4)  # Spring Alley east wall
    W((11.27,4.29),(11.58,-4.48),[0.3,0.7],0.85,1.1,2.6)
    W((11.58,-4.48),(-7.36,-8.25),[0.2,0.4,0.6,0.8],0.95,4.75,6.5)  # diagonal rear upper (inferred rhythm)
    W((11.58,-4.48),(-7.36,-8.25),[0.5],1.1,0.2,2.6,"door")
    # west party wall (u=-7.7) left blank per text
def refine(s):
    # pressed-metal cornice on facade + east (Spring Alley) wall only;
    # west party wall unembellished (text), rear plain
    s.seg((-7.74,4.4),(11.27,4.47),7.05,7.8,mat='trim'); s.seg((11.45,4.29),(11.76,-4.48),7.05,7.8,mat='trim')
    s.seg((-7.74,4.34),(11.27,4.41),6.8,7.05,mat='trim'); s.seg((11.39,4.29),(11.7,-4.48),6.8,7.05,mat='trim')
    s.seg((-7.7,4.52),(11.6,4.52),3.3,4.15,mat='accent')  # sign band over storefronts (lettering not modelled)
    s.seg((-7.7,4.58),(11.6,4.58),4.15,4.42,mat='trim')  # pressed-steel cornice over sign
    for u in (-7.55,1.95,11.45): s.box(u-0.28,u+0.28,4.28,4.52,0.3,7.05,mat='trim')  # facade pilasters
    for c in (-2.75,6.75):  # tin trim panels bracketing upper windows
        for du in (-2.9,0,2.9):
            s.box(c+du-0.72,c+du+0.72,4.3,4.42,6.75,6.95,mat='trim'); s.box(c+du-0.72,c+du+0.72,4.3,4.42,4.5,4.72,mat='trim')
            s.box(c+du-0.3,c+du+0.3,4.42,4.5,6.78,6.92,mat='accent'); s.box(c+du-0.3,c+du+0.3,4.42,4.5,4.53,4.69,mat='accent')  # urn-panel insets
    for h in (5.0,5.9): s.seg((-7.7,4.36),(11.6,4.36),h,h+0.09,mat='trim')  # rusticated block courses, facade

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Facade eave/cornice 7.6 m, low-pitch roof ridge 8.5 m from Photos p.3 proportions (two stories, tall storefront); Overture height 4.42 m is below two-story eave, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
