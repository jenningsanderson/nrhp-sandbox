#!/usr/bin/env python3
"""Jefferson Lewis House (DE 42, Kenton).
Evidence: Text K-1285: "brick, 2-story, 3-bay, center-hall-plan house" c.1800, "completely stuccoed and painted white", "gable roof with gable-end interior chimneys", box cornice partial returns, late-19th-c. porch over facade entrance, north gable-end entrance with hood, "short frame wing on the rear" mid-19th-c. with rear gable chimney and enclosed porch either side, full basement. Photo p.1 view from East: white 3-bay facade, dark shutters, center porch on slender posts, chimneys at both gable ends.
MATCH: Top candidate chosen: exact Overture name "Jefferson Lewis House", polygon-overlap 1.00, score 47.9, dist 108.1 m to NRHP point (farm tract point, not house), area 217.1 m2. Larger unnamed 665 m2 candidate is farm buildings behind house per text, rejected.
Frame u at -34 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001349"; NAME="Jefferson Lewis House"; GERS="793d32cd-85fd-4569-b058-16178f61b29e"
ANG=-34; EAVE=6.0; TOTAL=9.2
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.12, 0.14, 0.13, 1]; TEXTURE="stucco"
ANCHOR=(-75.63268267272727, 39.213262436363635)
FOOTPRINTS=[
 {'gersId': '793d32cd-85fd-4569-b058-16178f61b29e', 'version': 2, 'outline': [[-75.6327367, 39.2133673], [-75.6328225, 39.2132842], [-75.632737, 39.2132368], [-75.6327474, 39.2132301], [-75.6326777, 39.2131927], [-75.6326536, 39.2132177], [-75.6326285, 39.2132029], [-75.6325892, 39.2132488], [-75.6326053, 39.2132571], [-75.6325748, 39.2132819], [-75.6327367, 39.2133673]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000a75e12c27ee852c096c4a39e4f9b4340126bf12980e852c073e08be54c9b4340077e54c37ee852c0df26ed574b9b43404268f3ee7ee852c0eb02b91f4b9b4340259a9bca7de852c07b1ffde5499b4340966c86657de852c0d436b4b74a9b43401f813ffc7ce852c0c8748d3b4a9b4340617369577ce852c0a4f496bc4b9b4340aeb1f09a7ce852c0e51137024c9b43408591031b7ce852c014aa40d24c9b4340a75e12c27ee852c096c4a39e4f9b4340",-75.63268267272727,39.213262436363635)
T,_th=uv_transform(ANG)

def massing(s):
    # Stage 5: compact 11.0x7.4 m main block (was 16.5 m stretched split
    # of the merged rectangle), facade kept at v=5.2, ridge lowered to
    # 8.6 m (~35 deg pitch); tight plinths, no full-extent slab.
    s.box(-7.45,3.85,-2.35,5.35,0,0.35,mat='trim'); s.box(-7.45,3.85,-6.25,-2.05,0,0.35,mat='trim')
    s.walls(-7.3,3.7,-2.2,5.2,0,6.0)  # main block, facade NE at v=5.2 (porch to v=7.0)
    s.roof_gable(-7.3,3.7,-2.2,5.2,6.0,8.6,axis="u",over=0.35)
    s.walls(-5.0,1.4,-6.1,-2.2,0,3.4)  # short rear frame wing
    s.roof_gable(-5.0,1.4,-6.1,-2.2,3.4,5.2,axis="v",over=0.3)
    s.walls(-7.3,-5.0,-6.1,-2.2,0,2.9); s.roof_shed_v(-7.3,-5.0,-6.1,-2.2,2.5,3.2)  # enclosed porch W of wing
    s.walls(1.4,3.7,-6.1,-2.2,0,2.9); s.roof_shed_v(1.4,3.7,-6.1,-2.2,2.5,3.2)  # enclosed porch E of wing

def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    W((-7.3,5.2),(3.7,5.2),[0.164,0.836],1.0,0.9,2.7); W((-7.3,5.2),(3.7,5.2),[0.164,0.5,0.836],1.0,3.7,5.4)  # regular 3-bay facade, centres -5.5/-1.8/1.9
    W((-7.3,5.2),(3.7,5.2),[0.5],1.15,0.35,2.75,"door")
    W((-7.3,-2.2),(-7.3,5.2),[0.5],1.05,0.35,2.6,"door"); W((-7.3,-2.2),(-7.3,5.2),[0.3,0.7],0.85,3.8,5.3)  # north gable entrance + windows
    W((3.7,5.2),(3.7,-2.2),[0.35,0.7],0.85,1.0,2.6); W((3.7,5.2),(3.7,-2.2),[0.35,0.7],0.85,3.8,5.3)
    W((-5.0,-6.1),(1.4,-6.1),[0.3,0.7],0.9,0.9,2.4); W((-7.3,-6.1),(-5.0,-6.1),[0.5],1.2,0.9,2.4); W((1.4,-6.1),(3.7,-6.1),[0.5],1.2,0.9,2.4)

def refine(s):
    s.band(-7.3,3.7,-2.2,5.2,5.75,6.0,mat='trim',off=0.08)  # box cornice
    s.chimney(-6.9,1.5,7.6,9.2,w=0.8,mat='wall'); s.chimney(3.3,1.5,7.6,9.2,w=0.8,mat='wall')  # gable-end interior chimneys
    s.chimney(-1.8,-5.7,4.3,5.8,w=0.65,mat='wall')  # rear wing chimney
    # facade entrance porch (Photo p.1): flat/shed roof on slender posts
    s.box(-3.9,0.3,5.2,7.0,0,0.35,mat='trim'); s.roof_shed_v(-3.9,0.3,5.2,7.0,3.35,2.95,over=0.15)
    for u in (-3.6,-1.8,0.0): s.column(u,6.8,0.35,2.95,0.07)
    s.roof_shed_u(-8.2,-7.3,0.7,2.3,3.1,2.75,over=0.1)  # hood over north gable entrance
    for u in (-5.5,-1.8,1.9):  # dark shutters flanking facade windows, both floors
        for du in (-0.75,0.75):
            (s.box(u+du-0.22,u+du+0.22,5.2,5.32,0.9,2.7,mat='accent') if u!=-1.8 else None); s.box(u+du-0.22,u+du+0.22,5.2,5.32,3.7,5.4,mat='accent')

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage 5: compact 11.0x7.4 m main block, eave 6.0/ridge 8.6 m, chimneys 9.2 m from Photo p.1 proportions (2-story).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
