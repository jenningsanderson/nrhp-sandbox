#!/usr/bin/env python3
"""Smith Chapel (13000009), 45 Mill Pond Rd., Durham.
Evidence read/viewed: NPS nomination Section 7 + photos. 1900 Late Gothic Revival memorial chapel, ashlar granite, rectangular approx. 17.5x27.5 ft per nomination, steep slate gable roof, low parapets with smooth granite caps, Celtic/Ionic cross on front (NE) gable, diagonal corner buttresses + mid-side buttresses, double-lancet stained glass on long elevations (2 bays), larger Gothic windows on gable ends, 6-ft-3 double-leaf front doors under Gothic tracery window, stone flue chimney at rear. Photos embedded in Text PDF (interior viewed); Photos PDF not digitized.
MATCH: Top candidate score 37.5, dist 2.5 m, area 138.5 m2, OSM; 15.4x9.2 m rectangle at chapel site, long axis NE. Identity confident, BUT footprint is ~1.8x nomination plan dimensions (5.3x8.4 m) - modelled rooted in footprint per brief, size discrepancy flagged identity_held for judge. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 58.2 deg from east (footprint axes, see build dimensions).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="13000009"; NAME="Smith Chapel"; GERS="f8e36ee4-c869-4705-887a-d5d70fc21768"
ANG=58.2; EAVE=3.4; TOTAL=7.0
WALL=[0.62, 0.6, 0.56, 1]; ROOF=[0.3, 0.32, 0.36, 1]; ACCENT=[0.35, 0.3, 0.55, 1]; TEXTURE="ashlar"
ANCHOR=(-70.9237718,43.129793449999994)
FOOTPRINTS=[
 {'gersId': 'f8e36ee4-c869-4705-887a-d5d70fc21768', 'version': 1, 'outline': [[-70.9237702, 43.1298738], [-70.9238694, 43.1297563], [-70.9237734, 43.1297131], [-70.9236742, 43.1298306], [-70.9237702, 43.1298738]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000003e810b0d1fbb51c0bacd65b49f9045409cb11ead20bb51c09879bcda9b9045408b7a771a1fbb51c06f2e59709a9045402c4a647a1dbb51c09182024a9e9045403e810b0d1fbb51c0bacd65b49f904540",-70.9237718,43.129793449999994)
T,_th=uv_transform(ANG)

def build():
    # Stage 5 (judge HELD, footprint too-big): model at nomination size
    # 27.5x17.5 ft = 8.4x5.3 m, centred inside the oversize 15.4x9.2 m
    # footprint, heights/window scale reduced to match. Footprint/anchor
    # unchanged; oversize Overture outline remains flagged, not filled.
    s=UVSculptor(PTS,T,_th)
    s.walls(-4.2,4.2,-2.65,2.65,0,3.4)
    s.roof_gable(-4.2,4.2,-2.65,2.65,3.4,6.4,axis='u',over=0.25)
    # low parapets with smooth granite caps along both eaves
    s.box(-4.2,4.2,2.5,2.72,3.4,3.75,mat='wall'); s.box(-4.2,4.2,-2.72,-2.5,3.4,3.75,mat='wall')
    s.box(-4.25,4.25,2.48,2.75,3.75,3.88,mat='trim'); s.box(-4.25,4.25,-2.75,-2.48,3.75,3.88,mat='trim')
    E=((4.2,-2.65),(4.2,2.65)); W=((-4.2,2.65),(-4.2,-2.65))
    N=((-4.2,2.65),(4.2,2.65)); S=((4.2,-2.65),(-4.2,-2.65))
    s.win(E,0.5,1.9,0,1.9,'door')  # 6-ft-3 double-leaf front doors, NE facade
    s.win(E,0.5,1.6,2.3,4.9,'gothic')  # tracery window above doors
    s.win(W,0.5,1.7,1.2,4.2,'gothic')  # altar window, rear gable
    for seg in (N,S):
        for c in (0.28,0.72):  # two regular bays, double lancets
            s.win(seg,c-0.055,0.55,1.1,2.9,'gothic'); s.win(seg,c+0.055,0.55,1.1,2.9,'gothic')
    for u in (-4.2,4.2):
        for v in (-2.65,2.65): s.box(u-0.3,u+0.3,v-0.3,v+0.3,0,2.6,mat='wall')  # diagonal corner buttresses (approx.)
    s.box(-0.3,0.3,2.65,3.1,0,2.3,mat='wall'); s.box(-0.3,0.3,-3.1,-2.65,0,2.3,mat='wall')  # mid-side buttresses
    s.box(-4.7,-4.2,-0.45,0.45,0,4.8,mat='wall')  # rear stone flue chimney
    s.band(-4.2,4.2,-2.65,2.65,0,0.4,mat='trim',off=0.06)  # granite foundation
    s.box(4.08,4.32,-0.09,0.09,6.4,7.0,mat='trim'); s.box(4.08,4.32,-0.34,0.34,6.68,6.83,mat='trim')  # front gable cross
    s.steps(E,0.5,w=2.2,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Stage 5: nomination-size plan 8.4x5.3 m inside oversize footprint; eave 3.4/ridge 6.4, total 7.0 incl. gable cross.",photo_credit="NRHP nomination photos (Text PDF embedded / Photos PDF)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
