#!/usr/bin/env python3
"""Union Hotel (89002055), Main St. at Chapel St., Wakefield.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
1855 vernacular hotel, west corner Main/Chapel; 2.75-story gable main block NE facade parallel Main St, two 2.5-story rear wings + long rear wing around courtyard, continuous 1-story hip veranda on public facades, clapboard cornerboards, corrugated-metal gable roofs wide box cornices returns, 6/6 sash, dormers in photo. Photo 1 viewed (from Main/Chapel).
MATCH: REJECTED top 125584bd 79.3m2 12.5x6.3m NE of point: far too small for 4-component courtyard hotel. Chosen 76dc7ae1 score29.7 dist10.3m 542.9m2 concave courtyard-scale footprint SW of point; assumptive identity_held (no name in footprint, size/plan convergence).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -36.0deg, v depth/rear as noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="89002055"; NAME="Union Hotel"; GERS="76dc7ae1-cc7e-4ca2-9b8e-f80b77786d5b"
ANG=-36.0; EAVE=8.6; TOTAL=11.2
WALL=[0.55, 0.42, 0.34, 1]; ROOF=[0.62, 0.63, 0.64, 1]; ACCENT=[0.3, 0.24, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-71.0244181,43.4921226)
FOOTPRINTS=[
 {'gersId': '76dc7ae1-cc7e-4ca2-9b8e-f80b77786d5b', 'version': 4, 'outline': [[-71.0242444, 43.4922183], [-71.0244146, 43.4923086], [-71.0246408, 43.4920842], [-71.0244514, 43.4919837], [-71.0243691, 43.4920654], [-71.0243883, 43.4920756], [-71.0242444, 43.4922183]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000001d4762388dc151c0117f5e0201bf4540e022410290c151c01045dcf703bf45406d8901b793c151c06df0749dfcbe4540dad59a9c90c151c021d56652f9be45401ce269438fc151c0203fc0fffbbe4540ecb9f1938fc151c06d945055fcbe45401d4762388dc151c0117f5e0201bf4540",-71.0244181,43.4921226)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing / Stage 2 openings / Stage 3 refinement (final script folds all)
    s.walls(-11.9,5.1,7.6,16.8,0,8.6); s.roof_gable(-11.9,5.1,7.6,16.8,8.6,11.2,axis='u',over=0.35)
    s.walls(-12.1,-6.2,-8.0,7.6,0,7.4); s.roof_gable(-12.1,-6.2,-8.0,7.6,7.4,9.7,axis='v',over=0.3)
    s.walls(1.0,6.9,-8.0,10.2,0,7.4); s.roof_gable(1.0,6.9,-8.0,10.2,7.4,9.7,axis='v',over=0.3)
    s.walls(-12.1,6.9,-14.0,-8.0,0,7.4); s.roof_gable(-12.1,6.9,-14.0,-8.0,7.4,9.7,axis='u',over=0.3)
    s.band(-11.9,5.1,7.6,16.8,0,0.7,mat='accent',off=0.05)
    # Openings/features
    F=((-11.9,16.8),(5.1,16.8))
    for t in (0.1,0.28,0.46,0.64,0.82):
        if t!=0.46: s.win(F,t,0.9,1.2,3.1)  # stage6 centre bay = door
        s.win(F,t,0.9,4.3,6.2); s.win(F,t,0.8,6.9,8.3)
    s.win(F,0.46,1.3,0.3,3.2,'door')  # centred main entrance, regular 5-bay front
    for seg in (((-12.1,-8.0),(-12.1,16.8)),((6.9,10.2),(6.9,-14.0))):
        for t in (0.15,0.35,0.55,0.75,0.92):
            s.win(seg,t,0.85,1.2,3.0); s.win(seg,t,0.85,4.2,6.1)
    Bk=((6.9,-14.0),(-12.1,-14.0))
    for t in (0.12,0.3,0.48,0.66,0.84):
        s.win(Bk,t,0.75,1.1,2.8); s.win(Bk,t,0.75,4.1,5.9)  # rear wing: smaller sash
    # Materials/refinement
    s.box(-12.4,5.6,16.8,18.3,3.35,3.6,mat='roof')
    for u in range(-12,6,3): s.column(u,18.1,0.3,3.35,0.11)
    s.box(-13.6,-12.1,-8.0,16.8,3.35,3.6,mat='roof'); s.box(6.9,8.4,-8.0,10.2,3.35,3.6,mat='roof')
    # Stage-5: veranda columns + decks + rails on ALL public facades
    # (side verandas were unsupported slabs), corner posts shared
    s.box(-13.55,-12.1,-8.0,16.8,0,0.3,mat='trim'); s.box(6.9,8.35,-8.0,10.2,0,0.3,mat='trim')
    s.box(-12.4,5.6,16.8,18.25,0,0.3,mat='trim')
    for v in range(-7,17,3): s.column(-13.35,v,0.3,3.35,0.11)
    for v in range(-7,10,3): s.column(8.15,v,0.3,3.35,0.11)
    s.rail(((-13.4,-7.8),(-13.4,16.6)),0.3,1.15,n=28)
    s.rail(((8.2,-7.8),(8.2,10.0)),0.3,1.15,n=20)
    s.rail(((-12.2,18.15),(5.4,18.15)),0.3,1.15,n=20)
    # cornerboards on the main block; dormers on the wing roofs too
    for u in (-11.85,4.75): s.box(u,u+0.32,16.8,16.94,0.3,8.4,mat='trim')
    for v in (-4.0,2.0): s.dormer(-10.7,v,'W',7.5,w=1.3,h=1.5,depth=1.6)
    for v in (-3.0,3.0): s.dormer(5.5,v,'E',7.5,w=1.3,h=1.5,depth=1.6)
    for u in (-8.5,-3.4,1.7): s.dormer(u,15.2,'N',8.7,w=1.5,h=1.7,depth=1.8)
    s.chimney(-9.0,12.2,9.5,12.4,w=0.9,mat='accent'); s.chimney(2.5,12.2,9.5,12.4,w=0.9,mat='accent')
    s.chimney(-9.2,-2.0,8.4,11.0,w=0.85,mat='accent'); s.chimney(4.0,-2.0,8.4,11.0,w=0.85,mat='accent')
    s.steps(F,0.46,w=2.2,top=0.4,n=2)
    # stage6 (nomination text): courtyard elevations + open passageways
    # penetrating wing first stories at rear ends (south passage lattice-
    # enclosed), wide box cornices on all four components, wing cornerboards,
    # exposed-basement band on rear wing. Identity still size/plan only.
    NI=((-6.2,-8.0),(-6.2,7.6)); SI=((1.0,10.2),(1.0,-8.0))
    for t in (0.3,0.5,0.7,0.9): s.win(NI,t,0.85,1.2,3.0); s.win(NI,t,0.85,4.2,6.1)
    for t in (0.15,0.35,0.55,0.75): s.win(SI,t,0.85,1.2,3.0); s.win(SI,t,0.85,4.2,6.1)
    s.win(NI,0.08,1.4,0.1,2.6,'door')  # north-wing courtyard passageway
    s.win(SI,0.92,1.4,0.1,2.6,'door')  # south-wing courtyard passageway
    for h in (0.4,1.1,1.8,2.45): s.seg((1.0,-7.45),(1.0,-6.05),h,h+0.09,mat='trim',off=0.14)  # lattice enclosure
    MS=((5.1,7.6),(-11.9,7.6)); RN=((-12.1,-8.0),(6.9,-8.0))
    for t in (0.35,0.5,0.65): s.win(MS,t,0.85,1.2,3.0); s.win(MS,t,0.85,4.2,6.1)
    for t in (0.35,0.65): s.win(RN,t,0.8,1.2,3.0); s.win(RN,t,0.8,4.2,6.1)
    s.win(RN,0.5,1.2,0.2,3.0,'door')  # courtyard door, rear wing
    for (a,b,c,d,e) in ((-11.9,5.1,7.6,16.8,8.6),(-12.1,-6.2,-8.0,7.6,7.4),(1.0,6.9,-8.0,10.2,7.4),(-12.1,6.9,-14.0,-8.0,7.4)):
        s.band(a,b,c,d,e-0.38,e-0.02,mat='trim',off=0.1)  # wide box cornice/frieze
    for u,v in ((-12.1,-8.0),(-6.2,-8.0),(1.0,-8.0),(6.9,-8.0),(-12.1,-14.0),(6.9,-14.0)):
        s.box(u-0.15,u+0.15,v-0.15,v+0.15,0,7.4,mat='trim')  # wing cornerboards
    s.band(-12.1,6.9,-14.0,-8.0,0,1.0,mat='accent',off=0.06)  # exposed basement, rear wing
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 8.6m/ridge 11.2m 2.75-story; wings 7.4/9.7m 2.5-story, photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
