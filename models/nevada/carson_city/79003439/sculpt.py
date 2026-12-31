#!/usr/bin/env python3
"""Clemens, Orion, House (502 N. Division St., Carson City).
Evidence: Orion Clemens House, 502 N Division. NPS Text Section 7 + Photos viewed. 33x44 ft, ten rooms two floors, timber pedestals/stucco to groundline, wood frame originally shiplap now stuccoed, covered porch SE corner three columns, three stuccoed brick chimneys (S gable interior, NE outer, E gable centre), front door Division (E) transom/panelled glass/stained-glass side panels, 6/6 double-hung, bay window front E sitting room, ell gable roof gables to Division + Spear, two small W gables, flat annex NW, boxed eaves double brackets.
MATCH: Top score 46.3 (>=34), dist 10.8 m, name-sim 'Orion Clemens House', margin 32.5. Accepted.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79003439"; NAME="Clemens, Orion, House"; GERS="5e53d8c2-d98c-4c7d-8352-ce1e380d060d"
ANG=0; EAVE=6.2; TOTAL=8.8
WALL=[0.84, 0.78, 0.66, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.3, 0.26, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-119.76976716666667,39.16668943333334)
FOOTPRINTS=[
 {'gersId': '5e53d8c2-d98c-4c7d-8352-ce1e380d060d', 'version': 2, 'outline': [[-119.7697008, 39.1666923], [-119.7697005, 39.1667512], [-119.7698396, 39.1667516], [-119.7698403, 39.1666246], [-119.7697611, 39.1666244], [-119.7697607, 39.1666925], [-119.7697008, 39.1666923]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000001fed24c742f15dc05d7f5c2c56954340c0cde2c542f15dc0cd48731a589543409b4a500d45f15dc02047ce1d5895434024e93f1045f15dc0c3da73f453954340e98e0fc443f15dc09a5bc6f253954340c00f62c243f15dc087fe092e569543401fed24c742f15dc05d7f5c2c56954340",-119.76976716666667,39.16668943333334)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    def sashE(x,ys,h0,h1,w=1.0):
        for y in ys:
            s.box(x-0.03,x+0.11,y-0.035,y+0.035,h0,h1,mat='trim')
            for h in (h0+(h1-h0)/3,h0+2*(h1-h0)/3): s.box(x-0.03,x+0.11,y-w/2,y+w/2,h-0.035,h+0.035,mat='trim')
    def sashS(y,xs,h0,h1,w=1.0):
        for x in xs:
            s.box(x-0.035,x+0.035,y-0.11,y+0.03,h0,h1,mat='trim')
            for h in (h0+(h1-h0)/3,h0+2*(h1-h0)/3): s.box(x-w/2,x+w/2,y-0.11,y+0.03,h-0.035,h+0.035,mat='trim')
    # Stage 5 fix: ell re-locked to footprint L (N bar full width, S wing W;
    # SE notch = porch), bay divisions, 6/6 sash bars over glass (no X read).
    s.box(-6.5,6.0,0.1,7.1,0,0.7,mat='trim'); s.box(-6.5,0.8,-7.4,0.3,0,0.7,mat='trim')
    s.walls(-6.3,5.8,0.3,6.9,0.7,6.2)  # N bar, gable to Division (E)
    s.walls(-6.3,0.6,-7.2,0.3,0.7,6.2)  # S wing, gable to Spear (S)
    s.roof_gable(-6.3,5.8,0.3,6.9,6.2,8.8,axis='u',over=0.5)
    s.roof_gable(-6.3,0.6,-7.2,0.3,6.2,8.6,axis='v',over=0.5)
    # E bay window (front sitting room), two levels, divided lights
    s.walls(5.8,6.95,1.6,4.9,0.7,5.55,sides='NES')
    s.roof_hip(5.8,6.95,1.6,4.9,5.55,6.25,0.8,over=0.25)
    for h0,h1 in ((1.25,3.9),(4.35,5.45)):
        W((6.95,1.6),(6.95,4.9),[0.24,0.5,0.76],0.72,h0,h1)
        sashE(6.95,[2.39,3.25,4.11],h0,h1,0.72)
    # SE covered porch in footprint notch, three columns
    s.box(0.6,5.2,-4.4,0.3,0.4,0.7,mat='trim')
    for u,v in ((4.85,-4.0),(4.85,-0.15),(1.0,-4.0)): s.column(u,v,0.7,3.85,0.17)
    s.box(0.45,5.35,-4.55,0.45,3.85,4.12,mat='trim')
    s.roof_hip(0.45,5.35,-4.55,0.45,4.12,4.85,1.5,over=0.28)
    s.rail(((4.85,-4.0),(4.85,-0.15)),0.7,1.65,n=8)
    s.steps(((5.2,-4.4),(5.2,0.3)),0.5,w=2.0,top=0.7,n=3)
    # Front door on E wall of S wing opening to porch, stained-glass sidelights
    W((0.6,-4.2),(0.6,0.3),[0.42],1.2,0.8,3.65,'door')
    W((0.6,-4.2),(0.6,0.3),[0.18,0.66],0.42,1.15,3.65)
    W((0.6,-4.2),(0.6,0.3),[0.42],1.0,4.4,5.9); sashE(0.6,[-2.31],4.4,5.9)
    # E facade N bar + S gable + W/N elevations, 6/6 rhythm both floors
    W((5.8,0.3),(5.8,6.9),[0.9],1.05,1.35,4.0); W((5.8,0.3),(5.8,6.9),[0.9],1.05,4.4,5.9)
    sashE(5.8,[6.24],1.35,4.0); sashE(5.8,[6.24],4.4,5.9)
    W((-6.3,-7.2),(0.6,-7.2),[0.3,0.72],1.05,1.35,4.0); W((-6.3,-7.2),(0.6,-7.2),[0.3,0.72],1.05,4.4,5.9)
    sashS(-7.2,[-4.23,-1.33],1.35,4.0); sashS(-7.2,[-4.23,-1.33],4.4,5.9)
    W((-6.3,6.9),(-6.3,-7.2),[0.16,0.42,0.68,0.88],1.0,1.35,4.0)
    W((-6.3,6.9),(-6.3,-7.2),[0.16,0.42,0.68,0.88],1.0,4.4,5.9)
    W((5.8,6.9),(-6.3,6.9),[0.25,0.55,0.85],1.0,1.35,4.0); W((5.8,6.9),(-6.3,6.9),[0.25,0.55,0.85],1.0,4.4,5.9)
    s.win(((5.8,0.3),(5.8,6.9)),0.5,0.9,6.55,7.95)  # E gable window
    s.win(((-6.3,-7.2),(0.6,-7.2)),0.5,0.9,6.55,7.8)
    # Boxed eaves, double brackets (paired rows) all principal eaves
    s.band(-6.3,5.8,0.3,6.9,5.82,6.2,mat='trim',off=0.13)
    s.band(-6.3,0.6,-7.2,0.3,5.82,6.2,mat='trim',off=0.13)
    s.brackets(((6.15,0.3),(6.15,6.9)),5.82,n=11); s.brackets(((6.3,0.3),(6.3,6.9)),5.82,n=11)
    s.brackets(((-6.3,-7.55),(0.6,-7.55)),5.82,n=11); s.brackets(((-6.3,-7.7),(0.6,-7.7)),5.82,n=11)
    s.chimney(-2.85,-6.5,7.5,9.35,0.85,mat='accent')  # S gable interior
    s.chimney(-5.7,6.2,7.3,9.15,0.85,mat='accent')  # NE outer (approx)
    s.chimney(3.4,3.6,7.7,9.55,0.85,mat='accent')  # E gable centre ridge
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2 m two floors / ridge 8.8 m photo proportion; Overture 5.18 m ML rejected.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
