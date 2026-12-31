#!/usr/bin/env python3
"""St. Luke's Protestant Episcopal Church (Front St., Seaford).
Evidence: NPS Text Section 7 + Photos pp.1-8 viewed (church pp.5 west tower, p.7 side; pp.1,3 parish house, NOT modelled). Brick (common bond) late Gothic Revival, reconstructed 1904 on 1843 walls/chancel: battlemented three-story tower with lancet windows and canopied front (west) door, lancets flanking tower, three sets of lancet stained-glass windows in side walls, slate gable roof with exposed rafters/flared eave over two-story nave, one-story chancel with more pronounced flare, concrete buttresses added 1943.
MATCH: top candidate chosen, exact name, point-in-footprint, score 140; parish house candidate d4cabaff (45 m, 532 m2) rejected by name/use. Footprint reads as tower (west) + nave/chancel rectangle; chancel inset east is inferred from p.7. Anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="77000400"; NAME="St. Luke's Protestant Episcopal Church"; GERS="00ba341d-f35d-4d00-9899-b92d82538458"
ANG=0; EAVE=4.4; TOTAL=12.6
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.16, 0.2, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-75.60883933333334, 38.64377247777778)
FOOTPRINTS=[
 {'gersId': '00ba341d-f35d-4d00-9899-b92d82538458', 'version': 2, 'outline': [[-75.6086851, 38.6438184], [-75.6089038, 38.6438161], [-75.6089033, 38.6437876], [-75.6089445, 38.6437872], [-75.6089437, 38.6437465], [-75.6089029, 38.6437469], [-75.6089023, 38.6437144], [-75.6086833, 38.6437168], [-75.6086851, 38.6438184]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000008459b2f4e652c012482ea4685243403fdaa447f8e652c0b311e390685243404bfb8b45f8e652c001c9cfa16752434010255af2f8e652c0adca749e67524340bc26ffeef8e652c00d350a4966524340227cde43f8e652c06033654c66524340633d5a41f8e652c06dfbc33b65524340c4c7ccaaf4e652c061f1e54f65524340008459b2f4e652c012482ea468524340",-75.60883933333334,38.64377247777778)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-9.25,-5.4,-3.05,1.75,0,0.3,mat='trim'); s.box(-5.7,13.65,-6.5,5.2,0,0.3,mat='trim')  # plinths follow footprint blocks
    s.walls(-9.1,-5.5,-2.9,1.6,0,11.2)  # three-story west tower
    s.walls(-5.6,6.0,-6.3,5.0,0,4.4)  # nave
    s.roof_gable(-5.6,6.0,-6.3,5.0,4.4,9.6,axis="u",over=0.45)  # steep slate gable
    s.walls(6.0,13.5,-6.3,5.0,0,3.9)  # one-story chancel, full width of east footprint block
    s.roof_gable(6.0,13.5,-6.3,5.0,3.9,7.2,axis="u",over=0.5)  # lower chancel roof, step down from nave
    s.box(-9.1,-5.5,-2.9,1.6,11.2,11.85,mat='roof')  # tower cap behind solid parapet
def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="gothic": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    W((-9.1,-2.9),(-9.1,1.6),[0.5],1.9,0.15,3.3)  # canopied west door (gothic)
    W((-9.1,-2.9),(-9.1,1.6),[0.36,0.64],0.55,5.4,7.4)  # tower mid lancets
    W((-9.1,-2.9),(-9.1,1.6),[0.28,0.5,0.72],0.7,8.9,11.0)  # triple lancet belfry
    W((-9.1,1.6),(-5.5,1.6),[0.5],0.8,9.0,10.8); W((-5.5,-2.9),(-9.1,-2.9),[0.5],0.8,9.0,10.8)  # side belfry lancets
    W((-5.6,1.6),(-5.6,5.0),[0.5],0.9,1.2,4.0); W((-5.6,-6.3),(-5.6,-2.9),[0.5],0.9,1.2,4.0)  # flanking tower
    for v,sgn in ((-6.3,1),(5.0,-1)):  # three sets of paired lancets, both side walls
        for cu in (-3.4,0.2,3.8):
            for du in (-0.55,0.55): s.win(((cu+du-0.4,v),(cu+du+0.4,v)),0.5,0.72,1.15,3.95,"gothic")
    W((6.0,-6.3),(13.5,-6.3),[0.35],0.8,1.2,3.2); W((6.0,-6.3),(13.5,-6.3),[0.72],1.0,0.15,2.5,"door")  # chancel S, door Photo p.7
    W((13.5,-6.3),(13.5,5.0),[0.34,0.5,0.66],0.7,1.1,3.4)  # east chancel lancets
    W((13.5,5.0),(6.0,5.0),[0.5],0.8,1.2,3.2)
def refine(s):
    # solid battlemented parapet (Photo p.5): continuous parapet wall to
    # 11.85, then broad low merlons with narrow crenels, top 12.45
    s.band(-9.1,-5.5,-2.9,1.6,11.2,11.85,mat='wall',off=0.14)
    for u in (-8.6,-7.3,-6.0):
        s.box(u-0.5,u+0.5,-3.08,-2.72,11.85,12.45,mat='wall'); s.box(u-0.5,u+0.5,1.42,1.78,11.85,12.45,mat='wall')
    for v in (-2.35,-0.65,1.05):
        s.box(-9.28,-8.92,v-0.48,v+0.48,11.85,12.45,mat='wall'); s.box(-5.68,-5.32,v-0.48,v+0.48,11.85,12.45,mat='wall')
    s.band(-9.1,-5.5,-2.9,1.6,8.55,8.8,mat='trim',off=0.09)  # string course
    s.band(-9.1,-5.5,-2.9,1.6,11.0,11.25,mat='trim',off=0.09)
    # concrete buttresses (1943) between lancet sets, both sides, two tiers
    for u in (-5.2,-1.6,2.0,5.6):
        s.box(u-0.38,u+0.38,-7.0,-6.25,0,2.2,mat='roof'); s.box(u-0.32,u+0.32,-6.75,-6.25,2.2,3.9,mat='roof')  # concrete-grey, not pale trim
        s.box(u-0.38,u+0.38,4.95,5.7,0,2.2,mat='roof'); s.box(u-0.32,u+0.32,4.95,5.45,2.2,3.9,mat='roof')
    # canopied front door: steep gable canopy on posts + steps
    s.roof_gable(-10.3,-9.0,-2.0,0.7,3.35,4.35,axis="u",over=0.15)
    s.column(-10.05,-1.75,0.3,3.35,0.09); s.column(-10.05,0.45,0.3,3.35,0.09)
    s.steps(((-9.1,-2.9),(-9.1,1.6)),0.5,w=2.2,top=0.35,n=2)
    s.band(-5.6,6.0,-6.3,5.0,4.15,4.4,mat='trim',off=0.07)  # eave course / exposed-rafter line

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Nave eave 4.4/ridge 9.6 m, tower parapet 12.6 m from Photos pp.5,7 proportions (three-story battlemented tower); Overture height 4.83 m is below nave ridge, not used as total.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
