#!/usr/bin/env python3
"""Soda Springs City Hall (93000385), 109 S. Main St., Soda Springs, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (west and
north/west views, 12 Aug 1992). 1902 one-story-plus-basement random-rubble
lava-rock (basalt) hall by Sam Gagon, narrow west front to Main St: single
central entrance flanked by a window each side, main level elevated ~3 ft
above grade approached by a later concrete porch/steps, lava-rock belt
course capped with cement at main-floor level, double-hung 1/1 wooden sash
headed by segmental brick arches at main level and basement. Stepped
"boomtown" false front above the first level covering the gable end:
pressed-metal face molded to replicate rock-faced stone, capped with wooden
moldings in a simple cornice. Gabled roof now metal (originally wood
shingles), ridge running east behind the false front, brick chimney on the
ridge. 1950 brick fire/ambulance addition and 1978 addition at the east end
and a later south awning are NOT modelled: only the 1902 hall.
MATCH (reassigned): chosen GERS 8cda659f-b8ea-4805-85e6-2ee03be0aa2e v1,
score 36.2, dist 3.8 m, area 148.7 m2, sources OpenStreetMap -- the narrow
10.3 m west front at 109 S. Main, 14.4 m deep east. REJECTED point-in-
footprint top candidate 89f1eba7-8c06-4156-8b23-ae02e42a4236 v2 (score
104.2, 374.5 m2, named Soda Springs Fire Department Station 1): that is the
newer 1950/1978 fire additions east of the hall, not the 1902 building.
Also rejected name-exact 7bed108e (510.4 m2, 247.6 m south: the present-day
city hall). Anchor = footprint ring vertex-mean, never the NRHP point.
Frame: u = north-south width 10.3 m at 90 deg (+u north), v = east-west
depth 14.4 m (+v west, front facade at v=+7.2).
Heights inferred from photo proportion + documented ~3 ft raised main
level; no Overture height on the chosen footprint. Segmental arches are
approximated by the library arch opening. South/east elevations are
undocumented in the photos and follow the documented north/west rhythm.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="93000385"; NAME="Soda Springs City Hall"; GERS="8cda659f-b8ea-4805-85e6-2ee03be0aa2e"
ANG=90; EAVE=4.8; TOTAL=7.7; W=10.3; D=14.4; RIDGE=6.9
WALL=[0.20, 0.19, 0.18, 1]; ROOF=[0.58, 0.60, 0.61, 1]; ACCENT=[0.42, 0.20, 0.15, 1]; TEXTURE="stone"
ANCHOR=(-111.6032599,42.656630675)
FOOTPRINTS=[
 {'gersId': '8cda659f-b8ea-4805-85e6-2ee03be0aa2e', 'version': 1, 'outline': [[-111.6033484, 42.6566782], [-111.6033474, 42.6565836], [-111.6031727, 42.6565844], [-111.6031711, 42.6566765], [-111.6033484, 42.6566782]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000003869b429de65bc0827f00080e5445401bc8693e9de65bc0838b70ee0a544540c315ab619ae65bc02a8826f50a5445401c19f55a9ae65bc0a0c6bdf90d54454003869b429de65bc0827f00080e544540",-111.6032599,42.656630675)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2))            # west front (narrow, to Main St)
Bk=((W2,-D2),(-W2,-D2))         # east rear, abuts 1950 addition
N=((W2,-D2),(W2,D2))            # north long side
S=((-W2,D2),(-W2,-D2))          # south long side
def build(stage=3):
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint massing -- lava-rock block, metal gable roof with
    # ridge east-west, stepped pressed-metal false front over the west gable.
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,RIDGE,axis="v",over=0.35)
    s.box(-3.4,3.4,D2-0.38,D2+0.02,EAVE,7.6,mat='trim')       # false front, raised centre
    s.box(-W2,-3.4,D2-0.38,D2+0.02,EAVE,6.1,mat='trim')       # false front, south step
    s.box(3.4,W2,D2-0.38,D2+0.02,EAVE,6.1,mat='trim')         # false front, north step
    if stage<2: return s
    # Stage 2: openings/features -- belt course at raised main floor,
    # segmental-arch sash, central west door flanked by windows.
    s.band(-W2,W2,-D2,D2,0.82,1.04,mat='trim',off=0.09)       # cement-capped belt course
    s.win(F,0.5,1.2,0.95,3.35,'door')                          # central entrance (+transom)
    for u in (-3.1,3.1):
        s.win(F,(u+W2)/W,1.1,1.55,3.75,'arch')                 # flanking main-level sash
        s.win(F,(u+W2)/W,0.8,0.18,0.72,'arch')                 # basement sash
    for v in (4.8,1.6,-1.6,-4.8):                              # north rhythm (photo)
        s.win(N,(v+D2)/D,1.0,1.55,3.7,'arch')
    for v in (3.2,-3.2):
        s.win(N,(v+D2)/D,0.75,0.18,0.7,'arch')                 # north basement sash
    for v in (4.8,1.6,-1.6,-4.8):                              # south, undocumented: same rhythm
        s.win(S,(D2-v)/D,1.0,1.55,3.7,'arch')
    for u in (-2.6,2.6):                                       # east rear, undocumented
        s.win(Bk,(W2-u)/W,1.0,1.55,3.7,'arch')
    s.chimney(0,2.8,6.1,TOTAL,w=0.85,mat='accent')             # ridge chimney (north photo)
    if stage<3: return s
    # Stage 3: refinement -- false-front cornice moldings + pressed-metal
    # panel banding, eave band, concrete porch/steps, plaque, basement exit.
    s.box(-3.62,3.62,D2-0.45,D2+0.16,7.6,7.72,mat='trim')      # centre cornice molding
    s.box(-W2-0.14,-3.28,D2-0.45,D2+0.16,6.1,6.22,mat='trim')  # south step cornice
    s.box(3.28,W2+0.14,D2-0.45,D2+0.16,6.1,6.22,mat='trim')    # north step cornice
    for h in (5.5,6.3,7.1):                                    # pressed-metal joint banding
        s.box(-3.4,3.4,D2+0.02,D2+0.09,h,h+0.07,mat='accent')
    s.band(-W2,W2,-D2,D2,4.55,EAVE,mat='trim',off=0.08)        # eave band under metal roof
    s.box(-1.7,1.7,D2,D2+1.15,0,0.95,mat='trim')               # later concrete porch
    s.steps(F,0.5,w=2.6,top=0.95,n=5)                          # porch steps to Main St
    s.box(-0.85,0.85,D2+0.02,D2+0.12,3.95,4.45,mat='accent')   # plaque over entrance (photo)
    s.box(-W2-0.95,-W2,3.9,5.7,0,1.15,mat='trim')              # south basement-exit enclosure
    s.roof_shed_u(-W2-0.95,-W2,3.9,5.7,1.05,1.3,over=0.12)     # its shed cap
    s.cyl(0,-4.6,0.14,6.7,7.35,mat='trim')                     # small ridge vent (north photo)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8m/total 7.7m (false front 7.6m, ridge 6.9m, chimney 7.7m) from photo proportion + documented ~3ft raised main level; no Overture height on chosen footprint.",photo_credit="NRHP nomination Photos PDF")
def main():
    rounds=HERE/"rounds"; rounds.mkdir(exist_ok=True)
    for stage in (1,2,3):
        print(REF,"stage",stage,write_model(SPEC,build(stage).B.g,rounds,f"stage-{stage}"))
    print(REF,write_model(SPEC,build(3).B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
