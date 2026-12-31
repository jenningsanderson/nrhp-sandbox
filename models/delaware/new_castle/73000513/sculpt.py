#!/usr/bin/env python3
"""Greenbank Historic Area (Greenbank Mill Rd., N of jct. of DE 41 and DE 2, Marshallton).
Evidence: NPS Text Sec.7 + Photos pp.1,3 viewed (mill p.1; Philips House p.3 across road, NOT modelled - complex). Quoted: 'main mill building measures 50' by 39', and stands 2 1/2 stories high. A shed-roofed porch at the northeast corner provides access'; 'small office wing, one story high with a loft, has been added on the north'; 'roof ... covered with wooden shingles. A simple box cornice'; 'first story, in the stone foundation'. Philips House: 'stone structure ... 2 1/2 stories ... five-bay' - excluded, separate building across Greenbank Road.
MATCH: top candidate chosen, score 104.9, dist 0.0 m, area 395.3 m2, Overture name 'Greenbank Mill'; footprint_problem=merged. Matched Greenbank Mill only: main 2.5-storey clapboard mill block with steep gable, lower office/side wing and south shed extension filling merged footprint; Philips House and bank barn flagged unmodelled.
Frame u at 10 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="73000513"; NAME="Greenbank Historic Area"; GERS="3d92342c-85b7-4664-a23f-d4e40b197cc1"
ANG=10; EAVE=7.0; TOTAL=10.6
WALL=[0.86, 0.84, 0.78, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.16, 0.17, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-75.63273787333334, 39.74006523333333)
FOOTPRINTS=[
 {'gersId': '3d92342c-85b7-4664-a23f-d4e40b197cc1', 'version': 2, 'outline': [[-75.6327234, 39.7401268], [-75.6329742, 39.7400907], [-75.6329554, 39.7400103], [-75.6328038, 39.7400289], [-75.6327918, 39.739967], [-75.6327314, 39.7399773], [-75.6327261, 39.7399443], [-75.6326335, 39.7399546], [-75.6326604, 39.7400825], [-75.6326389, 39.7400846], [-75.6326483, 39.7401341], [-75.6326617, 39.740133], [-75.6326671, 39.7401619], [-75.6327287, 39.7401557], [-75.6327234, 39.7401268]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000f0000007e9a498a7ee852c052729879bcde43408e0d38a682e852c07149c44abbde4340e7b45d5782e852c0019a52a8b8de4340367282db7fe852c024cc5944b9de4340548b2da97fe852c0438f183db7de4340bf89d7ab7ee852c025a47f93b7de4340d7b49c957ee852c049aeac7eb6de4340a83638117de852c02bc313d5b6de43405bde0b827de852c0c4ebfa05bbde43405b6bde277de852c0faa29817bbde4340ae974b4f7de852c0c313d5b6bcde4340a2bb7f877de852c05ed89aadbcde434055f0259e7de852c0631f09a0bdde4340666f84a07ee852c058b9066cbdde43407e9a498a7ee852c052729879bcde4340",-75.63273787333334,39.74006523333333)
T,_th=uv_transform(ANG)
def massing(s):
 # Documented mill 50x39 ft = 15.2x11.9 m, 2.5 storeys: the dominant volume.
 s.walls(-19,-3.8,-4.0,7.9,0,7.0); s.roof_gable(-19,-3.8,-4.0,7.9,7.0,10.6,axis='u',over=0.4)
 # Documented small office wing: one storey with loft, at the north/east end.
 s.walls(-3.8,0.8,0.5,7.9,0,3.2); s.roof_gable(-3.8,0.8,0.5,7.9,3.2,5.2,axis='v',over=0.3)
 # Remaining merged-footprint fabric as low one-storey shed ranges only.
 s.walls(0.8,7.5,-2.0,5.5,0,2.6); s.roof_shed_u(0.8,7.5,-2.0,5.5,3.2,2.6)
 s.walls(-4,4.5,-9.8,-4.0,0,2.4); s.roof_shed_v(-4,4.5,-9.8,-4.0,2.4,3.0)
def openings(s):
 for t in (0.15,0.38,0.62,0.86):
  s.win(((-19,-4.0),(-3.8,-4.0)),t,0.95,1.2,2.7); s.win(((-19,-4.0),(-3.8,-4.0)),t,0.95,4.6,6.1)
  s.win(((-3.8,7.9),(-19,7.9)),t,0.95,1.2,2.7); s.win(((-3.8,7.9),(-19,7.9)),t,0.95,4.6,6.1)
 s.win(((-19,-4.0),(-3.8,-4.0)),0.72,1.3,0.3,2.7,'door')
 s.win(((-19,-1),(-19,5)),0.5,0.85,7.6,9.0)  # gable loft window (photo)
 # Office wing: door + window below, loft window in its gable.
 s.win(((-3.8,0.5),(0.8,0.5)),0.32,1.05,0.3,2.5,'door'); s.win(((-3.8,0.5),(0.8,0.5)),0.75,0.95,1.1,2.6)
 s.win(((-3.8,0.5),(0.8,0.5)),0.5,0.8,3.6,4.6)
 for t in (0.3,0.7): s.win(((0.8,7.9),(-3.8,7.9)),t,0.95,1.1,2.6)
 for t in (0.3,0.7): s.win(((7.5,-2.0),(7.5,5.5)),t,0.95,1.0,2.3)
 for t in (0.25,0.55,0.85): s.win(((-4,-9.8),(4.5,-9.8)),t,0.95,0.9,2.2)
def refine(s):
 # Stone foundation/first-storey base differentiated from clapboard above;
 # simple box cornice at the eave (both documented).
 s.band(-19,-3.8,-4.0,7.9,0,1.0,mat='accent',off=0.09); s.band(-19,-3.8,-4.0,7.9,6.7,7.0,mat='trim',off=0.12)
 # Shed-roofed porch toward the northeast/office end of the long facade.
 s.box(-12.5,-5.0,-6.4,-4.0,3.15,3.35,mat='roof')
 for u in (-12.1,-8.75,-5.4): s.column(u,-6.1,0.3,3.15,0.1)
 s.steps(((-19,-4.0),(-3.8,-4.0)),0.72,w=2.0,top=0.4,n=3)
 s.chimney(-4.4,1.95,9.0,10.8,w=0.8)
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Mill eave 7.0/ridge 10.6 m from 2.5-storey 50x39 ft text + photo; Overture height 4.09 m is far below ridge, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
