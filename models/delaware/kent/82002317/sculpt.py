#!/usr/bin/env python3
"""Elizabeth Stubbs House (Main St., Little Creek).
Evidence: NPS Text K-1510 + Photos viewed (front/side). Two-story frame weatherboard Second Empire house c.1866, 25x44 ft incl rear wings, brick pier foundation, grey slate concave mansard on front section with gable dormers + patterned slate, oversized dentil cornice/lintels, scroll dormer trim, full-facade porch wrapping south side on square columns (floor removed by 1980), two-story rear wing under larger shallow tin gable encompassing both rear wings, one-story lean-to at extreme rear, three-bay side-hall plan.
MATCH: top candidate, point-in-footprint, score 90, dist 0, area 137.5m2. Footprint at 18deg reads front mansard block east (u3.6..10.8) + rear wings west; porch/lean-to inside outline. Anchor unverified.
Frame u at 18 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82002317"; NAME="Elizabeth Stubbs House"; GERS="135283b9-2d81-4675-a410-c51f9f6e911d"
ANG=18; EAVE=6.0; TOTAL=9.6
WALL=[0.96, 0.94, 0.9, 1]; ROOF=[0.22, 0.23, 0.26, 1]; ACCENT=[0.16, 0.18, 0.17, 1]; TEXTURE="weatherboard"
ANCHOR=(-75.44708090909091, 39.16331284545454)
FOOTPRINTS=[
 {'gersId': '135283b9-2d81-4675-a410-c51f9f6e911d', 'version': 4, 'outline': [[-75.4471317, 39.1633455], [-75.4471254, 39.1633292], [-75.4471748, 39.1633179], [-75.447158, 39.1632739], [-75.4470964, 39.163288], [-75.4470866, 39.1632622], [-75.4470224, 39.1632769], [-75.4470319, 39.1633018], [-75.4469539, 39.1633196], [-75.4469772, 39.1633808], [-75.4471317, 39.1633455]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000502047ce9ddc52c071395e81e8944340808ddab39ddc52c0ad3da2f8e79443401a660d839edc52c0fbacd799e79443404489963c9edc52c02b65be28e6944340330a383a9ddc52c025ea059fe6944340b65e1d119ddc52c025d698c6e59443401525d7039cdc52c09cd8e841e694434033b1af2b9cdc52c06030c912e794434075d487e49adc52c0dd651aa8e7944340b10342469bdc52c0ac657ca9e9944340502047ce9ddc52c071395e81e8944340",-75.44708090909091,39.16331284545454)
T,_th=uv_transform(ANG)
def _mansard(s):
    # Concave slate mansard as a tiered profile (steep at eave, easing to a
    # centred flat top), not a steep hip + offset box. Rings: (inset, height)
    prof=[(-0.35,6.0),(0.15,6.9),(0.55,7.8),(0.85,8.6),(1.0,9.15)]
    rings=[(2.8+i,9.4-i,-2.5+i,4.3-i,h) for i,h in prof]
    for (a0,a1,b0,b1,h0),(c0,c1,d0,d1,h1) in zip(rings,rings[1:]):
        s.B.roof_quad('roof',(s.T(a1,b0),h0),(s.T(a1,b1),h0),(s.T(c1,d1),h1),(s.T(c1,d0),h1))  # east/front
        s.B.roof_quad('roof',(s.T(a0,b1),h0),(s.T(a0,b0),h0),(s.T(c0,d0),h1),(s.T(c0,d1),h1))  # west
        s.B.roof_quad('roof',(s.T(a0,b0),h0),(s.T(a1,b0),h0),(s.T(c1,d0),h1),(s.T(c0,d0),h1))  # south
        s.B.roof_quad('roof',(s.T(a1,b1),h0),(s.T(a0,b1),h0),(s.T(c0,d1),h1),(s.T(c1,d1),h1))  # north
    a0,a1,b0,b1,h=rings[-1]; s.box(a0,a1,b0,b1,h-0.06,h+0.08,mat='roof')  # centred flat top
def massing(s):
    s.walls(2.8,9.4,-2.5,4.3,0,6.0)  # front section, facade east u=9.4
    _mansard(s)
    s.walls(-4.8,2.8,-3.9,2.9,0,5.2)  # rear wings, lower/narrower than front block
    s.roof_gable(-4.8,2.8,-3.9,2.9,5.2,6.9,axis="u",over=0.3)  # shallow tin gable
    s.walls(-7.5,-4.8,-1.9,2.6,0,2.9)  # one-story rear lean-to
    s.roof_shed_u(-7.5,-4.8,-1.9,2.6,2.6,3.3,over=0.2)
    s.box(9.4,10.75,-2.5,4.3,0,0.35,mat='trim'); s.box(2.8,10.75,-4.0,-2.5,0,0.35,mat='trim')  # porch deck, facade + south wrap
    # one continuous near-flat wraparound porch roof (not segmented sheds)
    s.box(9.3,10.85,-4.1,4.4,3.25,3.52,mat='roof'); s.box(2.8,10.85,-4.1,-2.4,3.25,3.52,mat='roof')

def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    W((9.4,-2.5),(9.4,4.3),[0.18,0.5],0.95,0.9,2.7); W((9.4,-2.5),(9.4,4.3),[0.18,0.5,0.82],0.95,3.7,5.5)  # 3-bay facade
    W((9.4,-2.5),(9.4,4.3),[0.82],1.05,0.35,2.75,"door")  # side-hall door
    W((2.8,-3.9),(2.8,-2.5),[0.5],0.9,0.9,2.6); W((-4.8,-3.9),(2.8,-3.9),[0.25,0.55,0.85],0.95,0.9,2.7); W((-4.8,-3.9),(2.8,-3.9),[0.4,0.75],0.9,3.6,4.9)  # south side (photo)
    W((-4.8,2.9),(2.8,2.9),[0.3,0.7],0.9,1.0,2.7); W((-4.8,2.9),(2.8,2.9),[0.3,0.7],0.9,3.6,4.9)  # north side inferred
    W((-7.5,-1.9),(-7.5,2.6),[0.35,0.7],0.85,0.9,2.4)  # lean-to rear
    s.dormer(9.35,0.0,"E",6.15,w=1.05,h=1.55,depth=1.25); s.dormer(9.35,2.9,"E",6.15,w=1.05,h=1.55,depth=1.25)  # facade gable dormers (photo: 2)
    s.dormer(6.1,-2.45,"S",6.15,w=1.0,h=1.5,depth=1.2); s.dormer(6.1,4.25,"N",6.15,w=1.0,h=1.5,depth=1.2)  # side dormers

def refine(s):
    s.band(2.8,9.4,-2.5,4.3,5.65,6.0,mat='trim',off=0.12)  # oversized dentil cornice
    for v in (4.15,1.55,-1.05): s.column(10.6,v,0.35,3.25,0.17)  # square porch columns, facade
    for u in (3.2,5.6,8.0): s.column(u,-3.85,0.35,3.25,0.17)  # south wrap columns
    s.chimney(0.5,1.8,5.2,7.9,w=0.75,mat='accent')  # stove flue chimney
    s.steps(((9.4,-2.5),(9.4,4.3)),0.82,w=1.8,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Front eave 6.0 m, mansard top 9.6 m from Photos (2-story + mansard dormers); no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
