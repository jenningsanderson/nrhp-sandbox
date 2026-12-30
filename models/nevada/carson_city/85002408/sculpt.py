#!/usr/bin/env python3
"""Smaill, David, House (313 W. Ann St., Carson City).
Evidence: David Smaill House, 313 W Ann (1876). NPS Text Section 7 + Photos viewed. Single-story frame cottage Gothic/Eastlake, oriented N fronting W Ann, rectangular, rubble foundation, one brick chimney, 7in shiplap painted blue, N gabled roof wood shingles / S composition, facade cutwork bargeboard scalloped + flat pendant at apex, circular louvered oculus in gable, W part of facade rectangular bay projecting ~5 ft + entrance porch same depth low hip roof, paired-board porch columns circular cutwork/moulded capitals/brackets, four-panel door semicircular upper panels + transom, second W porch square chamfered posts Eastlake brackets, 2/2 double-hung plain trim.
MATCH: Top score 34.9 (>=34), dist 5.1 m, margin 13.4. Footprint 312 m2 / 21.3x15 m larger than cottage (includes porches/lot masses); model scaled to footprint, flag.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85002408"; NAME="Smaill, David, House"; GERS="e4226461-3b74-44bf-815b-b87e7cacd33a"
ANG=0; EAVE=3.9; TOTAL=6.6
WALL=[0.42, 0.54, 0.68, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.92, 0.92, 0.88, 1]; TEXTURE="clapboard"
ANCHOR=(-119.76914655,39.170916675)
FOOTPRINTS=[
 {'gersId': 'e4226461-3b74-44bf-815b-b87e7cacd33a', 'version': 2, 'outline': [[-119.7690232, 39.1709817], [-119.7692673, 39.1709846], [-119.7692699, 39.1708516], [-119.7690258, 39.1708488], [-119.7690232, 39.1709817]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000617715ad37f15dc074db74bae295434076d8e9ac3bf15dc0508fc8d2e29543400593d1b73bf15dc0113c1977de954340ef31fdb737f15dc0ca479c5fde954340617715ad37f15dc074db74bae2954340",-119.76914655,39.170916675)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    # Stage 5: rescaled cottage (~10.6x7.5 m) inside oversize footprint,
    # N front gable, bay, hip porch paired columns, bargeboard/pendant/oculus
    s.box(-7.6,2.0,-5.2,4.6,0,0.55,mat='trim')
    s.walls(-7.3,1.7,-4.9,2.6,0.55,3.9)
    s.roof_gable(-7.3,1.7,-4.9,2.6,3.9,6.6,axis='v',over=0.6)
    s.walls(-7.3,-3.9,2.6,4.3,0.55,3.45,sides='NEW')
    s.roof_hip(-7.3,-3.9,2.6,4.3,3.45,4.2,0.9,over=0.28)
    W((-7.3,4.3),(-3.9,4.3),[0.24,0.5,0.76],0.85,1.1,3.25)
    W((-7.3,4.3),(-7.3,2.6),[0.5],0.8,1.1,3.25)
    s.box(-3.9,0.1,2.6,4.45,0.3,0.58,mat='trim')
    for u in (-3.55,-3.15,-0.75,-0.35):
        s.box(u-0.09,u+0.09,4.12,4.3,0.58,3.35,mat='trim')
        s.box(u-0.16,u+0.16,4.05,4.37,3.08,3.35,mat='accent')
    s.brackets(((-3.9,4.42),(0.1,4.42)),3.1,n=8)
    s.roof_hip(-4.05,0.25,2.55,4.6,3.35,4.15,1.1,over=0.28)
    s.rail(((-3.55,4.2),(-0.35,4.2)),0.58,1.5,n=8)
    W((-3.9,2.6),(0.1,2.6),[0.5],1.15,0.65,3.15,'door')
    W((0.1,2.6),(1.7,2.6),[0.5],1.05,1.15,3.45)
    s.steps(((-3.9,4.6),(0.1,4.6)),0.5,w=1.9,top=0.58,n=2)
    for i in range(9):
        t=i/8; h=3.95+2.55*t
        s.box(-7.76+4.8*t,-7.44+4.8*t,2.95,3.15,h-0.34,h,mat='accent')
        s.box(1.84-4.8*t,2.16-4.8*t,2.95,3.15,h-0.34,h,mat='accent')
    s.box(-2.98,-2.62,2.95,3.15,5.55,6.75,mat='accent')
    s.win(((-7.3,2.6),(1.7,2.6)),0.5,1.0,4.65,5.65,'disc')
    s.box(-9.1,-7.3,-2.6,1.2,0.3,0.55,mat='trim')
    for v in (-2.3,0.9): s.box(-8.92,-8.66,v-0.13,v+0.13,0.55,3.25,mat='trim')
    s.brackets(((-9.05,-2.6),(-9.05,1.2)),3.0,n=6)
    s.roof_hip(-9.25,-7.3,-2.85,1.45,3.25,4.0,0.9,over=0.25)
    W((-7.3,1.2),(-7.3,-2.6),[0.5],1.1,0.65,3.1,'door')
    W((-7.3,-4.9),(1.7,-4.9),[0.2,0.5,0.8],1.05,1.15,3.45)
    W((1.7,-4.9),(1.7,2.6),[0.28,0.62],1.05,1.15,3.45)
    W((-7.3,2.6),(-7.3,-4.9),[0.82],1.0,1.15,3.45)
    s.band(-7.3,1.7,-4.9,2.6,3.58,3.9,mat='trim',off=0.11)
    s.chimney(0.8,-1.2,5.7,7.35,0.75,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9 m / ridge 6.6 m single-story steep gable photo proportion; Overture 4.92 m ML between.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
