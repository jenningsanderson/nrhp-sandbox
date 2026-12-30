#!/usr/bin/env python3
"""Harrison's Guest House (1001 F St., Las Vegas).
Evidence: Harrison's Guest House (c.1942, 1001 F St). NPS Text Section 7 read in detail; Photos PDF not digitized, text-only label. 1,716 sq ft, 1.5-story bungalow, mostly rectangular with small north ell, medium-pitch front gable roof boxed/bracketed eaves, stucco over frame (some painted brick), east facade full-width one-story hipped-roof porch on four square stucco posts, picture window flanking entry, blonde brick external chimney south near SE corner, boxed bay south (1985), rear painted-brick additions; contributing 1955 guest house NW, symmetrical stucco, side-gabled salt-box-like roof, centred front-gabled porch, two 1/1 windows flanking entry. Carport (late 1990s, non-historic) not modelled as historic massing.
MATCH: ACCEPT top: score 90.0, point-in-footprint, 252.1 m2, margin 58.9. Footprint covers main house + ell + guest house; both contributing buildings modelled inside it.
Frame u at 2 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="15000009"; NAME="Harrison's Guest House"; GERS="740bb43b-1abe-4bd7-9334-ab61cb5eed3b"
ANG=2; EAVE=3.6; TOTAL=6.2
WALL=[0.9, 0.86, 0.78, 1]; ROOF=[0.38, 0.34, 0.32, 1]; ACCENT=[0.3, 0.26, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-115.1497537625, 36.18207085)
FOOTPRINTS=[
 {'gersId': '740bb43b-1abe-4bd7-9334-ab61cb5eed3b', 'version': 2, 'outline': [[-115.1496602, 36.1820719], [-115.1496625, 36.182139], [-115.1497778, 36.1821363], [-115.149776, 36.1820866], [-115.1498876, 36.182084], [-115.1498842, 36.1819867], [-115.1496895, 36.1819911], [-115.1496923, 36.1820712], [-115.1496602, 36.1820719]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000d220600894c95cc0a202cc214e17424002bc051294c95cc0bf29ac5450174240ad2aa0f595c95cc00df5053e50174240726e13ee95c95cc019051c9d4e174240dc0429c297c95cc0fc8f4c874e174240fa4be6b397c95cc04b6716574b1742407ec3448394c95cc0df54ff7b4b174240a23d038f94c95cc091c5ec1b4e174240d220600894c95cc0a202cc214e174240",-115.1497537625,36.18207085)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind,mat)
    s.box(-12.1,8.5,-9.1,7.4,0,0.4,mat='trim')
    s.walls(-1.0,6.2,-7.5,3.5,0.4,3.6)  # main bungalow
    s.walls(-1.0,4.5,3.5,7.2,0.4,3.4)  # north ell
    s.roof_gable(-1.0,6.2,-7.5,3.5,3.6,6.2,axis='u',over=0.45)  # front gable to E
    s.roof_gable(-1.0,4.5,3.5,7.2,3.4,5.4,axis='v',over=0.4)
    s.walls(6.2,8.4,-7.5,3.5,0.4,2.9,sides='NS')  # full-width E porch, open east side
    s.roof_hip(6.2,8.4,-7.5,3.5,2.9,3.9,1.4,over=0.3)
    s.walls(-11.8,-5.5,-8.8,-2.5,0.4,3.2)  # 1955 guest house, NW/W
    s.roof_gable(-11.8,-5.5,-8.8,-2.5,3.2,5.0,axis='u',over=0.4)
    W((6.2,-7.5),(6.2,3.5),[0.5],1.15,0.4,2.7,'door')
    W((6.2,-7.5),(6.2,3.5),[0.22,0.8],1.7,1.0,2.7)  # picture windows
    W((-1.0,-7.5),(6.2,-7.5),[0.25,0.6,0.88],1.0,1.1,2.8)
    W((-1.0,3.5),(-1.0,-7.5),[0.3,0.65],1.0,1.1,2.8)
    W((4.5,7.2),(-1.0,7.2),[0.35,0.7],1.0,1.1,2.8)
    W((-8.65,-8.8),(-8.65,-2.5),[0.5],1.05,0.4,2.6,'door')  # guest house entry (S-facing approx)
    W((-11.8,-8.8),(-5.5,-8.8),[0.25,0.75],0.95,1.1,2.7)
    for v in (-7.0,-3.4,0.2,3.0): s.column(8.15,v,0.4,2.9,0.17)  # four square porch posts
    s.chimney(5.4,-7.7,2.6,6.0,0.9,mat='trim')  # blonde brick chimney, S/SE (pale trim mat)
    s.box(1.2,3.4,-8.15,-7.5,0.5,2.9,mat='wall')  # boxed bay, S
    s.brackets(((8.55,-7.5),(8.55,3.5)),3.55,n=7)
    s.steps(((8.4,-7.5),(8.4,3.5)),0.5,w=1.8,top=0.4,n=3)

    # Stage-5 fix: open hipped porch on four square posts, picture window,
    # blonde chimney, symmetrical guest house with centred front-gabled porch.
    s.box(6.1,8.55,-7.65,3.65,0.28,0.48,mat='trim')  # porch deck
    for v in (-7.0,-3.4,0.2,3.0):
        s.box(7.92,8.38,v-0.23,v+0.23,0.4,2.9,mat='trim')  # square stucco posts
    s.box(7.95,8.4,-7.55,3.55,2.62,2.92,mat='trim')  # porch beam
    W((6.2,-7.5),(6.2,3.5),[0.22,0.8],2.05,0.95,2.75)  # enlarged picture windows
    s.box(1.05,3.55,-8.3,-7.45,2.82,3.02,mat='trim')  # boxed-bay cap, S
    W((1.2,-8.15),(3.4,-8.15),[0.5],1.5,1.05,2.65)  # boxed-bay window
    # Guest house: centred front-gabled porch (salt-box massing retained),
    # paired 1/1 windows flanking the entry, symmetric shutters.
    s.walls(-9.9,-7.4,-9.35,-8.8,0.4,2.75,sides='EW')
    s.roof_gable(-9.9,-7.4,-9.35,-8.8,2.75,3.65,axis='v',over=0.22)
    for u in (-9.65,-7.65): s.column(u,-9.22,0.4,2.75,0.12)
    for u in (-10.55,-6.75):
        s.box(u-0.62,u-0.42,-8.92,-8.78,1.05,2.75,mat='trim')
        s.box(u+0.42,u+0.62,-8.92,-8.78,1.05,2.75,mat='trim')
    s.steps(((-9.9,-9.35),(-7.4,-9.35)),0.5,w=1.5,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6 m, front-gable ridge 6.2 m (1.5 story); Overture height 3.23 m rejected as ML eave-only.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
