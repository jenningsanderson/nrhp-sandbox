#!/usr/bin/env python3
"""St. Peter's Episcopal Church (312 N. Division St., Carson City).
Evidence: St. Peter's Episcopal Church, 312 N Division (1867-68, enlarged 1873-74). NPS Text Section 7 + Photos viewed. Original 46x27 ft with tower/steeple topped by cross; enlarged 24 ft (auditory 70 ft), two wings same height as main (lecture/Sunday-school 58x21 ft together), gallery E end entered from tower vestibule, overall about 25x81 ft 3x6 bays (HABS), medieval/classical origins, coloured leaded glass intersecting-tracery windows, arcaded chancel screen inside.
MATCH: Top score 39.6 (>=34), dist 0.4 m, margin 13.1. Duplicate flag: same GERS was top candidate for Curry House 87000501 - resolved, church keeps 50dfb49a, Curry reassigned to named d9750916.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78003215"; NAME="St. Peter's Episcopal Church"; GERS="50dfb49a-20a2-445d-87d9-0df23806d8bb"
ANG=0; EAVE=6.0; TOTAL=19.2
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.3, 0.28, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-119.7700187,39.1656782)
FOOTPRINTS=[
 {'gersId': '50dfb49a-20a2-445d-87d9-0df23806d8bb', 'version': 2, 'outline': [[-119.7700442, 39.1657571], [-119.7701858, 39.1657574], [-119.7701862, 39.1656001], [-119.7700487, 39.1655999], [-119.7700486, 39.1656369], [-119.769796, 39.1656365], [-119.7697958, 39.1657186], [-119.7700443, 39.1657191], [-119.7700442, 39.1657571]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000005ede776748f15dc037ca558737954340fdb561b94af15dc0f508da893795434027350fbb4af15dc06fdb526232954340f3b4577a48f15dc0455ca560329543402855ec7948f15dc06341069733954340dd25715644f15dc00f43ab933395434048669a5544f15dc061ab5f4436954340283ee36748f15dc049699148369543405ede776748f15dc037ca558737954340",-119.7700187,39.1656782)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    # Round 1: footprint lock + massing
    s.box(-16.8,14.2,-9.0,9.0,0,0.6,mat='trim')
    s.walls(-13,13,-4.0,4.0,0.6,6.0)  # nave E-W
    s.walls(6,13,-8.6,-4.0,0.6,6.0); s.walls(6,13,4.0,8.6,0.6,6.0)  # separate E wings (stage 5)
    s.roof_gable(-13,9,-4.0,4.0,6.0,10.0,axis='u',over=0.5)  # nave roof, stops at wings
    s.roof_gable(6,13,-8.6,-4.0,6.0,9.2,axis='u',over=0.45)  # S wing roof
    s.roof_gable(6,13,4.0,8.6,6.0,9.2,axis='u',over=0.45)  # N wing roof
    s.walls(-16.2,-13.2,-1.9,1.9,0.6,12.0)  # slimmed W tower
    s.walls(-16.0,-13.4,-1.6,1.6,12.0,14.2)  # belfry stage
    s.pyramid(-14.7,0,1.55,1.85,14.2,18.2)  # slender steep steeple
    s.box(-14.82,-14.58,-0.12,0.12,18.2,19.2,mat='accent')  # cross upright
    s.box(-15.15,-14.25,-0.1,0.1,18.7,18.95,mat='accent')  # cross arm
    # Round 2: openings / identity features
    W((-16.2,-1.9),(-16.2,1.9),[0.5],1.5,0.7,3.6,'gothic')
    W((-16.2,-1.9),(-16.2,1.9),[0.5],1.0,7.5,10.8,'gothic')
    W((-16.0,-1.6),(-16.0,1.6),[0.5],0.95,12.5,13.9,'gothic')  # belfry openings
    W((-16.0,1.6),(-13.4,1.6),[0.5],0.95,12.5,13.9,'gothic'); W((-13.4,-1.6),(-16.0,-1.6),[0.5],0.95,12.5,13.9,'gothic')
    for sgn in (-1,1):
        W((-12,sgn*4.0),(5,sgn*4.0),[0.14,0.34,0.54,0.74,0.92],1.15,1.8,5.2,'gothic')
        W((6.5,sgn*8.6),(12.5,sgn*8.6),[0.25,0.5,0.75],1.15,1.8,5.2,'gothic')
    W((13,-8.6),(13,8.6),[0.18,0.5,0.82],1.3,1.8,5.4,'gothic')
    s.steps(((-16.2,-1.9),(-16.2,1.9)),0.5,w=2.2,top=0.6,n=3)
    # Round 3: materials / refinement (candidate, pending judge)
    s.band(-13,13,-4.0,4.0,5.55,6.0,mat='trim',off=0.12)
    s.band(-16.2,-13.2,-1.9,1.9,11.5,12.0,mat='trim',off=0.16)
    s.band(-16.0,-13.4,-1.6,1.6,13.9,14.2,mat='trim',off=0.14)  # belfry cornice
    for u,v in ((-16.2,-1.9),(-16.2,1.9)): s.box(u-0.28,u+0.28,v-0.28,v+0.28,0.6,12.0,mat='trim')
    # Stage 5 tracery: small disc lights over nave/wing arches (intersecting-tracery approx)
    for sgn in (-1,1):
        W((-12,sgn*4.02),(5,sgn*4.02),[0.14,0.34,0.54,0.74,0.92],0.55,5.15,5.72,'disc')
        W((6.5,sgn*8.62),(12.5,sgn*8.62),[0.25,0.5,0.75],0.55,5.15,5.72,'disc')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Nave eave 6.0 m / ridge 10 m; tower+belfry+spire+cross total 19.2 m (stage 5) photo proportion; Overture 5.81 m ML ~ eave.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
