#!/usr/bin/env python3
"""Adams, Joseph Frederick, House (Off US 163, Bluff).
Evidence: Adams House, Bluff: two-story red sandstone Box Style, locally quarried coursed ashlar, low-pitch hip roof overhanging eaves, gables south/west with diamond-pattern shingle pediments and paired second-story windows, three-part bay with low hip roof on south half of facade, porch spanning remainder, deteriorated one-story frame south addition not modelled (Section 7; Photos pp.1-2 viewed).
MATCH: Point-in-footprint ab4fe966 score 90, 136 m2, margin decisive. Anchor verified.
Frame u at -18 deg from east (footprint long axis), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. No procedural generator;
explicit dimensions from evidence above. Unseen elevations follow the
documented bay rhythm; facade orientation in local frame is approximate."""
import math, sys
from pathlib import Path
REF="85003390"; NAME='Adams, Joseph Frederick, House'; GERS="ab4fe966-16ae-444e-8122-5da3822cdebb"
ANG=-18; EAVE=6.2; TOTAL=8.2
WALL=[0.62, 0.38, 0.28, 1]; ROOF=[0.36, 0.3, 0.26, 1]; ACCENT=[0.85, 0.78, 0.68, 1]; TEXTURE="ashlar"
ANCHOR=(-109.5500438, 37.284370775)
FOOTPRINTS=[
 {'gersId': 'ab4fe966-16ae-444e-8122-5da3822cdebb', 'version': 1, 'outline': [[-109.5499698, 37.2843238], [-109.5499698, 37.2844178], [-109.5501178, 37.2844177], [-109.5501178, 37.2843238], [-109.5499698, 37.2843238]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000693288b432635bc0bb3ce7b864a44240693288b432635bc03cb36ecd67a44240a3fc492135635bc0a7f397cc67a44240a3fc492135635bc0bb3ce7b864a44240693288b432635bc0bb3ce7b864a44240",-109.5500438,37.284370775)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    def tri(p,q,r,mat="roof"):
        def P(z):
            x,y=s.T(z[0],z[1]); return [x,z[2],-y]
        s.B.g.triangle(mat,P(p),P(q),P(r))

    a,b,c0,d0=CU-Wd*0.500+0.25,CU+Wd*0.500-0.25,CV-Dp*0.500+0.25,CV+Dp*0.500-0.25
    s.box(a-0.15,b+0.15,c0-0.15,d0+0.15,0,0.4,mat='trim')
    s.walls(a,b,c0,d0,0.4,EAVE)
    s.roof_hip(a,b,c0,d0,EAVE,TOTAL,2.4,over=0.5)
    # three-part bay, south half of facade, low hip roof
    bu=CU+Wd*0.26
    s.walls(bu-2.3,bu+2.3,c0-1.2,c0,0.4,3.7,sides='SEW')
    s.roof_hip(bu-2.3,bu+2.3,c0-1.2,c0+0.7,3.7,4.6,1.0,over=0.3)
    W(((bu-2.3,c0-1.2),(bu+2.3,c0-1.2)),[0.22,0.5,0.78],0.9,1.0,2.8,'rect')
    # porch spanning remainder (west half), open on columns
    s.roof_shed_v(a,CU+Wd*0.02,c0-2.2,c0,3.15,3.65,over=0.3)
    s.box(a,CU+Wd*0.02,c0-2.2,c0,0.25,0.45,mat='trim')
    for t in (0.08,0.5,0.92): s.column(a+(CU+Wd*0.02-a)*t,c0-2.0,0.45,3.15,0.13)
    s.rail(((a,c0-2.0),(CU+Wd*0.02,c0-2.0)),0.45,1.3,n=8)
    W(((a,c0),(b,c0)),[0.24],1.2,0.4,2.7,'door')
    s.steps(((a,c0-2.2),(CU+Wd*0.02,c0-2.2)),0.5,w=2.0,top=0.45,n=3)
    W(((a,c0),(b,c0)),[0.08,0.42],0.95,1.0,2.7,'rect')
    W(((a,c0),(b,c0)),[0.1,0.42,0.74,0.92],0.95,4.1,5.8,'rect')
    W(((a,d0),(b,d0)),[0.18,0.42,0.66,0.88],0.95,1.0,2.7,'rect')
    W(((a,d0),(b,d0)),[0.18,0.42,0.66,0.88],0.95,4.1,5.8,'rect')
    for seg in (((b,c0),(b,d0)),((a,c0),(a,d0))):
        W(seg,[0.3,0.7],0.95,1.0,2.7,'rect'); W(seg,[0.3,0.7],0.95,4.1,5.8,'rect')
    # south + west gables: diamond-shingle pediments, paired 2nd-story windows
    s.dormer(CU-Wd*0.24,c0+0.6,'S',EAVE-1.3,w=3.4,h=2.0,depth=1.8)
    W(((CU-Wd*0.24-1.7,c0+0.6),(CU-Wd*0.24+1.7,c0+0.6)),[0.3,0.7],0.85,EAVE-0.9,EAVE+0.5,'rect')
    W(((CU-Wd*0.24-1.7,c0+0.6),(CU-Wd*0.24+1.7,c0+0.6)),[0.5],0.55,EAVE+0.75,EAVE+1.3,'disc')
    s.dormer(a+0.6,CV,'W',EAVE-1.3,w=3.4,h=2.0,depth=1.8)
    W(((a+0.6,CV-1.7),(a+0.6,CV+1.7)),[0.3,0.7],0.85,EAVE-0.9,EAVE+0.5,'rect')
    W(((a+0.6,CV-1.7),(a+0.6,CV+1.7)),[0.5],0.55,EAVE+0.75,EAVE+1.3,'disc')
    s.band(a,b,c0,d0,EAVE-0.35,EAVE-0.05,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2 m, total 8.2 m from Section 7/photo proportion and footprint scale; Overture height None noted, not adopted where it conflicts with documented stories.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
