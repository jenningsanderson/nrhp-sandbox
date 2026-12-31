#!/usr/bin/env python3
"""Monroe Presbyterian Church (20 E. 100 North, Monroe).
Evidence: 1884 one-story gable-roofed native stone Presbyterian church, rough-faced coursed ashlar, wooden belfry atop symmetrical front (south) gable: shingled truncated-pyramid base, open arched section on eight columns, tall steep flared hip roof; two front entrances, four tall 4/4 windows each east/west side, bargeboard gable decoration. NPS Text Sec.7 + Photos viewed.
MATCH: Nearest 13.8m (score 26.2), 223.2m2 11.2x23.9m N-S trace; long nave axis and 20E100N address converge. Assumptive, identity held.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="80003963"; NAME='Monroe Presbyterian Church'; GERS="147358cd-d484-45a0-ab03-a631915850e7"
ANG=0; EAVE=4.8; TOTAL=12.85
WALL=[0.81, 0.75, 0.65, 1]; ROOF=[0.34, 0.3, 0.26, 1]; ACCENT=[0.4, 0.32, 0.24, 1]; TEXTURE="ashlar"
ANCHOR=(-112.1219189375, 38.633992275)
FOOTPRINTS=[
 {'gersId': '147358cd-d484-45a0-ab03-a631915850e7', 'version': 2, 'outline': [[-112.1219967, 38.634074], [-112.1219991, 38.6338582], [-112.1218874, 38.6338574], [-112.1218858, 38.6339989], [-112.1219207, 38.6339991], [-112.1219202, 38.6340389], [-112.121871, 38.6340386], [-112.1218706, 38.6340731], [-112.1219967, 38.634074]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
install_panelization(Builder,[True,1.7])  # panelized walls: openings read in render, form unchanged
PTS=footprint_from_wkb("01030000000100000009000000132e3fcbce075cc0389f3a56295143400d2950d5ce075cc095a6f74322514340d932cf00cd075cc0eea9413d22514340323619facc075cc099993ee02651434026cd7a8ccd075cc0c218ece12651434032ee618acd075cc027f2c92f285143402cd505bccc075cc068b3452d28514340025658bacc075cc0fde2ad4e29514340132e3fcbce075cc0389f3a5629514340",-112.1219189375,38.633992275)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-7.0,4.2,-14.9,9.0  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        # openings with depth: dark inset box + trim sill/lintel (regular, aligned; arch = stepped head)
        (ax,ay),(bx,by)=seg; n,_L=s.B.outward(s.T(ax,ay),s.T(bx,by)); horiz=abs(bx-ax)>abs(by-ay)
        def bx_(cx,cy,ww,dep,hh0,hh1,mat):
            if horiz: s.box(cx-ww/2,cx+ww/2,cy-n[1]*0.03,cy+n[1]*dep,hh0,hh1,mat=mat)
            else: s.box(cx-n[0]*0.03,cx+n[0]*dep,cy-ww/2,cy+ww/2,hh0,hh1,mat=mat)
        for t in ts:
            cx,cy=ax+(bx-ax)*t,ay+(by-ay)*t
            bx_(cx,cy,w+0.26,0.2,h0-0.12,h0-0.02,'trim'); bx_(cx,cy,w+0.26,0.2,h1+0.02,h1+0.14,'trim')
            bx_(cx,cy,w,0.17,h0,h1,'accent' if kind=='door' else 'roof')
            if kind in ('arch','gothic'):
                bx_(cx,cy,w*0.62,0.17,h1-0.05,h1+w*0.3,'roof'); bx_(cx,cy,0.2,0.2,h1+w*0.18,h1+w*0.42,'trim')
            elif kind=='disc':
                bx_(cx,cy,w*0.66,0.19,h0+(h1-h0)*0.18,h1-(h1-h0)*0.18,'roof')
            else:
                bx_(cx,cy,w,0.19,(h0+h1)/2-0.04,(h0+h1)/2+0.04,'trim')

    s.walls(a+1,b-1,c,d,0,4.8); s.roof_gable(a+1,b-1,c,d,4.8,8.0,axis='v',over=0.5)  # steep nave roof
    # identity: openings/features

    for seg in [((b-1,c),(b-1,d)),((a+1,d),(a+1,c))]:
        W(seg,[.16,.39,.61,.84],1.1,1.35,4.3,'arch')  # four tall windows each side
    W(((a+1,c),(b-1,c)),[.28,.72],1.15,0,3.0,'arch'); W(((a+1,c),(b-1,c)),[.5],0.9,3.6,5.2,'arch')  # two front entrances + gable window
    W(((b-1,d),(a+1,d)),[.5],1.0,1.5,4.1)
    # materials/refinement

    s.band(a+1,b-1,c,d,4.5,4.8,off=0.14)
    # three-part belfry at photo scale: shingled truncated-pyramid base, open arched stage, tall flared spire
    s.pyramid(-1.4,c+1.6,2.05,2.05,6.9,8.35,mat='roof')
    s.walls(-2.55,-0.25,c+0.45,c+2.75,8.35,9.95,mat='trim')
    for seg in [((-2.55,c+0.45),(-0.25,c+0.45)),((-0.25,c+2.75),(-2.55,c+2.75)),((-0.25,c+0.45),(-0.25,c+2.75)),((-2.55,c+2.75),(-2.55,c+0.45))]:
        W(seg,[.5],1.15,8.55,9.9,'arch')
    for du in (-1.15,1.15):
        for dv in (-1.15,1.15): s.column(-1.4+du,c+1.6+dv,8.35,9.95,0.15)
    s.box(-2.85,-0.0+0.05,c+0.15,c+3.05,9.95,10.2,mat='trim')
    s.pyramid(-1.4,c+1.6,1.6,1.6,10.2,12.5)  # steep square spire, aligned with stage
    s.column(-1.4,c+1.6,12.4,12.85,0.06)  # finial
    s.steps(((a+1,c),(b-1,c)),0.28,w=1.6,top=0.5,n=3); s.steps(((a+1,c),(b-1,c)),0.72,w=1.6,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.8m nave, ridge 7.6, belfry spire to 12.5 from photo; Overture ML 5.1 approx eave only.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
