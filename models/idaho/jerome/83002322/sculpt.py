#!/usr/bin/env python3
"""Brick, Frank J., House (83002322), 300 N. Fillmore St., Jerome, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-22). 1.5-story lava-rock house approx 34x39 ft on full basement, shingled gable roof E-W with flared eaves, tall interior stone chimney, centered shed dormer on south roof from ridge, shingled gables/dormer, outset enclosed porch 8x14 ft offset left on south with tapered square columns and concrete coping, concrete stoop west, two fixed horizontal dormer windows, double-hung stone-section windows with flush concrete lintels, large centered tripartite window on west wall, low shed frame porch 10x24 ft on east. Photos: view from west and southwest.
MATCH: Point-in-footprint; outline 16.6x10.4 m merges main block with south enclosed porch and east frame porch, so documented 11.9x10.4 m house modelled inset with porches at documented scale, not filled to outline. Chosen GERS 529f2129-fa44-4346-a50d-9dc841fb099c v4, score 90.0, dist 0.0 m, area 163.6 m2, Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-114.5087307, 42.7262411), never the NRHP point. Frame u=east, v=north.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83002322"; NAME='Brick, Frank J., House'; GERS="529f2129-fa44-4346-a50d-9dc841fb099c"
ANG=0; EAVE=3.4; TOTAL=6.4
WALL=[0.3, 0.26, 0.22, 1]; ROOF=[0.19, 0.17, 0.15, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-114.5087307,42.7262411)
FOOTPRINTS=[{'gersId': '529f2129-fa44-4346-a50d-9dc841fb099c', 'version': 4, 'outline': [[-114.5086295, 42.7261974], [-114.5086322, 42.726288], [-114.5088319, 42.7262848], [-114.5088292, 42.7261942], [-114.5086295, 42.7261974]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000f911bf628da05cc059b85109f45c4540522c126e8da05cc016bd5301f75c4540576aacb390a05cc07cca7be6f65c4540fd4f59a890a05cc0bfc579eef35c4540f911bf628da05cc059b85109f45c4540",-114.5087307,42.7262411)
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
    s.walls(-7.5,4.4,-3.2,5.0,0,3.4)
    s.roof_gable(-7.5,4.4,-3.2,5.0,3.4,6.4,axis='u',over=0.45,gable='roof')
    s.walls(-7.0,-2.8,-5.2,-3.2,0,2.7)  # stone porch walls, not trim
    s.roof_shed_v(-7.0,-2.8,-5.2,-3.2,2.7,3.3,over=0.25)
    s.walls(4.4,8.0,-3.5,3.5,0,2.5)  # frame porch in wall material, not blank trim
    s.roof_shed_u(4.4,8.0,-3.5,3.5,3.1,2.5,over=0.25)

def openings(s):
    for u in (-6.2,-5.0,-3.8): op(s,u,-5.2,0.95,0.8,2.3,0,-1,frame=True)
    door(s,-1.6,-3.2,1.0,0,-1)
    for u in (0.2,2.4): op(s,u,-3.2,0.95,1.0,2.6,0,-1)
    for u in (-5.5,-2.5,0.5,3.0): op(s,u,5.0,0.95,1.0,2.6,0,1)
    op(s,-7.5,0.9,1.05,1.0,2.7,-1,0)
    for v in (-0.05,1.85): op(s,-7.5,v,0.5,1.15,2.55,-1,0,lintel=False)
    for v in (0.32,1.48): s.box(-7.62,-7.5,v-0.06,v+0.06,1.0,2.7,mat='trim')
    for v in (-2.3,0.0,2.3): op(s,8.0,v,0.95,0.85,2.15,1,0,frame=True)
    op(s,6.2,-3.5,0.95,0.85,2.15,0,-1,frame=True)
    op(s,6.2,3.5,0.95,0.85,2.15,0,1,frame=True)
    for u in (-5.5,-1.0,3.0): op(s,u,-3.2,0.8,0.25,0.85,0,-1,lintel=False)

def details(s):
    # Stage 6: dormer face brought down-slope to a tall vertical shingled
    # face (windows proud on it, framed, entablature heads), east/south
    # porches articulated with framed openings, coping and corner posts.
    s.walls(-3.4,0.4,-1.95,0.6,4.25,5.95,mat='roof',sides='EW')
    for i in range(3): s.seg((-2.13+1.27*i,-1.95),(-3.4+1.27*i,-1.95),4.25,5.95,'trim')
    s.roof_shed_v(-3.4,0.4,-1.95,0.6,5.95,6.35,over=0.2)
    for u in (-2.4,-0.6):
        op(s,u,-1.95,1.3,4.85,5.55,0,-1,lintel=False,frame=True)
        s.box(u-0.78,u+0.78,-2.14,-1.98,5.66,5.84,mat='trim')  # entablature head
        s.box(u-0.78,u+0.78,-2.12,-1.98,4.62,4.74,mat='trim')  # outset sill
        for du in (-0.33,0.0,0.33):  # sixteen-pane horizontal sash divisions
            s.box(u+du-0.025,u+du+0.025,-2.06,-2.0,4.87,5.53,mat='trim')
        s.box(u-0.63,u+0.63,-2.06,-2.0,5.17,5.23,mat='trim')
    for (u,v) in ((7.85,-3.35),(7.85,3.35),(-6.85,-5.05),(-2.95,-5.05)):
        s.box(u-0.14,u+0.14,v-0.14,v+0.14,0,2.55,mat='trim')  # porch corner posts
    s.band(4.4,8.0,-3.5,3.5,2.32,2.5,mat='trim',off=0.09)  # east porch coping/eave band
    s.band(-7.0,-2.8,-5.2,-3.2,2.52,2.7,mat='trim',off=0.09)  # south porch concrete coping
    s.chimney(1.8,0.9,4.4,7.1,w=0.85,mat='wall')
    s.band(-7.5,4.4,-3.2,5.0,0,0.75,mat='trim',off=0.08)
    s.box(-8.3,-7.0,-4.6,-3.4,0,0.55,mat='trim')

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 6.4m from documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
