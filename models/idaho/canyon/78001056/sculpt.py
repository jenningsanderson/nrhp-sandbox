#!/usr/bin/env python3
"""Sterry Hall (78001056), College of Idaho campus, Caldwell, Idaho.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cached tranche2-15).
French Renaissance two-and-one-half-story brick hall on raised cut-stone foundation, seven bays wide with abbreviated side wings, central three bays outset with one-story cut-stone entryway, Ionic columns and entablature, truncated hipped roof with hooded dormers, cut-stone window sills, denticulated cornice, back repeats front design. Photo shows steep truncated hip roof, dormers and seven-bay brick facade.
MATCH: Exact-name point-in-footprint candidate; 42.9x23.6m/910m2 outline is larger than seven-bay main block, modelled inset with side wings demoted; too-big.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 137.8deg, model 32.0x16.0m offset (0,0) from anchor.
No procedural generator; explicit dimensions from evidence above. Plain sash helper only (no fan-triangulated panes)."""
import math, sys
from pathlib import Path
REF="78001056"; NAME='Sterry Hall'; GERS="e80633ae-c456-4879-a52b-67c7d93d96f8"
ANG=137.8; EAVE=9.4; TOTAL=13.2; W=32.0; D=16.0; CU=0; CV=0
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.57, 0.36, 0.28, 1]; ROOF=[0.28, 0.28, 0.31, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
ANCHOR=(-116.67676495384616,43.653771692307686)
FOOTPRINTS=[
 {'gersId': 'e80633ae-c456-4879-a52b-67c7d93d96f8', 'version': 3, 'outline': [[-116.6765464, 43.6537039], [-116.6764847, 43.6537513], [-116.6768056, 43.6539636], [-116.6768747, 43.6539173], [-116.6769078, 43.6539395], [-116.6770039, 43.6538647], [-116.6769702, 43.653842], [-116.6770075, 43.653813], [-116.6768804, 43.6537275], [-116.6766876, 43.6535977], [-116.6766496, 43.6536273], [-116.6766133, 43.6536029], [-116.6765127, 43.6536813], [-116.6765464, 43.6537039]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000e000000808e45894c2b5dc042e2c391acd34540a4af7b864b2b5dc0d79b621faed34540fa6f6fc8502b5dc020634914b5d3454059ff42ea512b5dc0f2e4e48fb3d3454011da1775522b5dc003081f4ab4d34540ed702a08542b5dc02241a7d6b1d345407657d17a532b5dc028603b18b1d3454064e94317542b5dc08e59f624b0d345406b532b02522b5dc0787fbc57add34540f5e681d94e2b5dc0d31ee516a9d345407fb61f3a4e2b5dc0eaa2320faad3454079e2dea14d2b5dc00f098442a9d345400975ecfb4b2b5dc0dec02ed4abd34540808e45894c2b5dc042e2c391acd34540",-116.67676495384616,43.653771692307686)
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
def _P3(u,v,h):
    x,y=T(u,v); return [x,h,-y]
def quad(s,pts,mat='roof'):
    s.B.g.quad(mat,*[_P3(u,v,h) for u,v,h in pts],u=3,v=2)
def tri(s,pts,mat='wall'):
    s.B.g.triangle(mat,*[_P3(u,v,h) for u,v,h in pts])
def arch(s,u,v,w,h0,h1,face='S'):
    # plain segmental-arch sash built from strips: no fan/X triangulation
    spring=h1-w*0.32
    sash(s,u,v,w,h0,spring,face=face)
    for k in range(5):
        off=(k-2)*w/5; hh=spring+(h1-spring)*(1-(off/(w/2))**2)**0.5
        if face in 'SN':
            s.box(u+off-w/10-0.05,u+off+w/10+0.05,v-0.06,v+0.06,spring-0.05,hh+0.07,mat='trim')
            s.box(u+off-w/10,u+off+w/10,v-0.085,v+0.085,spring-0.05,hh,mat='accent')
        else:
            s.box(u-0.06,u+0.06,v+off-w/10-0.05,v+off+w/10+0.05,spring-0.05,hh+0.07,mat='trim')
            s.box(u-0.085,u+0.085,v+off-w/10,v+off+w/10,spring-0.05,hh,mat='accent')

def massing():
    s=UVSculptor(PTS,T,_th)
    s.box(U0,U1,V0,V1,0,1.2,mat='trim')  # raised cut-stone foundation
    s.walls(U0,U1,V0,V1,1.2,EAVE)
    s.walls(CU-7,CU+7,V0-1.4,V0+2,1.2,EAVE)  # outset central three bays
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL-0.7,6.5,over=0.5)  # truncated hip
    s.box(CU-8,CU+8,CV-2.2,CV+2.2,TOTAL-0.7,TOTAL,mat='roof')  # truncation cap
    for du in (-18.2,18.2):
     s.walls(CU+du-2.4,CU+du+2.4,V0+1.8,V1-1.8,1.2,6.9)  # abbreviated side wings, demoted/shrunk so seven-bay block dominates
     s.roof_hip(CU+du-2.4,CU+du+2.4,V0+1.8,V1-1.8,6.9,8.7,2.0,over=0.3)
    return s
def openings(s):
    door(s,CU,V0-1.45,1.7,1.2,4.2)
    for i in range(7):
     u=CU-13.5+i*4.5; v=V0-1.45 if abs(u-CU)<7 else V0
     sash(s,u,v,1.7,2.0,4.6); sash(s,u,v,1.7,5.8,8.4)
     sash(s,u,V1,1.7,2.0,4.6); sash(s,u,V1,1.7,5.8,8.4)  # back repeats front
     for vv in (v,V1):
      for hh in (1.88,5.68): s.box(u-1.05,u+1.05,vv-0.14,vv+0.14,hh,hh+0.16,mat='trim')  # cut-stone sills
    return s
def features(s):
    for du in (-2.4,2.4): s.column(CU+du,V0-3.0,1.2,4.9,0.3)  # Ionic entry columns
    s.box(CU-3.6,CU+3.6,V0-3.4,V0-1.2,4.9,5.35,mat='trim')  # cut-stone entry entablature
    s.box(CU-1.35,CU+1.35,V0-1.62,V0-1.38,1.2,4.55,mat='trim')  # stone entry surround
    door(s,CU,V0-1.66,1.7,1.2,4.2)
    for du in (-10.5,-3.5,3.5,10.5):  # enlarged hooded dormers, front and back
     for vv,sgn in ((V0,1),(V1,-1)):
      s.box(CU+du-1.45,CU+du+1.45,min(vv+sgn*0.35,vv+sgn*3.2),max(vv+sgn*0.35,vv+sgn*3.2),9.55,11.45,mat='wall')
      s.roof_hip(CU+du-1.45,CU+du+1.45,min(vv+sgn*0.35,vv+sgn*3.2),max(vv+sgn*0.35,vv+sgn*3.2),11.45,12.55,1.15,over=0.32)  # hood
      arch(s,CU+du,vv+sgn*0.3,1.45,9.85,11.3,face='S' if sgn>0 else 'N')
      s.box(CU+du-1.0,CU+du+1.0,vv+sgn*0.18-0.12,vv+sgn*0.18+0.12,9.68,9.86,mat='trim')  # stone sill
    s.band(U0,U1,V0,V1,8.9,9.4,mat='trim',off=0.13)  # denticulated cornice level
    return s
def build():
    return features(openings(massing()))
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.4m/total 13.2m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
