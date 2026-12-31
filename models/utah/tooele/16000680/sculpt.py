#!/usr/bin/env python3
"""Reddick Hotel-Ophir LDS Meetinghouse (2nd bldg. W. of Moore St., S. Side of Main St., Ophir).
Evidence: 1903-04 two-story frame vernacular Victorian commercial Reddick Hotel/Ophir LDS Meetinghouse ~20x40ft narrow end Main Street, stone foundation raised rear slope, simple gable seamed metal roof, north facade central door + stair door, two original 2/2 upper windows, east sliding garage door + window, short west chimney. NPS Text Sec.7 viewed; Photos not digitized.
MATCH: Nearest 7.8m score 32.2, 80.3m2 vs 20x40ft=74m2 exact size convergence; <=25m, identity held. Larger 126m2 candidate rejected as merged neighbour.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="16000680"; NAME='Reddick Hotel-Ophir LDS Meetinghouse'; GERS="79a2593c-67e9-472c-93dc-30bd96ab7ef3"
ANG=0; EAVE=6.2; TOTAL=8.6
WALL=[0.84, 0.8, 0.72, 1]; ROOF=[0.55, 0.58, 0.6, 1]; ACCENT=[0.45, 0.3, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-112.255297275, 40.369562975)
FOOTPRINTS=[
 {'gersId': '79a2593c-67e9-472c-93dc-30bd96ab7ef3', 'version': 5, 'outline': [[-112.2552817, 40.369624], [-112.2553568, 40.369605], [-112.2553128, 40.369502], [-112.2552378, 40.3695209], [-112.2552817, 40.369624]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001b310e8956105cc08ae8d7d64f2f4440eb330cc457105cc013b875374f2f444003907f0b57105cc03ee76ed74b2f4440feececd055105cc02058fa754c2f44401b310e8956105cc08ae8d7d64f2f4440",-112.255297275,40.369562975)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-5.0,5.0,-6.7,6.7  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(a+1,b-1,c,d,0,1.0,mat='trim'); s.walls(a+1,b-1,c,d,1.0,6.2)
    s.roof_gable(a+1,b-1,c,d,6.2,8.6,axis='v',over=0.45)
    # identity: openings/features

    W(((a+1,d),(b-1,d)),[.38],1.15,1.0,3.7,'door'); W(((a+1,d),(b-1,d)),[.72],1.05,1.0,3.6,'door')
    W(((a+1,d),(b-1,d)),[.28,.72],1.0,4.5,6.0)
    for seg in [((b-1,c),(b-1,d)),((a+1,d),(a+1,c))]:
        W(seg,[.25,.75],1.0,1.8,4.0); W(seg,[.25,.75],1.0,4.5,6.0)
    W(((b-1,c),(b-1,d)),[.5],2.6,1.0,4.2,'door')
    W(((a+1,c),(b-1,c)),[.35,.7],1.0,1.8,4.0)
    # materials/refinement

    s.band(a+1,b-1,c,d,5.85,6.2,off=0.15)
    s.chimney(a+1.6,0,5.4,8.6,0.68,mat='accent')
    s.steps(((a+1,d),(b-1,d)),0.38,w=1.7,top=1.0,n=4)
    # Stage 5: seated short west chimney (above), north doors/2-2 uppers, garage door, foundation
    W(((a+1,d),(b-1,d)),[.38],1.2,1.0,3.75,'door'); W(((a+1,d),(b-1,d)),[.72],1.1,1.0,3.65,'door')
    W(((a+1,d),(b-1,d)),[.28,.72],1.05,4.45,6.05)
    s.box(b-1.18,b-0.82,c+2.2,c+5.2,1.0,4.25,mat='accent')  # east sliding garage door panel
    for seg in [((b-1,c),(b-1,d)),((a+1,d),(a+1,c))]: W(seg,[.5],0.98,1.8,4.0)
    s.band(a+1,b-1,c,d,0,1.02,mat='trim',off=0.16); s.box(a+1,b-1,c-1.1,c+0.2,0,1.5,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m, ridge 8.6 from Sec.7 proportions; Overture ML 3.4 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
