#!/usr/bin/env python3
"""Jonathan Woodley House (Main St., Little Creek).
Evidence: NPS Text K-1460 + Photos viewed (front/gable, rear wing, privy not modelled). Two-story frame principal block, wide weatherboard painted white, gable standing-seam tin roof, box cornice, three-bay facade, entrance right, full-facade hip-roof porch on four turned posts with sawn brackets, panelled/louvered shutters, Greek Revival doorway; rear wing one-story-and-attic gable perpendicular to main axis, two gable dormers per slope with cresting, brick interior end chimney at rear of wing; sheds behind not modelled.
MATCH: top candidate score 34.4, dist 5.6m, area 143.2m2; clean rectangle 16.3x8.7m at 18deg = main block+porch west, rear wing east. Second candidate similar rectangle south is neighbour. Anchor unverified.
Frame u at 18 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82002318"; NAME="Jonathan Woodley House"; GERS="d7b07bf0-83d3-452a-a70c-9c1c354843a2"
ANG=18; EAVE=5.8; TOTAL=7.9  # stage 5: ridge lowered, pitch ~39 deg per facade photo
WALL=[0.94, 0.92, 0.88, 1]; ROOF=[0.52, 0.53, 0.52, 1]; ACCENT=[0.2, 0.22, 0.2, 1]; TEXTURE="weatherboard"
ANCHOR=(-75.44639708, 39.1628738)
FOOTPRINTS=[
 {'gersId': 'd7b07bf0-83d3-452a-a70c-9c1c354843a2', 'version': 4, 'outline': [[-75.4464815, 39.162886], [-75.4464503, 39.1628106], [-75.4462704, 39.1628555], [-75.4463017, 39.1629309], [-75.4464815, 39.162886]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000003831242793dc52c0f67ccd72d9944340857247a492dc52c098384dfad6944340104bb9b18fdc52c0a33cf372d89443408d69013590dc52c0018173ebda9443403831242793dc52c0f67ccd72d9944340",-75.44639708,39.1628738)
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-5.2,0.0,-5.2,3.5,0,5.8)  # principal block, facade west u=-5.2
    s.roof_gable(-5.2,0.0,-5.2,3.5,5.8,7.9,axis="v",over=0.35)  # ridge parallel facade, gable ends N/S
    s.walls(0.0,9.6,-3.6,1.6,0,3.2,mat='trim')  # rear wing, asbestos shingling differentiated from white weatherboard
    s.roof_gable(0.0,9.6,-3.6,1.6,3.2,5.4,axis="u",over=0.3,gable='trim')
    # footprint uv bounds u[-6.53,9.78] v[-5.30,3.53]: porch kept inside west outline, wing/main inside E/S
    s.box(-6.5,-5.2,-5.2,3.5,0,0.4,mat='trim')  # porch deck
    s.roof_hip(-6.55,-5.0,-5.3,3.6,3.25,3.95,inset=0.85,over=0.12)  # full-facade hip porch roof

def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    W((-5.2,-5.2),(-5.2,3.5),[0.2,0.52],0.95,0.95,2.75); W((-5.2,-5.2),(-5.2,3.5),[0.2,0.52,0.84],0.9,3.75,5.45)  # 3-bay facade
    W((-5.2,-5.2),(-5.2,3.5),[0.84],1.05,0.4,2.8,"door")  # entrance to the right
    W((-5.2,-5.2),(0.0,-5.2),[0.55],0.95,1.0,2.7); W((-5.2,-5.2),(0.0,-5.2),[0.44,0.56],0.35,6.1,7.3)  # south gable + paired narrow attic lights (photo)
    W((0.0,3.5),(-5.2,3.5),[0.45],0.9,1.0,2.7); W((0.0,3.5),(-5.2,3.5),[0.45],0.9,3.75,5.45)  # north gable inferred
    W((0.5,-3.6),(9.2,-3.6),[0.25,0.6,0.9],0.9,0.9,2.5); W((0.5,1.6),(9.2,1.6),[0.3,0.7],0.9,0.9,2.5)  # wing sides
    W((9.6,-3.6),(9.6,1.6),[0.5],0.9,0.9,2.5)
    for u in (2.8,6.4):
        s.dormer(u,-3.15,"S",3.35,w=0.95,h=1.25,depth=1.15); s.dormer(u,1.15,"N",3.35,w=0.95,h=1.25,depth=1.15)  # two dormers per wing slope

def refine(s):
    s.band(-5.2,0.0,-5.2,3.5,5.55,5.8,mat='trim',off=0.09)  # box cornice
    for v in (-4.7,-1.8,1.1,3.1): s.column(-6.45,v,0.4,3.25,0.09)  # four turned porch posts
    s.brackets(((-6.45,-5.0),(-6.45,3.3)),3.25,n=8)  # sawnwork brackets
    for v in (-3.46,-0.68):  # lower panelled shutters
        for dv in (-0.72,0.72): s.box(-5.34,-5.2,v+dv-0.2,v+dv+0.2,0.95,2.75,mat='accent')
    for v in (-3.46,-0.68,2.11):  # upper louvered shutters (photo/text)
        for dv in (-0.7,0.7): s.box(-5.34,-5.2,v+dv-0.19,v+dv+0.19,3.75,5.45,mat='accent')
    s.chimney(9.0,-1.0,4.6,6.6,w=0.8,mat='accent')  # brick end chimney, rear of wing
    s.steps(((-5.2,-5.2),(-5.2,3.5)),0.84,w=1.7,top=0.4,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 5.8/ridge 7.9 m, wing ridge 5.4 m from Photos (stage 5 pitch fix); Overture height 3.61 m is not total, unused.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
