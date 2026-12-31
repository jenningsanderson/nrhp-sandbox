#!/usr/bin/env python3
"""Lombardy Hall (U.S. 202, Wilmington).
Evidence: NPS Text Sec.7 + Photos pp.1-3 viewed. Stone house c.1750 (Robinson section) with Bedford southern addition (ballroom below, two bedrooms above) creating symmetrical five-bay facade; Brandywine gabbro stone, exterior dimensions 30 by 46 feet, slate roof replaced, most 3-over-9 windows and shutters replaced, modillions restored, chimneys repaired; 1920s stone garage attached to south side built of stone from a demolished barn (large c.1820 portico/wing removed in 19th c.). Photos: two-and-a-half-storey stone block, blank north gable, five-bay east facade with offset door, end chimneys, flat-roofed stone garage at south. MATCH: Top candidate chosen: exact name 'Lombardy Hall', score 145.0, dist 0.0 m (point-in-footprint, polygon overlap 1.00), area 298.1 m2. Main block u-8.2..2.4, v-1.3..12.8 (10.6 x 14.1 m, vs text 30x46 ft = 9.1x14.0 m, width incl. eaves/ML slack); south-east block u-5.3..11.0, v-10.2..-1.3 is the attached 1920s garage, modelled low and flagged non-original. Anchor unverified.
Frame u at 13.7 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. No Mapillary used; NPS photos sufficient."""
import math, sys
from pathlib import Path
REF="72000292"; NAME="Lombardy Hall"; GERS="be8335f7-3064-4461-94e4-e5597644d397"
ANG=13.7; EAVE=6.4; TOTAL=10.0
WALL=[0.52, 0.48, 0.44, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.18, 0.22, 0.2, 1]; TEXTURE="stone"
ANCHOR=(-75.5445016125, 39.781515825)
FOOTPRINTS=[
 {'gersId': 'be8335f7-3064-4461-94e4-e5597644d397', 'version': 2, 'outline': [[-75.5445909, 39.7814866], [-75.5445579, 39.7814927], [-75.5445336, 39.7814154], [-75.5443481, 39.78145], [-75.5443726, 39.7815278], [-75.5444703, 39.7815096], [-75.5445094, 39.7816335], [-75.5446301, 39.781611], [-75.5445909, 39.7814866]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000c04cca93dae252c091a1bec007e44340d2d16009dae252c00848eaf307e44340aee474a3d9e252c09ecb796b05e44340f1c86999d6e252c0c7bab88d06e44340aa752c00d7e252c019f55a1a09e443402c09f599d8e252c049c1ae8108e443405557f43dd9e252c0a0fa07910ce44340b4fa3438dbe252c0d09849d40be44340c04cca93dae252c091a1bec007e44340",-75.5445016125,39.781515825)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-8.5,2.7,-1.6,13.1,0,0.35,mat='trim'); s.box(-5.6,11.3,-10.5,-1.0,0,0.35,mat='trim')
    s.walls(-8.2,2.4,-1.3,12.8,0,6.4)  # main stone house, facade east (+u)
    s.roof_gable(-8.2,2.4,-1.3,12.8,6.4,9.6,axis="v",over=0.45)  # slate gable
    s.walls(-5.3,11.0,-10.2,-1.3,0,3.1)  # 1920s stone garage, south (non-original, flagged)
    s.box(-5.6,11.3,-10.5,-1.0,3.1,3.35,mat='roof')  # flat garage roof
def openings(s):
    W=lambda seg,ts,w,h0,h1,k="rect": [s.win(seg,t,w,h0,h1,k) for t in ts]
    W(((2.4,-1.3),(2.4,12.8)),[0.12,0.31,0.69,0.88],0.95,1.0,3.1)  # five-bay facade, 3-over-9 tall sash
    W(((2.4,-1.3),(2.4,12.8)),[0.5],1.1,0.1,3.0,"door")
    W(((2.4,-1.3),(2.4,12.8)),[0.12,0.31,0.5,0.69,0.88],0.95,4.2,6.0)
    W(((-8.2,12.8),(-8.2,-1.3)),[0.2,0.5,0.8],0.9,1.1,2.9)
    W(((-8.2,12.8),(-8.2,-1.3)),[0.2,0.5,0.8],0.9,4.2,5.9)
    W(((-8.2,12.8),(2.4,12.8)),[0.5],0.6,7.2,8.1)  # north gable small window (Photo p.2)
    W(((11.0,-10.2),(-5.3,-10.2)),[0.3,0.62],2.6,0.05,2.5,"door")  # garage openings, south (Photo p.2)
    W(((11.0,-1.3),(11.0,-10.2)),[0.5],0.9,1.1,2.4)
def refine(s):
    s.band(-8.2,2.4,-1.3,12.8,6.05,6.4,mat='trim',off=0.14)  # modillion cornice
    s.brackets(((2.4,-1.3),(2.4,12.8)),6.05,n=14)
    s.chimney(-2.9,12.1,6.4,10.0,w=1.2); s.chimney(-2.9,-0.6,6.4,10.0,w=1.2)
    s.steps(((2.4,-1.3),(2.4,12.8)),0.5,w=1.9,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4 m, ridge 9.6 m, chimneys to 10.0 (2.5 storeys, Photos; Overture height 4.96 m / 2 floors too low, not used). Garage 3.1 m flat roof.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
