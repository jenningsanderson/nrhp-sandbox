#!/usr/bin/env python3
"""Dorman, Henry W. and Ida Frost, House (00000756), 114 Logan St., Caldwell, Idaho.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cached tranche2-15).
Two-story Neo-Classical Revival house, main section 46ft wide by 51ft5in long, L-shaped east wing extending 13ft6in, south additions adding 16ft4in, raised concrete daylight basement, bevel siding, boxed cornice, flat asphalt roof behind solid wooden parapet, paired/triple 16-over-1 double-hung windows, symmetrical north facade with two-tiered portico on two fluted Doric columns, second-story balustrade and French doors, Doric corner pilasters, brick chimney on west. Photo shows white flat-roofed block with full-height portico.
MATCH: Point-in-footprint; 25.6x20.7m outline encompasses main block plus wing/additions at documented total extents, so main block modelled at documented size with wing/additions demoted.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 90.4deg, model 15.7x14.0m offset (1.5,0) from anchor.
No procedural generator; explicit dimensions from evidence above. Plain sash helper only (no fan-triangulated panes)."""
import math, sys
from pathlib import Path
REF="00000756"; NAME='Dorman, Henry W. and Ida Frost, House'; GERS="b0123b81-192e-454e-b1de-d8eaf3afd5de"
ANG=90.4; EAVE=8.4; TOTAL=9.3; W=15.7; D=14.0; CU=1.5; CV=0
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.86, 0.84, 0.78, 1]; ROOF=[0.32, 0.32, 0.34, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="clapboard"
ANCHOR=(-116.69726033333335,43.654837500000006)
FOOTPRINTS=[
 {'gersId': 'b0123b81-192e-454e-b1de-d8eaf3afd5de', 'version': 2, 'outline': [[-116.697353, 43.654906], [-116.697404, 43.654906], [-116.697402, 43.654701], [-116.697201, 43.654702], [-116.697202, 43.654744], [-116.697145, 43.654744], [-116.697146, 43.654838], [-116.697202, 43.654837], [-116.697203, 43.654903], [-116.697256, 43.654903], [-116.697257, 43.654933], [-116.697353, 43.654933], [-116.697353, 43.654906]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000001f317a6ea12c5dc022fab5f5d3d3454060066344a22c5dc022fab5f5d3d345408f8aff3ba22c5dc04ad40b3ecdd34540446ff1f09e2c5dc01a506f46cdd345402c2d23f59e2c5dc049a0c1a6ced345407ae40f069e2c5dc049a0c1a6ced3454062a2410a9e2c5dc0ca1649bbd1d345402c2d23f59e2c5dc0fa9ae5b2d1d3454014eb54f99e2c5dc0b1868bdcd3d34540253ca1d79f2c5dc0b1868bdcd3d345400dfad2db9f2c5dc01c0934d8d4d345401f317a6ea12c5dc01c0934d8d4d345401f317a6ea12c5dc022fab5f5d3d34540",-116.69726033333335,43.654837500000006)
T,_th=uv_transform(ANG)
def sash(s,u,v,w,h0,h1,face='S',bar=True):
    # plain rectangular sash: trim frame + dark glazing + optional meeting rail
    if face in 'SN':
        s.box(u-w/2-0.09,u+w/2+0.09,v-0.055,v+0.055,h0-0.09,h1+0.09,mat='trim')
        s.box(u-w/2,u+w/2,v-0.085,v+0.085,h0,h1,mat='accent')
        if bar: s.box(u-w/2,u+w/2,v-0.095,v+0.095,(h0+h1)/2-0.035,(h0+h1)/2+0.035,mat='trim')
    else:
        s.box(u-0.055,u+0.055,v-w/2-0.09,v+w/2+0.09,h0-0.09,h1+0.09,mat='trim')
        s.box(u-0.085,u+0.085,v-w/2,v+w/2,h0,h1,mat='accent')
        if bar: s.box(u-0.095,u+0.095,v-w/2,v+w/2,(h0+h1)/2-0.035,(h0+h1)/2+0.035,mat='trim')
def door(s,u,v,w,h0,h1,face='S'):
    if face in 'SN':
        s.box(u-w/2-0.09,u+w/2+0.09,v-0.06,v+0.06,h0,h1+0.09,mat='trim')
        s.box(u-w/2,u+w/2,v-0.09,v+0.09,h0,h1,mat='accent')
    else:
        s.box(u-0.06,u+0.06,v-w/2-0.09,v+w/2+0.09,h0,h1+0.09,mat='trim')
        s.box(u-0.09,u+0.09,v-w/2,v+w/2,h0,h1,mat='accent')
def massing():
    s=UVSculptor(PTS,T,_th)
    s.box(U0,U1,V0,V1,0,1.4,mat='trim')  # raised basement
    s.walls(U0,U1,V0,V1,1.4,EAVE)
    s.box(U0+0.3,U1-0.3,V0+0.3,V1-0.3,EAVE,EAVE+0.25,mat='roof')  # flat roof
    s.band(U0,U1,V0,V1,EAVE,TOTAL,mat='wall',off=0.05)  # solid parapet
    s.walls(U0-4.0,U0+2,V0-3.6,V0,1.4,6.9)  # east L wing, demoted/shrunk
    s.box(U0-3.7,U0+1.7,V0-3.3,V0-0.3,6.9,7.08,mat='roof')  # inset flat roof
    s.band(U0-4.0,U0+2,V0-3.6,V0,6.9,7.35,mat='wall',off=0.05)  # wing parapet, not dark slab
    s.walls(U0-4.2,U0,V0+1.5,V1-2.5,0,3.1)  # south additions, demoted/shrunk
    s.box(U0-3.9,U0-0.3,V0+1.8,V1-2.8,3.1,3.26,mat='roof')
    s.band(U0-4.2,U0,V0+1.5,V1-2.5,3.1,3.5,mat='wall',off=0.05)  # addition parapet
    return s
def openings(s):
    door(s,U1,CV,1.2,1.5,3.9,face='E')  # north entry (u+ = north)
    for dv in (-4.7,4.7):  # paired/triple 16-over-1, plain tall sash
     for off in (-0.82,0,0.82): sash(s,U1,CV+dv+off,0.66,1.95,4.25,face='E')
     for off in (-0.48,0.48): sash(s,U1,CV+dv+off,0.72,5.35,7.65,face='E')
    for dv in (-1.9,1.9): door(s,U1,CV+dv,0.95,5.0,7.4,face='E')  # French doors to balcony
    for wu in (U0-2.8,U0-0.2):  # wing sash seated on wing front face V0-3.6, proud
     sash(s,wu,V0-3.6,0.85,2.2,4.4); sash(s,wu,V0-3.6,0.85,5.0,6.5)
    sash(s,U0-4.0,V0-1.8,0.85,2.4,4.6,face='W'); sash(s,U0-4.2,CV,0.9,0.9,2.7,face='W')
    sash(s,U0-4.2,CV+2.8,0.9,0.9,2.7,face='W')
    for du in (-4.8,0,4.8): sash(s,CU+du,V1,0.8,0.35,1.15)  # daylight-basement sash
    for du in (-4.8,0,4.8):
     for off in (-0.48,0.48):
      sash(s,CU+du+off,V1,0.72,1.95,4.25); sash(s,CU+du+off,V1,0.72,5.35,7.65)  # west paired
      sash(s,CU+du+off,V0,0.72,5.35,7.65)  # east upper paired
    return s
def features(s):
    for dv in (-3.5,3.5):  # full-height Doric columns, centred on facade/door, stouter
     s.column(U1+2.35,CV+dv,1.4,EAVE-0.75,0.48)
     s.box(U1+1.85,U1+2.85,CV+dv-0.5,CV+dv+0.5,1.4,1.85,mat='trim')  # column base
     s.box(U1+1.82,U1+2.88,CV+dv-0.53,CV+dv+0.53,EAVE-1.15,EAVE-0.75,mat='trim')  # capital
    s.box(U1-0.1,U1+2.75,CV-4.45,CV+4.45,4.42,4.88,mat='trim')  # balcony slab, seated into facade
    s.brackets(((U1+2.55,CV-4.2),(U1+2.55,CV+4.2)),4.42,n=9)
    s.rail(((U1+2.55,CV-4.35),(U1+2.55,CV+4.35)),4.88,5.78,n=25)  # second-story balustrade
    s.rail(((U1,CV-4.35),(U1+2.55,CV-4.35)),4.88,5.78,n=7); s.rail(((U1,CV+4.35),(U1+2.55,CV+4.35)),4.88,5.78,n=7)
    s.box(U1-0.1,U1+2.85,CV-4.7,CV+4.7,EAVE-0.75,EAVE+0.12,mat='trim')  # deep portico entablature on capitals
    for dv in (-6.8,6.8): s.box(U1-0.12,U1+0.14,CV+dv-0.32,CV+dv+0.32,1.4,EAVE,mat='trim')  # Doric corner pilasters
    s.chimney(CU-1,V1-0.2,EAVE,TOTAL+1.0,w=0.9,mat='roof')  # west brick chimney
    s.band(U0,U1,V0,V1,7.9,8.4,mat='trim',off=0.12)  # boxed cornice
    return s
def build():
    return features(openings(massing()))
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.4m/total 9.3m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
