#!/usr/bin/env python3
"""St. Ann's Episcopal Church (01000259), Richford, Franklin County, VT.
Evidence: 1883 vernacular Queen Anne clapboard church, 1 story + basement, steep slate gable, fieldstone foundation (Section 7).
Evidence: Chapel documented 20x70ft, peak 22ft, tripartite stained-glass front window, casements three per side.
Evidence: NE 7x7ft bell tower/narthex with bellcast hip and six-sided steeple; SE sacristy; photos confirm corner steeple.
Match: confident: point-in footprint. Chosen 5d302b10-0477-4c81-9503-d5da1836be5e score 90.0 dist 0.0m.
Footprint problem: undersize/simplified: footprint narrower/shorter than documented 30x70ft overall; tower/sacristy at edges
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 63.1 deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (independent judge stage 3, mean 2.40 HELD): tripartite stained-glass front window, three casements per side, bellcast hip + six-sided steeple, fieldstone foundation, sacristy."""
import sys
from pathlib import Path
REF="01000259"; NAME="St. Ann's Episcopal Church"; GERS="5d302b10-0477-4c81-9503-d5da1836be5e"
ANG=63.1; EAVE=4.4; TOTAL=12.8
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.32, 0.36, 0.42, 1]; ACCENT=[0.15, 0.17, 0.34, 1]; TEXTURE="clapboard"
ANCHOR=(-72.6718386, 44.9977583)
FOOTPRINTS=[
 {'gersId': '5d302b10-0477-4c81-9503-d5da1836be5e', 'version': 2, 'outline': [[-72.6717425, 44.997815], [-72.6718314, 44.9978467], [-72.6719347, 44.9977016], [-72.6718458, 44.9976699], [-72.6717425, 44.997815]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000543541d4fd2a52c0a83ae466b87f464042db2049ff2a52c0f475cf70b97f46400b6366fa002b52c05c959fafb47f46401ebd8685ff2a52c00f5ab4a5b37f4640543541d4fd2a52c0a83ae466b87f4640",-72.6718386,44.9977583)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    s.walls(-9.0,9.0,-3.9,3.9,0,4.4)
    s.roof_gable(-9.0,9.0,-3.9,3.9,4.4,7.4,axis='u')
    W(((-9.0,-3.9),(9.0,-3.9)),[0.22, 0.5, 0.78],1.35,1.15,3.95,'gothic')  # three casements per side
    W(((9.0,3.9),(-9.0,3.9)),[0.22, 0.5, 0.78],1.35,1.15,3.95,'gothic')
    W(((-9.0,3.9),(-9.0,-3.9)),[0.5],1.15,1.2,3.9,'gothic')
    W(((9.0,-3.9),(9.0,3.9)),[0.5],1.15,1.2,3.9,'gothic')
    s.win(((9.0,-3.9),(9.0,3.9)),0.5,1.25,0.25,2.85,'door')
    # NE bell tower: bellcast hip into six-sided steeple
    s.box(7.2,9.6,2.2,4.6,0,7.4,mat='trim')
    s.cone(8.4,3.4,1.85,7.4,8.9,mat='roof',seg=6)  # bellcast flare
    s.cone(8.4,3.4,1.02,8.9,12.8,mat='roof',seg=6)  # six-sided steeple
    s.win(((9.6,2.2),(9.6,4.6)),0.5,1.0,4.9,7.0,'gothic')
    # tripartite stained-glass front window
    for t,w in ((0.32,1.0),(0.5,1.5),(0.68,1.0)): s.win(((9.0,-3.9),(9.0,3.9)),t,w,1.5,4.35,'gothic')
    s.box(-9.0,-6.2,-5.4,-3.9,0,3.6,mat='trim'); s.roof_gable(-9.0,-6.2,-5.4,-3.9,3.6,5.0,axis='v',over=0.12,gable='trim')  # sacristy
    s.win(((-9.0,-5.4),(-6.2,-5.4)),0.5,1.05,1.1,3.1,'gothic')
    s.band(-9.0,9.0,-3.9,3.9,4.1,4.4,mat='trim',off=0.08); s.steps(((9.0,-3.9),(9.0,3.9)),0.5,w=1.8,top=0.7,n=3)
    s.band(-9.0,9.0,-3.9,3.9,0,0.75,mat='roof',off=0.06)  # fieldstone foundation
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4m/ridge 7.4m/steeple 11.5m; documented peak 22ft=6.7m, Overture 7.1m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
