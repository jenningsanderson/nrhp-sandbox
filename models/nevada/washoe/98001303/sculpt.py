#!/usr/bin/env python3
"""Landrum's Hamburger System No. 1 (1300 S. Virginia St., Reno).
Evidence: 1947 Valentine 'Little Chef' Art Moderne diner 10x24 ft one-story rectangular, flat roof smooth white porcelain-enameled steel panels rounded corners, green enamel entry pavilion/corner buttresses/foundation, entry pavilion curved upper edge above roof stainless door bull-nosed canopy, large fixed front window left of entry small square right, side sliders green awnings, neon belt; 216 sq ft rear addition c.1970 (Section 7; photo front).
MATCH: ACCEPT top: score 90, point-in, 195 m2 merged with adjacent commercial building vs diner+addition ~42 m2; model diner at NW portion, footprintProblem merged-footprint, anchor unverified.
Frame u at 112 deg from east (facade-parallel), v 90 deg CCW, front -v;
anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above.
Stage 5 fix (1 massing, 2 openings/features, 3 materials candidate, 4 judge gate, 5 fix)."""
import math, sys
from pathlib import Path
REF="98001303"; NAME="Landrum's Hamburger System No. 1"; GERS="057f1c06-70b4-4870-bedf-824252623463"
ANG=112; EAVE=3.4; TOTAL=4.2
WALL=[0.95, 0.94, 0.9, 1]; ROOF=[0.72, 0.7, 0.66, 1]; ACCENT=[0.25, 0.55, 0.45, 1]; TEXTURE="ashlar"
ANCHOR=(-119.8057872, 39.51154423636364)
FOOTPRINTS=[
 {'gersId': '057f1c06-70b4-4870-bedf-824252623463', 'version': 2, 'outline': [[-119.805647, 39.5114992], [-119.8056904, 39.5115914], [-119.805695, 39.5116012], [-119.8057593, 39.5115832], [-119.8057612, 39.5115871], [-119.8058639, 39.5115584], [-119.8058621, 39.5115545], [-119.8058742, 39.5115511], [-119.8058513, 39.5115026], [-119.80584, 39.5115057], [-119.8058148, 39.5114522], [-119.805647, 39.5114992]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c000000b6476fb88ff35dc010f747ce78c14340e0ac776e90f35dc01af5b5d37bc143403fe3c28190f35dc0144ceb257cc14340aa7c748f91f35dc06d97ec8e7bc14340b0986c9791f35dc01ac7a3af7bc14340bbe12d4693f35dc03effe2be7ac143407f25a13e93f35dc092cf2b9e7ac143402c6c617193f35dc0cd5da6817ac143401abc541193f35dc0d468cdea78c14340c173efe192f35dc0da9bce0479c143407f283d7892f35dc0cf3b044477c14340b6476fb88ff35dc010f747ce78c14340",-119.8057872,39.51154423636364)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-6.34,1.14,-3.49,0.61,0,0.45,mat='trim')  # foundation/plinth
    s.walls(-6.03,0.83,-3.35,0.47,0.45,3.4)  # main block rooted in footprint
    s.box(-6.25,1.05,-3.45,0.57,3.4,4.2,mat='trim')  # parapet/flat roof cap
    W((-6.03,-3.35),(0.83,-3.35),[0.12, 0.88],1.44,1.28,2.87,'rect')  # front floor 1
    W((0.83,0.47),(-6.03,0.47),[0.12, 0.88],1.38,1.28,2.87,'rect')  # rear floor 1 (documented rhythm)
    W((0.83,-3.35),(0.83,0.47),[0.12, 0.88],0.95,1.28,2.87,'rect')  # side E floor 1
    W((-6.03,0.47),(-6.03,-3.35),[0.12, 0.88],0.95,1.28,2.87,'rect')  # side W floor 1
    W((-6.03,-3.35),(0.83,-3.35),[0.5],1.50,0.45,3.00,'door')  # main entrance front centre
    s.box(-2.10,0.52,-3.65,-3.13,0,4.2,mat='accent')  # green enamel entry pavilion
    W((-2.10,-3.65),(0.52,-3.65),[0.5],1.25,0.1,2.5,'door')
    s.band(-6.03,0.83,-3.35,0.47,2.98,3.32,mat='trim',off=0.07)  # cornice/frieze band
    s.box(-6.38,-5.67,-3.50,-3.19,0.45,3.40,mat='trim')  # corner quoin/pilaster
    s.box(0.48,1.17,-3.50,-3.19,0.45,3.40,mat='trim')  # corner quoin/pilaster
    s.box(-6.38,-5.67,0.31,0.62,0.45,3.40,mat='trim')  # corner quoin/pilaster
    s.box(0.48,1.17,0.31,0.62,0.45,3.40,mat='trim')  # corner quoin/pilaster
    s.box(-4.66,-0.55,-3.54,-3.40,2.50,3.15,mat='accent')  # sign/marquee band (lettering not modelled)
    s.brackets(((-6.03,-3.35),(0.83,-3.35)),3.35,n=4)  # eave brackets/dentils front
    # stage-5: large front window L of entry, small square R, side awnings, rear addition
    W((-6.03,-3.42),(0.83,-3.42),[0.22],2.40,1.00,2.90,'rect')  # large fixed front window
    W((-6.03,-3.42),(0.83,-3.42),[0.86],0.80,1.40,2.40,'rect')  # small square window
    s.box(-6.25,-5.95,-2.60,0.20,2.55,2.80,mat='accent')  # green side awning
    s.walls(-4.50,0.20,0.47,3.30,0.45,3.00)  # c.1970 rear addition
    s.box(-4.65,0.35,0.35,3.45,3.00,3.45,mat='trim')  # addition flat roof
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4 m, total 4.2 m from Section 7 story count/dimensions + photo proportion; Overture height 4.394880771636963 (ML, checked not blindly used).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
