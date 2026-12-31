#!/usr/bin/env python3
"""Welsh Tract Baptist Church (Welsh Tract Rd., Newark). Evidence: Section 7: 'simple rectangular brick building with a wood-shingled jerkinhead roof'; 'iron date stone in the north facade, inscribed 1746'; 'brickwork is laid in Flemish bond, with segmental arches over the rectangular windows'; 'north (front) wall has been covered with smooth stucco'; 'belt course survives on the rear wall, to which has been added a frame shed'; 'wide box cornice'; 'rear wall and the sidewalls each have two windows with modern, six-over-six sash'; 'on the north the two present doors replace the original central entrance'. Photos viewed: stucco north gable front with two doors, brick side wall with two tall windows, jerkinhead (clipped gable) roof, rear frame shed, graveyard. MATCH: Top candidate chosen: exact name, score 52.4, dist 12.6 m (NRHP point just off the footprint). Identity confident. Footprint main rectangle plus small south shed projection matches text/photos; carriage sheds/caretaker house across road not modelled. Frame u at 95 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="73000527"; NAME='Welsh Tract Baptist Church'; GERS="906d7ea5-587b-400f-bdb7-f129f91c9378"
ANG=95; EAVE=4.4; TOTAL=7.4
WALL=[0.46, 0.25, 0.19, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-75.7518406111111, 39.65020596666667)
FOOTPRINTS=[
 {'gersId': '906d7ea5-587b-400f-bdb7-f129f91c9378', 'version': 1, 'outline': [[-75.7517936, 39.6502968], [-75.7519239, 39.6502883], [-75.7519104, 39.6501654], [-75.751867, 39.6501682], [-75.7518644, 39.6501454], [-75.7518151, 39.6501486], [-75.7518175, 39.6501709], [-75.75178, 39.6501733], [-75.7517936, 39.6502968]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000e555e7621df052c0c358f0ec3cd343402be56b851ff052c058bca2a53cd343406d61cc4c1ff052c0d1feac9e38d3434044fcc3961ef052c019f329b638d34340b541dc8b1ef052c08a52e7f637d34340e5c814bd1df052c02545bf1138d34340dfc325c71df052c0cb27d0cc38d343405c72dc291df052c0bf1df2e038d34340e555e7621df052c0c358f0ec3cd34340",-75.7518406111111,39.65020596666667)
T,_th=uv_transform(ANG)
def W(s,seg,ts,w,h0,h1,k="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,k)

def jerkinhead(s):
    # True clipped gable: side slopes run to a short ridge (u -1.6..7.3,
    # v 0.7, 7.4 m); each end is a gable wall rising to a 6.25 m clip line
    # (v -1.62..3.02) capped by a small triangular hip plane to the ridge end.
    def Q(mat,pts): s.B.g.quad(mat,*[P(s.T(u,v),h) for u,v,h in pts])
    def Tr(mat,pts): s.B.g.triangle(mat,*[P(s.T(u,v),h) for u,v,h in pts])
    u0,u1,v0,v1,vm=-4.3,10.0,-5.35,6.75,0.7
    c0,c1,ch=-1.62,3.02,6.25; r0,r1,rh=-1.6,7.3,7.4
    # south slope (pentagon, planar: h depends only on v)
    Q("roof",[(u0,v0,4.4),(u1,v0,4.4),(u1,c0,ch),(r1,vm,rh)])
    Tr("roof",[(u0,v0,4.4),(r1,vm,rh),(r0,vm,rh)])
    Tr("roof",[(u0,v0,4.4),(r0,vm,rh),(u0,c0,ch)])
    # north slope
    Q("roof",[(u1,v1,4.4),(u0,v1,4.4),(u0,c1,ch),(r0,vm,rh)])
    Tr("roof",[(u1,v1,4.4),(r0,vm,rh),(r1,vm,rh)])
    Tr("roof",[(u1,v1,4.4),(r1,vm,rh),(u1,c1,ch)])
    # clipped-end hip planes
    Tr("roof",[(u1,c0,ch),(u1,c1,ch),(r1,vm,rh)])
    Tr("roof",[(u0,c1,ch),(u0,c0,ch),(r0,vm,rh)])
    # gable walls above eave: stucco (trim) north front, brick rear
    Q("trim",[(9.7,-4.9,4.4),(9.7,6.3,4.4),(9.7,c1,ch),(9.7,c0,ch)])
    Q("wall",[(-4.0,6.3,4.4),(-4.0,-4.9,4.4),(-4.0,c0,ch),(-4.0,c1,ch)])
def massing(s):
    s.box(-4.1,9.8,-5.0,6.4,0,0.3,mat='trim')
    s.walls(-4.0,9.7,-4.9,6.3,0,4.4)                      # rectangular brick church
    s.seg((9.7,-4.9),(9.7,6.3),0,4.4,mat='trim',off=0.03) # smooth stucco north front
    jerkinhead(s)
    s.walls(-6.5,-4.0,-1.6,2.6,0,2.7,mat='trim')          # rear frame shed
    s.roof_gable(-6.5,-4.0,-1.6,2.6,2.7,3.35,axis="u",over=0.2)
def openings(s):
    W(s,((9.7,-4.9),(9.7,6.3)),[0.28,0.72],1.05,0.12,2.7,"door")   # two north doors
    W(s,((-4.0,6.3),(9.7,6.3)),[0.32,0.68],1.0,1.15,3.55)          # west side, two windows
    W(s,((9.7,-4.9),(-4.0,-4.9)),[0.32,0.68],1.0,1.15,3.55)        # east side, two windows
    W(s,((-4.0,6.3),(-4.0,2.6)),[0.5],0.9,1.15,3.3); W(s,((-4.0,-1.6),(-4.0,-4.9)),[0.5],0.9,1.15,3.3)  # rear pair flanking shed
    W(s,((-6.5,-1.6),(-6.5,2.6)),[0.5],0.9,0.12,2.25,"door")
def refine(s):
    s.band(-4.0,9.7,-4.9,6.3,4.05,4.4,mat='trim',off=0.14)  # wide box cornice
    s.band(-4.0,9.7,-4.9,6.3,0.3,0.55,mat='trim',off=0.07)  # bevelled watertable
    s.box(9.68,9.84,0.32,1.08,3.2,3.9,mat='accent')       # iron 1746 date stone panel
    s.chimney(4.8,0.7,6.7,8.35,w=0.55)
    s.steps(((9.7,-4.9),(9.7,6.3)),0.28,w=1.6,top=0.28,n=2); s.steps(((9.7,-4.9),(9.7,6.3)),0.72,w=1.6,top=0.28,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4 m, ridge 7.4 m from photo proportions (single tall story); no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
