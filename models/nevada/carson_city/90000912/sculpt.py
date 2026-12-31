#!/usr/bin/env python3
"""Carson City Civic Auditorium (813 N. Carson St., Carson City).
Evidence: Carson City Civic Auditorium, 813 N Carson (1938-39, Lehman Ferris, PWA). NPS Text Section 7 + Photos viewed. Single-story symmetrically massed monumentally scaled, steel skeleton red-brick sidewalls, multiple-gable asbestos-cement roof, I-shaped plan, moulded wooden cornice, W main gable sawtooth brick + corbelled arcade Romanesque Revival, main entry large semicircular fanlight frosted glass, decorative concrete surround, two octagon-panelled door sets scrolled Romanesque columns, CIVIC AUDITORIUM incised arch (lettering not modelled), N/S facades five pairs round-arch metal-sash windows soldier voussoirs, raised concrete basement square paired casements, brick water table. Faces W to N Carson, Ann St N.
MATCH: REASSIGNED: NRHP point (-119.75617,39.15991) is ~1 km SE of 813 N Carson and top candidate 51908590 is a house there (rejected); chosen named 59e2131a 'Carson City Civic Auditorium' (651 m2, 38.4x16.8 m at -119.7665,39.1689) from tranche candidate pool by name/address/size. Flagged, anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="90000912"; NAME="Carson City Civic Auditorium"; GERS="59e2131a-b8bb-4550-93b0-90542ffd58b4"
ANG=0; EAVE=7.5; TOTAL=11.4
WALL=[0.62, 0.34, 0.27, 1]; ROOF=[0.44, 0.42, 0.4, 1]; ACCENT=[0.84, 0.8, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-119.7665035,39.168903900000004)
FOOTPRINTS=[
 {'gersId': '59e2131a-b8bb-4550-93b0-90542ffd58b4', 'version': 2, 'outline': [[-119.7667268, 39.1689798], [-119.7667268, 39.168828], [-119.7662802, 39.168828], [-119.7662802, 39.1689798], [-119.7667268, 39.1689798]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000dfbd480d12f15dc0a2574d21a1954340dfbd480d12f15dc01553e9279c954340a1a41bbc0af15dc01553e9279c954340a1a41bbc0af15dc0a2574d21a1954340dfbd480d12f15dc0a2574d21a1954340",-119.7665035,39.168903900000004)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    # Stage 5: W fanlight/doors, sawtooth+corbel arcade, 5 pairs N/S, basement
    s.box(-19.6,19.6,-8.8,8.8,0,1.0,mat='trim')
    s.walls(-19.2,-12,-8.4,8.4,1.0,7.5); s.walls(-12,14,-6.6,6.6,1.0,7.5); s.walls(14,19.2,-8.4,8.4,1.0,7.5)
    s.roof_gable(-12,19.2,-6.6,6.6,7.5,11.4,axis='u',over=0.5)
    s.roof_gable(-19.2,-12,-8.4,8.4,7.5,10.6,axis='v',over=0.45)
    s.roof_gable(14,19.2,-8.4,8.4,7.5,10.2,axis='v',over=0.45)
    s.win(((-19.2,-8.4),(-19.2,8.4)),0.5,5.6,4.55,7.45,'arch')
    for v in (-1.9,-0.95,0,0.95,1.9): s.box(-19.42,-19.24,v-0.05,v+0.05,4.55,7.0,mat='trim')
    s.box(-19.42,-19.24,-2.7,2.7,4.48,4.62,mat='accent')
    W((-19.2,-8.4),(-19.2,8.4),[0.39,0.61],1.85,1.05,4.35,'door')
    for v in (-3.35,0,3.35):
        s.column(-19.75,v,1.0,4.5,0.3); s.box(-19.95,-19.55,v-0.28,v+0.28,4.5,4.85,mat='accent')
    W((-19.2,-8.4),(-19.2,8.4),[0.13,0.87],1.25,2.3,6.3,'arch')
    for i in range(11):
        t=i/10; v=-8.2+8.2*t; h=7.65+2.75*t
        s.box(-19.62,-19.34,v-0.3,v+0.3,h-0.42,h,mat='accent')
        s.box(-19.62,-19.34,-v-0.3,-v+0.3,h-0.42,h,mat='accent')
    s.brackets(((-19.62,-8.4),(-19.62,8.4)),7.62,n=18)
    s.box(-19.7,-19.38,-3.6,3.6,7.62,8.12,mat='accent')
    s.steps(((-19.2,-8.4),(-19.2,8.4)),0.5,w=8.0,top=1.0,n=4)
    for sgn in (-1,1):
        seg=((-11,sgn*6.6),(13,sgn*6.6))
        for c in (-8.6,-3.9,0.8,5.5,10.2):
            for du in (-0.85,0.85): s.win(seg,(c+du+11)/24,1.15,2.45,6.65,'arch')
            s.win(seg,(c+11)/24,1.7,0.22,0.92)
        a=((-19.2,sgn*8.4),(-12,sgn*8.4)) if sgn>0 else ((-12,sgn*8.4),(-19.2,sgn*8.4))
        s.win(a,0.5,1.2,2.6,6.2,'arch')
        a=((14,sgn*8.4),(19.2,sgn*8.4)) if sgn>0 else ((19.2,sgn*8.4),(14,sgn*8.4))
        s.win(a,0.5,1.2,2.6,6.2,'arch')
    W((19.2,-8.4),(19.2,8.4),[0.25,0.5,0.75],1.25,2.45,6.5,'arch')
    s.band(-19.2,19.2,-6.6,6.6,7.02,7.5,mat='trim',off=0.16)
    s.band(-12,14,-6.6,6.6,1.0,1.38,mat='accent',off=0.12)
    s.band(-19.2,-12,-8.4,8.4,7.02,7.5,mat='trim',off=0.16)
    s.band(14,19.2,-8.4,8.4,7.02,7.5,mat='trim',off=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.5 m monumental single story + basement / gable total 11.4 m photo proportion; candidate Overture 7.58 m matches eave.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
