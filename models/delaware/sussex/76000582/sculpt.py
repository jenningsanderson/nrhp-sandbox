#!/usr/bin/env python3
"""Indian River Life Saving Service Station (N of Bethany Beach on DE 14, Bethany Beach).
Evidence: NPS Text Section 7 + Photos pp.1-4 viewed (p.1 gable/boat-door view, p.3 west elevation). 1874 federal design, board-and-batten frame, 1.5 stories, wide overhanging eaves, shed-roofed wing on back, porch on front obscuring ornate roof bracketing, lookout cupola on roof, stands on pilings. Photos: white siding, dark steep shingle roof, big boat/garage door in gable end with two tall windows + decorative brackets above, small hip dormers, pyramidal cupola, brick chimney + stovepipe, X-brace side door.
MATCH: Chosen top candidate 6bfa792c score 55.3 dist 6.9m area 188.4m2, named 'Indian River Life Saving Station' name-sim 0.89. Identity confident. Footprint decomposes as main block + west shed wing + east porch strip; separate 92f9fc3e 10m2 candidate is the cupola footprint, faaabdbf is 'Surfboat', both rejected as main. Anchor unverified.
Frame u at 3 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="76000582"; NAME="Indian River Life Saving Service Station"; GERS="6bfa792c-b16a-40d1-871f-c1eebd20d975"
ANG=3; EAVE=3.4; TOTAL=10.2
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.28, 0.25, 0.23, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="board"
ANCHOR=(-75.06698772, 38.633798739999996)
FOOTPRINTS=[
 {'gersId': '6bfa792c-b16a-40d1-871f-c1eebd20d975', 'version': 1, 'outline': [[-75.0670222, 38.6338492], [-75.0670849, 38.633847], [-75.0670784, 38.6337359], [-75.0670395, 38.6337373], [-75.0670378, 38.6337083], [-75.0669696, 38.6337107], [-75.066937, 38.6337119], [-75.0669419, 38.6337957], [-75.0669187, 38.6337966], [-75.0669212, 38.6338393], [-75.066944, 38.6338385], [-75.0669447, 38.6338503], [-75.0669749, 38.6338493], [-75.0669785, 38.6338563], [-75.0670225, 38.6338548], [-75.0670222, 38.6338492]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000010000000c8467b174ac452c0424c78f8215143408ce3761e4bc452c078d503e621514340279133034bc452c08b660a421e51434093020b604ac452c0afe0c84d1e51434021a6e9584ac452c015da835a1d514340e074dc3a49c452c009d0a56e1d5143401c7920b248c452c003cbb6781d514340dbceadc648c452c037ecad37205143406aff5e6548c452c072a83a3f205143402e5adb6f48c452c0b3356ca52151434076aa7ccf48c452c00d39b69e21514340fe486cd248c452c0a787b20122514340c949175149c452c0d70b4ff92151434040c2306049c452c0896e0734225143402766bd184ac452c0d134722722514340c8467b174ac452c0424c78f821514340",-75.06698772,38.633798739999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    for u,v in ((-4.6,-9.4),(3.6,-9.4),(-4.6,5.3),(3.6,5.3),(-7.9,-6.1),(-7.9,5.3)): s.box(u-0.18,u+0.18,v-0.18,v+0.18,0,0.45,mat='trim')
    s.walls(-4.9,4.0,-9.8,5.7,0.45,3.4)
    s.roof_gable(-4.9,4.0,-9.8,5.7,3.4,8.0,axis='v',over=0.7)
    s.walls(-8.2,-4.9,-6.5,5.7,0.45,2.6)
    s.roof_shed_u(-8.2,-4.9,-6.5,5.7,2.6,4.3,over=0.25)
    s.box(4.0,6.0,-0.5,4.2,0.2,0.45,mat='trim')
    s.roof_shed_u(4.0,6.0,-0.5,4.2,3.5,2.85,over=0.2)
    for v in (-0.2,1.85,3.9): s.column(5.8,v,0.45,2.85,r=0.11)
    s.walls(-1.65,0.75,-3.8,-1.4,7.1,8.85)
    s.pyramid(-0.45,-2.6,1.55,1.55,8.85,10.2)

    S=((-4.9,-9.8),(4.0,-9.8)); Wst=((-8.2,5.7),(-8.2,-6.5)); E=((4.0,-9.8),(4.0,5.7)); N=((4.0,5.7),(-4.9,5.7))
    W(S,[0.5],3.3,0.45,3.35,'door')
    W(S,[0.36,0.64],0.95,4.3,6.5)
    W(Wst,[0.18,0.36,0.54,0.72,0.88],0.9,1.1,2.45)
    W(Wst,[0.08],1.0,0.45,2.5,'door')
    W(E,[0.15,0.35,0.75,0.9],0.9,1.1,2.6); W(E,[0.55],1.05,0.45,2.6,'door')
    W(N,[0.35,0.65],0.9,1.1,2.6); W(N,[0.5],0.8,4.3,5.8)
    for v in (-5.5,1.5):
        s.dormer(2.9,v,'E',4.6,w=1.0,h=1.05,depth=1.25); s.dormer(-3.8,v,'W',4.6,w=1.0,h=1.05,depth=1.25)
    W(((-1.65,-3.8),(0.75,-3.8)),[0.3,0.7],0.75,7.9,8.65)
    W(((0.75,-3.8),(0.75,-1.4)),[0.5],0.9,7.9,8.65); W(((-1.65,-1.4),(-1.65,-3.8)),[0.5],0.9,7.9,8.65)

    s.band(-4.9,4.0,-9.8,5.7,3.85,4.05,mat='trim',off=0.08)
    for u in (-3.9,-1.6,0.7,3.1): s.box(u-0.09,u+0.09,-10.15,-9.75,5.6,6.9,mat='trim')
    s.chimney(-2.6,4.6,6.4,8.9,w=0.8,mat='accent')
    s.cyl(1.6,-2.6,0.09,7.4,9.6,mat='accent')
    s.steps(((4.0,1.2),(4.0,2.6)),0.5,w=1.4,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4/ridge 8.0/cupola top 10.2 m from Photos pp.1,3 proportions (1.5-story, steep roof, lookout cupola); no Overture height.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
