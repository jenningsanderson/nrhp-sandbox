#!/usr/bin/env python3
"""Cooper House (DE 300, Kenton).
Evidence: NPS Text Sec.7 + Photos pp.1,3,5,7. 'three-bay, side-hall house with a south frontage... completely stuccoed, and a bracketed cornice has been added... well-detailed portal... east and west gable ends receive fenestration at the attic and on the first floor... rear, or north, facade is partially obscured by a shed addition and a frame wing... two-story rear wing'. Photo p.1 stucco main block, shuttered windows, gable-end window each floor; pp.3,5 white frame wing with gable porch.
MATCH: Top candidate accepted: exact Overture name 'Cooper House', score 58.1, dist 6.9 m, 220.0 m2 L-footprint. Footprint is merged/simplified (main+frame wing+shed in one L, larger than the documented blocks); modelled footprint-faithfully as stucco main block at the SE (+u) end, white frame wing along -u, rear shed strip on +v. Wing arrangement within the merged outline is inferred - flagged uncertain.
Frame u at -56.7 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="73000495"; NAME="Cooper House"; GERS="f4be2153-fabd-4032-b389-7f9cf922559e"
ANG=-56.7; EAVE=6.0; TOTAL=9.6
WALL=[0.74, 0.68, 0.57, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.12, 0.14, 0.13, 1]; TEXTURE="stucco"  # warm stucco vs white frame trim (stage 5)
ANCHOR=(-75.66342393333333, 39.227936050000004)
FOOTPRINTS=[
 {'gersId': 'f4be2153-fabd-4032-b389-7f9cf922559e', 'version': 2, 'outline': [[-75.6634724, 39.2280265], [-75.6635578, 39.2279833], [-75.663421, 39.2278209], [-75.6633085, 39.2278778], [-75.6633784, 39.2279608], [-75.6634055, 39.227947], [-75.6634724, 39.2280265]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000001df3f05476ea52c0880fecf82f9d43405e8022bb77ea52c05fc4888e2e9d4340b29e5a7d75ea52c0326c393c299d43402aaa7ea573ea52c0023e89192b9d4340dc37adca74ea52c08f62cad12d9d4340239f573c75ea52c0541c075e2d9d43401df3f05476ea52c0880fecf82f9d4340",-75.66342393333333,39.227936050000004)
T,_th=uv_transform(ANG)

def massing(s):
    # Stage 5: frame wing BEHIND the stucco main block (Text Sec.7 / Photos),
    # not a side-by-side continuation of the front. Main depth cut to 7.8 m;
    # the two-story frame wing wraps the rear (north-west ell + rear strip
    # behind the main block), recessed 4.8 m behind the main front, with
    # only an open deck in the footprint's south-west arm.
    s.walls(0,10.8,-6.8,1.0,0,6.0)  # stucco three-bay side-hall main block
    s.roof_gable(0,10.8,-6.8,1.0,6.0,8.6,axis="u",over=0.35)
    s.walls(-10.7,0,-2.0,2.0,0,5.2,mat='trim')  # white frame rear wing, west ell
    s.roof_gable(-10.7,0,-2.0,2.0,5.2,6.8,axis="u",over=0.3)
    s.walls(0,6.0,1.0,4.8,0,5.2,mat='trim')  # frame wing continuing behind main block
    s.roof_gable(0,6.0,1.0,4.8,5.2,6.7,axis="u",over=0.3)
    s.walls(6.0,10.8,1.0,4.8,0,3.2,mat='trim')  # rear shed addition, east part only
    s.roof_shed_v(6.0,10.8,1.0,4.8,4.3,3.2,over=0.25)
    s.box(-10.7,0,-6.8,-2.0,0,0.25,mat='trim')  # open deck before recessed wing

def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    W((0,-6.8),(10.8,-6.8),[0.18],1.15,0.15,2.9,"door")  # side-hall portal, west bay of main front
    W((0,-6.8),(10.8,-6.8),[0.52,0.84],1.05,0.95,2.8)  # main front ground windows
    W((0,-6.8),(10.8,-6.8),[0.18,0.52,0.84],1.05,3.8,5.6)  # main front upper three bays
    W((10.8,-6.8),(10.8,1.0),[0.5],1.0,0.95,2.8)  # east gable first floor
    W((10.8,-6.8),(10.8,1.0),[0.5],1.0,3.8,5.6)  # east gable second floor
    W((10.8,-6.8),(10.8,1.0),[0.5],0.8,6.7,7.7)  # east gable attic
    W((-10.7,-2.0),(0,-2.0),[0.72],1.1,0.15,2.7,"door")  # frame wing door, recessed facade
    W((-10.7,-2.0),(0,-2.0),[0.18,0.45,0.92],1.0,0.9,2.6)
    W((-10.7,-2.0),(0,-2.0),[0.18,0.45,0.72],1.0,3.5,5.0)  # frame wing upper
    W((-10.7,2.0),(-10.7,-2.0),[0.5],1.0,0.9,2.6)  # wing west gable
    W((-10.7,2.0),(-10.7,-2.0),[0.5],0.8,3.5,5.0)
    W((-10.7,2.0),(-10.7,-2.0),[0.5],0.8,5.65,6.35)  # wing attic
    W((6.0,4.8),(0,4.8),[0.25,0.5,0.75],1.0,0.9,2.6)  # rear wing north windows
    W((6.0,4.8),(0,4.8),[0.25,0.5,0.75],1.0,3.5,5.0)
    W((10.8,4.8),(6.0,4.8),[0.3,0.7],1.0,0.9,2.5)  # rear shed windows

def refine(s):
    s.band(0,10.8,-6.8,1.0,5.72,6.0,mat='trim',off=0.1)  # bracketed cornice
    s.brackets(((0,-6.8),(10.8,-6.8)),5.72,n=12)
    s.band(-10.7,0,-2.0,2.0,4.95,5.2,mat='trim',off=0.08)
    s.band(0,6.0,1.0,4.8,4.95,5.2,mat='trim',off=0.08)
    # dark shutters on the stucco front (Photos pp.1/7) + portal surround
    for u,h0,h1 in [(5.62,0.95,2.8),(9.07,0.95,2.8),(1.94,3.8,5.6),(5.62,3.8,5.6),(9.07,3.8,5.6)]:
        s.box(u-0.98,u-0.64,-6.96,-6.84,h0,h1,mat='accent'); s.box(u+0.64,u+0.98,-6.96,-6.84,h0,h1,mat='accent')
    s.box(1.18,1.36,-6.98,-6.84,0.1,3.05,mat='trim'); s.box(2.52,2.70,-6.98,-6.84,0.1,3.05,mat='trim')
    s.box(1.10,2.78,-6.98,-6.84,3.05,3.30,mat='trim')  # portal entablature
    s.chimney(9.6,-2.9,6.0,9.6,w=0.95)  # main end chimney on ridge (Photo p.1)
    s.chimney(-8.2,0.0,5.2,8.3,w=0.85,mat='trim')  # frame wing chimney on its ridge
    s.roof_gable(-4.1,-1.9,-3.65,-1.95,2.95,3.65,axis="v",over=0.12)  # wing door gable porch
    s.column(-3.85,-3.45,0.25,2.95,0.08); s.column(-2.15,-3.45,0.25,2.95,0.08)
    s.steps(((-10.7,-2.0),(0,-2.0)),0.72,w=1.7,top=0.35,n=2)
    s.steps(((0,-6.8),(10.8,-6.8)),0.18,w=1.8,top=0.3,n=2)


def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 6.0 m, ridge 8.6 m, chimney 9.6 m from Photo p.1 (2 stories + attic gable); frame wing eave 5.2/ridge 7.4 m. Overture height 3.85 m not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
