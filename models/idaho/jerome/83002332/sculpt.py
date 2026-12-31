#!/usr/bin/env python3
"""Newman, J. W. and Rachel, House and Bunkhouse (83002332), E of Jerome, Jerome, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-22). House: one-story approx 27x31 ft, shallow shingled gable roof narrow enclosed eaves, tongue-and-groove gable siding above one-story stone walls, interior red brick chimney, gable front centered door with narrow 1/1 sash each side, gabled overporch on steel pipes over concrete stoop, full-width frame addition approx 12 ft across rear with lower gable roof. Bunkhouse behind house on high basement approx 14x18 ft, shingled gable roof, shingles in gables, entrance offset left through low gable entrance hall approx 8x6 ft, 2/2 window on right and left walls. Photos: house from south, bunkhouse from west.
MATCH: Nearest outline 9.9 m away, 9.9x23.8 m / 193 m2, merges house+rear addition+bunkhouse along N-S; both documented buildings modelled inset at documented scale within it, gap between them left open. Chosen GERS e0a47278-1ffe-4abe-a097-ccaa0e522901 v4, score 30.1, dist 9.9 m, area 192.8 m2, Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-114.3252534, 42.6646869), never the NRHP point. Frame u=east, v=north.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83002332"; NAME='Newman, J. W. and Rachel, House and Bunkhouse'; GERS="e0a47278-1ffe-4abe-a097-ccaa0e522901"
ANG=0; EAVE=3.0; TOTAL=5.2
WALL=[0.35, 0.3, 0.24, 1]; ROOF=[0.34, 0.31, 0.28, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-114.3252534,42.6646869)
FOOTPRINTS=[{'gersId': 'e0a47278-1ffe-4abe-a097-ccaa0e522901', 'version': 4, 'outline': [[-114.3252098, 42.6645523], [-114.3251959, 42.6647391], [-114.3252493, 42.6647413], [-114.3252476, 42.6647649], [-114.3253011, 42.6647671], [-114.3253168, 42.6645567], [-114.3252098, 42.6645523]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000add5c33cd0945cc0a47dbd0c10554540c5d27602d0945cc0ad6fbb2b1655454000a370e2d0945cc078e62f3e165545408f464fdbd0945cc0ad832804175545409576b4bbd1945cc077fa9c1617554540b8358efdd1945cc0396ba63110554540add5c33cd0945cc0a47dbd0c10554540",-114.3252534,42.6646869)
T,_th=uv_transform(ANG)

def op(s,u,v,w,h0,h1,nx,ny,mat="accent",lintel=True,frame=False):
    # plain dark sash quad, proud of the wall on its explicit outward normal
    du,dv=-ny,nx; o=0.07
    if frame:  # pale frame behind the dark sash, still proud of the wall
        fw=o-0.025
        pts=[(u-du*(w/2+0.11)+nx*fw,v-dv*(w/2+0.11)+ny*fw,h0-0.11),(u+du*(w/2+0.11)+nx*fw,v+dv*(w/2+0.11)+ny*fw,h0-0.11),
             (u+du*(w/2+0.11)+nx*fw,v+dv*(w/2+0.11)+ny*fw,h1+0.11),(u-du*(w/2+0.11)+nx*fw,v-dv*(w/2+0.11)+ny*fw,h1+0.11)]
        s.B.g.quad("trim",*[P(s.T(a,b),h) for a,b,h in pts],normal=[nx,0,-ny])
    pts=[(u-du*w/2+nx*o,v-dv*w/2+ny*o,h0),(u+du*w/2+nx*o,v+dv*w/2+ny*o,h0),
         (u+du*w/2+nx*o,v+dv*w/2+ny*o,h1),(u-du*w/2+nx*o,v-dv*w/2+ny*o,h1)]
    s.B.g.quad(mat,*[P(s.T(a,b),h) for a,b,h in pts],normal=[nx,0,-ny])
    if lintel:
        lw=w+0.24; o2=0.085
        pts=[(u-du*lw/2+nx*o2,v-dv*lw/2+ny*o2,h1),(u+du*lw/2+nx*o2,v+dv*lw/2+ny*o2,h1),
             (u+du*lw/2+nx*o2,v+dv*lw/2+ny*o2,h1+0.16),(u-du*lw/2+nx*o2,v-dv*lw/2+ny*o2,h1+0.16)]
        s.B.g.quad("trim",*[P(s.T(a,b),h) for a,b,h in pts],normal=[nx,0,-ny])
def door(s,u,v,w,nx,ny,h0=0.05,h1=2.25):
    op(s,u,v,w,h0,h1,nx,ny,mat="roof")
def cap(s,u0,u1,v0,v1,h,mat="roof"):
    s.B.g.quad(mat,P(s.T(u0,v0),h),P(s.T(u1,v0),h),P(s.T(u1,v1),h),P(s.T(u0,v1),h),normal=[0,1,0])

def massing(s):
    # Stage 6: documented sizes inset in the merged outline with a clear
    # 1.2 m gap "just behind" the house (house front -13.4, bunkhouse
    # rear 8.2, outline -14.9..8.9) instead of filling its full length.
    # Bunkhouse corrected to 14 ft wide; gables/addition in wall material,
    # not heavy trim tint.
    s.walls(-4.1,4.1,-13.4,-3.95,0,3.0)  # house 27x31 ft
    s.roof_gable(-4.1,4.1,-13.4,-3.95,3.0,5.2,axis='v',over=0.4,gable='wall')
    s.walls(-4.1,4.1,-3.95,-0.3,0,2.7)  # full-width rear addition, 12 ft
    s.roof_gable(-4.1,4.1,-3.95,-0.3,2.7,4.6,axis='v',over=0.3,gable='wall')
    s.walls(-2.15,2.15,2.7,8.2,0,3.6)  # bunkhouse 14x18 ft, high basement
    s.roof_gable(-2.15,2.15,2.7,8.2,3.6,5.8,axis='v',over=0.4,gable='roof')
    s.walls(-2.15,0.25,0.9,2.7,0,2.4)  # entrance hall 8x6 ft, offset left
    s.roof_gable(-2.15,0.25,0.9,2.7,2.4,3.2,axis='v',over=0.25,gable='roof')

def openings(s):
    door(s,0,-13.4,1.0,0,-1)
    for u in (-2.6,2.6):  # narrow documented 1/1 front sash, framed
        op(s,u,-13.4,0.62,0.95,2.65,0,-1,lintel=False,frame=True)
        s.box(u-0.55,u+0.55,-13.56,-13.44,2.76,2.92,mat='trim')  # shouldered lintel
        s.box(u-0.5,u+0.5,-13.56,-13.44,0.78,0.9,mat='trim')  # lug sill
        s.box(u-0.3,u+0.3,-13.52,-13.46,1.77,1.83,mat='trim')  # meeting rail
    for v in (-11.0,-8.0,-5.6): op(s,-4.1,v,0.8,1.0,2.5,-1,0,frame=True); op(s,4.1,v,0.8,1.0,2.5,1,0,frame=True)
    for v in (-2.8,-1.2): op(s,-4.1,v,0.8,1.0,2.3,-1,0,lintel=False,frame=True); op(s,4.1,v,0.8,1.0,2.3,1,0,lintel=False,frame=True)
    op(s,1.25,2.7,0.8,1.6,3.1,0,-1,frame=True)  # bunkhouse front 2/2
    door(s,-0.95,0.9,0.95,0,-1)
    op(s,-2.15,5.45,0.85,1.6,3.1,-1,0,frame=True); op(s,2.15,5.45,0.85,1.6,3.1,1,0,frame=True)
    for u in (-2.15,2.15):  # 2/2 divisions on bunkhouse side windows
        s.box(u-0.03,u+0.03,5.42,5.48,1.62,3.08,mat='trim')
        s.box(u-0.03,u+0.03,5.05,5.85,2.32,2.38,mat='trim')
    op(s,0,8.2,0.8,1.6,3.1,0,1,frame=True)
    op(s,-2.15,5.45,0.75,0.35,0.95,-1,0,lintel=False,frame=True)  # basement window

def details(s):
    # gabled overporch on steel pipes: fascia, framed door, stepped stoop
    s.roof_gable(-1.3,1.3,-14.3,-13.4,2.75,3.45,axis='v',over=0.2,gable='wall')
    s.box(-1.42,1.42,-14.42,-14.3,2.58,2.78,mat='trim')
    for u in (-1.1,1.1): s.column(u,-14.15,0.3,2.75,r=0.06,mat='trim')
    for u in (-0.58,0.58): s.box(u-0.07,u+0.07,-13.52,-13.42,0.05,2.42,mat='trim')
    s.box(-0.65,0.65,-13.52,-13.42,2.3,2.46,mat='trim')
    s.box(-1.2,1.2,-14.3,-13.4,0,0.3,mat='trim')
    s.box(-0.9,0.9,-14.75,-14.3,0,0.16,mat='trim')
    s.chimney(1.6,-8.7,3.9,6.15,w=0.9,mat='roof')
    # quiet plinths tight to each building, open gap between them
    for i in range(6): s.box(-4.35,4.35,-13.65+2.275*i,-11.375+2.275*i,0,0.28,mat='trim')
    for i in range(4): s.box(-2.4,2.4,0.65+1.95*i,2.6+1.95*i,0,0.28,mat='trim')
    # bunkhouse high basement in wall material with a coping course
    s.band(-2.15,2.15,2.7,8.2,0,1.15,mat='wall',off=0.07)
    s.band(-2.15,2.15,2.7,8.2,1.15,1.28,mat='trim',off=0.09)
    # entrance-hall door frame and step
    for u in (-1.5,-0.4): s.box(u-0.07,u+0.07,0.78,0.88,0.05,2.42,mat='trim')
    s.box(-1.57,-0.33,0.78,0.88,2.3,2.46,mat='trim')
    s.box(-1.5,-0.4,0.35,0.9,0,0.18,mat='trim')

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.0m/total 5.2m from documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
