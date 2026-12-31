#!/usr/bin/env python3
"""Wilmington Amtrak Station (Front and French Sts., Wilmington).
Evidence: NPS Text Sec.7 + Photos 1-4 viewed. Furness station 1905-08, about 160x200 ft; tracks run through building dividing upper floors; north building facing Front St three stories, hipped roof, bracketted/dentil cornice, clock tower at Front/French corner; larger south building hipped roof, dentil cornice above street floor, modillion eave cornice, Roman arches over top-story windows with belt course and medallions; brick/brownstone/terra-cotta. MATCH: top candidate 'Wilmington Station' score51.6 dist9.3m area3047.5 chosen; candidate2 Pennsylvania Railroad Office Building (south, separate contributing building) NOT modelled, flagged complex; viaduct/platforms east modelled only as low canopy slab within footprint. Footprint decomposition in u(SE)/v(NE) frame: north block, south block, track-level gap, east platform extension, NW clock-tower protrusion.
Anchor = footprint ring vertex-mean, never the NRHP point. No procedural
generator; explicit dimensions from evidence above. Frame u at -28 deg
from east, v 90 deg CCW."""
import math, sys
from pathlib import Path
REF="76000581"; NAME="Wilmington Amtrak Station"; GERS="da78cba9-bdbd-431f-b1db-4b3c79f87273"
ANG=-28; EAVE=11.0; TOTAL=18.0
WALL=[0.52,0.30,0.24,1]; ROOF=[0.25,0.27,0.30,1]; ACCENT=[0.14,0.16,0.20,1]; TEXTURE="brick"
ANCHOR=(-75.55094231000001, 39.737003959999996)
FOOTPRINTS=[
 {'gersId': 'da78cba9-bdbd-431f-b1db-4b3c79f87273', 'version': 2, 'outline': [[-75.5511121, 39.7371674], [-75.5511146, 39.7371636], [-75.5512859, 39.73691], [-75.5512872, 39.7369079], [-75.5513616, 39.7367982], [-75.5508815, 39.7366012], [-75.5508154, 39.7367066], [-75.5506709, 39.7366454], [-75.5505001, 39.7369256], [-75.5505854, 39.7369611], [-75.5506601, 39.7369918], [-75.5506383, 39.7370235], [-75.5506274, 39.73704], [-75.5506149, 39.7370588], [-75.5510568, 39.7372393], [-75.5511285, 39.7372223], [-75.5511501, 39.7371907], [-75.5511356, 39.7371848], [-75.5511077, 39.7371736], [-75.5511121, 39.7371674]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000014000000837baf6b45e352c0b35659805bde434048d62b7645e352c09ce678605bde4340bdcfa74448e352c0350c1f1153de434005ad1b4a48e352c0ff5481ff52de43404c112a8249e352c0376046674fde43402c9e7aa441e352c0e118b8f248de434086483c8f40e352c0a9dfe0664cde4340f89628313ee352c0dadf7e654ade4340767cc5643be352c0e7cafb9353de4340eda98bca3ce352c04c76c7bd54de4340932ddc033ee352c0c8354fbf55de4340349b6ca83de352c015713ac956de434004d2b47a3de352c003eca35357de43402e0c47463de352c0509d58f157de4340428fbd8344e352c0b8697ddb5dde434030d978b045e352c0e230e24c5dde4340faab110b46e352c02ab5cd435cde4340536a40ce45e352c0dd8d4f125cde4340b9043b5945e352c0bfbc5bb45bde4340837baf6b45e352c0b35659805bde4340",-75.55094231000001,39.737003959999996)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-21.5,38.0,-24.5,10.5,0,0.35,mat='trim')
    s.walls(-21.1,37.5,-24.0,10.1,0,4.6)  # street/main floor, full station plan
    s.box(-21.1,37.5,-10.0,10.1,4.6,4.85,mat='roof')  # track/platform level slab (dark, between north/south blocks)
    s.walls(-21.1,21.9,10.1,18.5,0,11.0)  # north (Front St) building
    # Stage 5: low boxy hip roofs barely rising behind the cornices
    # (Photos 1-2/4), not steep pyramids.
    s.roof_hip(-21.1,21.9,10.1,18.5,11.0,11.9,5.0,over=0.45)
    s.walls(-21.1,25.5,-36.9,-10.0,4.6,11.0)  # larger south building above tracks
    s.walls(-21.1,25.5,-36.9,-24.0,0,4.6)
    s.roof_hip(-21.1,25.5,-36.9,-10.0,11.0,12.1,9.0,over=0.45)
    s.walls(-25.4,-20.9,9.9,18.5,0,16.2)  # clock tower, Front/French corner
    s.roof_hip(-25.4,-20.9,9.9,18.5,16.2,18.0,2.2,over=0.25)  # low hip cap, ridge along v
    # East platforms: two thin open canopies flanking the track void,
    # on slender columns, within the footprint extension (not a slab block).
    for v0,v1 in ((-24.0,-12.5),(-1.5,10.1)):
        s.box(25.5,39.0,v0,v1,5.02,5.18,mat='roof')
        for u in (27,31,35,38.6):
            s.column(u,v0+0.4,0,5.02,0.13); s.column(u,v1-0.4,0,5.02,0.13)
def openings(s):
    # north Front-St facade: arched upper windows, street entrances
    for t in [i/12 for i in range(1,12)]:
        s.win(((-21.1,18.5),(21.9,18.5)),t,1.5,1.0,3.9,"arch")
        s.win(((-21.1,18.5),(21.9,18.5)),t,1.3,5.6,8.0,"arch")
        s.win(((-21.1,18.5),(21.9,18.5)),t,1.3,8.6,10.6,"arch")
    # south river facade: Roman arches top story (text), paired below
    for t in [i/11 for i in range(1,11)]:
        s.win(((25.5,-36.9),(-21.1,-36.9)),t,1.6,8.4,10.7,"arch")
        s.win(((25.5,-36.9),(-21.1,-36.9)),t,1.4,5.4,7.8,"arch")
        s.win(((25.5,-36.9),(-21.1,-36.9)),t,1.5,0.9,3.8,"arch")
    # west French-St end + tower clock/arch (Photo 3)
    for t in (0.2,0.4,0.6,0.8):
        s.win(((-21.1,-24.0),(-21.1,10.1)),t,1.7,0.8,4.0,"arch")
        s.win(((-21.1,-36.9),(-21.1,-10.0)),t,1.4,8.4,10.7,"arch")
    s.win(((-25.4,9.9),(-25.4,18.5)),0.5,2.6,12.6,15.4,"disc")
    s.win(((-25.4,18.5),(-20.9,18.5)),0.5,2.6,12.6,15.4,"disc")
    s.win(((-25.4,9.9),(-25.4,18.5)),0.5,2.0,7.5,11.0,"arch")
    s.win(((-25.4,9.9),(-25.4,18.5)),0.5,2.2,0.4,4.2,"door")
    for t in (0.25,0.5,0.75):  # east ends, inferred rhythm
        s.win(((21.9,10.1),(21.9,18.5)),t,1.3,5.6,8.0,"arch")
        s.win(((25.5,-36.9),(25.5,-10.0)),t,1.4,8.4,10.7,"arch")
    # Inner track/platform faces: regular arched openings, not blank walls.
    for t in [i/12 for i in range(1,12)]:
        s.win(((21.9,10.1),(-21.1,10.1)),t,1.3,5.6,8.0,"arch")
        s.win(((21.9,10.1),(-21.1,10.1)),t,1.3,8.6,10.6,"arch")
    for t in [i/11 for i in range(1,11)]:
        s.win(((-21.1,-10.0),(25.5,-10.0)),t,1.4,5.4,7.8,"arch")
        s.win(((-21.1,-10.0),(25.5,-10.0)),t,1.6,8.4,10.7,"arch")
    # South building: round medallions between the top-story Roman arches
    # (text: "Round medallions occur between the arches").
    for i in range(9):
        s.win(((25.5,-36.9),(-21.1,-36.9)),(i+1.5)/11,0.8,9.85,10.65,"disc")
def refine(s):
    s.band(-21.1,21.9,10.1,18.5,10.55,11.05,mat='trim',off=0.16)  # bracketted cornice
    s.band(-21.1,25.5,-36.9,-10.0,10.55,11.05,mat='trim',off=0.16)  # modillion cornice
    s.band(-21.1,25.5,-36.9,-10.0,4.35,4.75,mat='trim',off=0.13)  # dentil cornice above street floor
    s.band(-21.1,37.5,-24.0,10.1,4.35,4.65,mat='trim',off=0.10)  # water table / platform edge
    s.band(-25.4,-20.9,9.9,18.5,11.3,11.75,mat='trim',off=0.18)
    s.band(-25.4,-20.9,9.9,18.5,15.7,16.25,mat='trim',off=0.20)
    s.brackets(((-21.1,18.5),(21.9,18.5)),10.55,n=22)
    s.brackets(((25.5,-36.9),(-21.1,-36.9)),10.55,n=22)
    # Belt course linking the south top-story arches (text), below medallions.
    s.box(-21.1,25.5,-37.06,-36.84,9.48,9.68,mat='trim')
    # Stage 5: invented roof chimneys/vents removed (none in text/photos).

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"North/south eave 11.0 m (three stories over street floor), low hip ridges 11.9/12.1 m barely behind cornices (Photos 1-2/4), clock tower hip cap 18.0 m; no Overture height.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
