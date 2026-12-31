#!/usr/bin/env python3
"""Old Customshouse (74000604). Evidence: NPS Text Sec.7 + Photos p.1 viewed. Rectangular 56 ft (King St) x 80 ft (Sixth St), main floor raised on cut-stone base 6 ft, west front slightly projecting portico, engaged flat pilasters, triangular pediment, centred double door flanked by door-like windows, three windows above, N/S elevations identical five windows, projected/bracketed window heads and sills, hipped truncated-pyramid roof, heavy dentilled cornice, four chimneys, stucco walls repainted white 1968. MATCH top, exact name, point-in-footprint, score 115. Footprint 17.8x29.1 m vs stated 17.1x24.4 m: long dimension oversize, flagged. Anchor unverified.
Frame u at 153 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean (closing vertex included), never the NRHP point. Bespoke, no generator."""
import math, sys
from pathlib import Path
REF="74000604"; NAME="Old Customshouse"; GERS="6d517083-ec19-4335-b9c0-0ede3737d27f"
ANG=153; EAVE=9.4; TOTAL=12.4
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.35, 0.36, 0.38, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-75.5491945, 39.74132396)
FOOTPRINTS=[
 {'gersId': '6d517083-ec19-4335-b9c0-0ede3737d27f', 'version': 2, 'outline': [[-75.549033, 39.7413339], [-75.5493384, 39.741451], [-75.5494356, 39.7413099], [-75.5491325, 39.7411911], [-75.549033, 39.7413339]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000002fdb4e5b23e352c044f57b07e4de4340f79b3f5c28e352c0124bcadde7de43408550eff329e352c0bb59283ee3de4340ed2aa4fc24e352c00b4b9759dfde43402fdb4e5b23e352c044f57b07e4de4340",-75.5491945,39.74132396)
T,_th=uv_transform(ANG)

def massing(s):
    # Stage 5: documented 80 ft (24.4 m) x 56 ft (17.1 m), centred on anchor; footprint outline oversize (29.2 m).
    s.walls(-12.2,12.2,-8.55,8.55,0,1.8,mat='trim')
    s.walls(-12.2,12.2,-8.55,8.55,1.8,9.4)
    s.roof_hip(-12.2,12.2,-8.55,8.55,9.4,12.2,inset=6.4,over=0.45)
    s.roof_gable(9.6,12.3,-6.2,6.2,9.4,11.9,axis="u",over=0.3)  # west pediment intersecting hip
def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    for v in (-8.55,8.55):
        for u in (-9.2,-4.6,0,4.6,9.2):  # five evenly spaced bays on 24.4 m elevations
            s.win(((u-0.55,v),(u+0.55,v)),0.5,1.05,2.7,5.3); s.win(((u-0.55,v),(u+0.55,v)),0.5,1.05,6.3,8.9)
            s.win(((u-0.4,v),(u+0.4,v)),0.5,0.75,0.45,1.35)
    s.win(((12.2,-0.8),(12.2,0.8)),0.5,1.5,1.8,4.9,"door")
    for v in (-4.6,4.6): s.win(((12.2,v-0.55),(12.2,v+0.55)),0.5,1.05,2.7,5.3)
    for v in (-4.6,0,4.6): s.win(((12.2,v-0.55),(12.2,v+0.55)),0.5,1.05,6.3,8.9)
    for v in (-4.6,0,4.6):
        s.win(((-12.2,v-0.55),(-12.2,v+0.55)),0.5,1.05,2.7,5.3); s.win(((-12.2,v-0.55),(-12.2,v+0.55)),0.5,1.05,6.3,8.9)
def refine(s):
    s.band(-12.2,12.2,-8.55,8.55,8.95,9.45,mat='trim',off=0.28)  # heavy dentilled cornice
    s.band(-12.2,12.2,-8.55,8.55,5.65,5.9,mat='trim',off=0.10); s.band(-12.2,12.2,-8.55,8.55,1.65,1.95,mat='trim',off=0.14)
    for v in (-6.2,-2.1,2.1,6.2): s.box(12.05,12.45,v-0.32,v+0.32,1.8,9.4,mat='trim')  # engaged flat pilasters, west front
    for u in (-6.9,6.9):  # chimneys between 1st-2nd / 4th-5th windows (Text)
        for v in (-5.2,5.2): s.chimney(u,v,10.6,12.4,w=0.95)
    s.steps(((12.2,-2.2),(12.2,2.2)),0.5,w=3.0,top=1.8,n=6)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stone base 1.8 m (Text: main floor 6 ft above King St), eave 9.4, truncated-pyramid hip top 12.2/chimneys 12.4 (Photo); Overture height 10.38 m between eave and roof top.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
