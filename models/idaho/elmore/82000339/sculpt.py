#!/usr/bin/env python3
"""Gorby Opera Theater (82000339), Idaho St., Glenns Ferry, Idaho.
Evidence read/viewed: NPS nomination Section 7 + photos (see README).
1914 Gorby Opera Theater, 42x100 ft brick with concrete trim, unbroken rectangle, scenehouse rear, parapeted front with central round-arched entry, storefront at left opposed by pair of small windows right, battered-base pilasters with geometric dropped caps, coffered arch band with keystone, paired round-arched windows each side of upper facade, stepped parapet crests. Photos viewed: from southeast and arch detail with marquee.
MATCH: REJECTED nearest/top 14c125b0 (61 m2, 7.9x7.8 m - absurd vs documented 42x100 ft/390 m2). Chosen 81e815ad 11.9 m south, 538 m2 merged envelope; historic 12.8 m width modelled inset at documented scale (footprint_problem: merged), depth 29 m matches 100 ft. L-shaped 7cb67711 NW rejected as neighbouring fabric.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -162deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000339"; NAME='Gorby Opera Theater'; GERS="81e815ad-8fbf-4ad5-aebf-005718480bc6"
ANG=-162; EAVE=9.0; TOTAL=9.6; W=12.8; D=29.0
WALL=[0.52, 0.3, 0.22, 1]; ROOF=[0.36, 0.32, 0.3, 1]; ACCENT=[0.8, 0.74, 0.64, 1]; TEXTURE="brick"
ANCHOR=(-115.2986069,42.9541462)
FOOTPRINTS=[
 {'gersId': '81e815ad-8fbf-4ad5-aebf-005718480bc6', 'version': 2, 'outline': [[-115.2987148, 42.9541688], [-115.2986223, 42.9539674], [-115.2983917, 42.9540241], [-115.2985058, 42.9542725], [-115.2986602, 42.9542345], [-115.2986386, 42.9541875], [-115.2987148, 42.9541688]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000003235ae241ed35cc0896e0734227a4540ce16b5a01cd35cc09f39909a1b7a4540763980d918d35cc0448c32761d7a4540a52a12b81ad35cc0707ced99257a45407ae7ab3f1dd35cc0821b295b247a4540b01413e51cd35cc04260e5d0227a45403235ae241ed35cc0896e0734227a4540",-115.2986069,42.9541462)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    # Orientation: parapeted front = -v face (photo from southeast), storefront
    # left / small pair right as seen on that face; scenehouse to rear (+v).
    # Stage-5: parapet is a front wall with stepped crests+straps (not a slab),
    # arch/coffers enlarged, marquee seated on hangers+posts, historic 42 ft
    # width inset in merged envelope with a low demoted side addition.
    s=UVSculptor(PTS,T,_th)
    def dark(seg,t,w,h0,h1):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w+0.16,[(-.5,h0-.05),(.5,h0-.05),(.5,h1+.05),(-.5,h1+.05)],'trim',0.055)
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],'roof',0.08)
    s.walls(-W2,W2,-D2,D2,0,7.3)                        # auditorium/scenehouse body
    s.roof_shed_v(-W2,W2,-D2+1.2,D2,8.0,6.75,over=0.15) # roof behind parapet
    s.walls(W2,W2+3.2,-D2+2,D2-4,0,3.6,mat='wall')      # demoted merged addition
    s.box(W2,W2+3.2,-D2+2,D2-4,3.6,3.78,mat='roof')
    s.box(-W2,W2,-D2-0.02,-D2+0.55,0,EAVE,mat='wall')   # parapeted front wall
    s.box(-W2-0.08,W2+0.08,-D2-0.22,-D2+0.55,EAVE,EAVE+0.18,mat='accent') # flat coping
    F=((-W2,-D2),(W2,-D2))
    s.win(F,0.5,3.9,0.15,5.75,'arch',mat='roof')         # central round arch (dark vestibule)
    for u in (-0.95,0.95): dark(F,(u+W2)/W,1.25,0.15,2.85)  # double doors at vestibule back
    for i in range(13):                                  # coffered arch band voussoirs
        a=math.pi*i/12; u=2.28*math.cos(a); h=3.80+2.28*math.sin(a)
        s.box(u-0.17,u+0.17,-D2-0.34,-D2-0.08,h-0.17,h+0.17,mat='accent')
    s.box(-0.20,0.20,-D2-0.42,-D2-0.08,5.95,6.55,mat='trim')  # keystone
    dark(F,0.155,3.1,0.45,3.15); dark(F,0.155,3.1,3.38,4.05)   # storefront + mezzanine
    s.box(-W2+0.25,-2.75,-D2-0.22,-D2+0.02,0.18,0.42,mat='trim')
    for t in (0.805,0.895): dark(F,t,0.82,1.45,3.15)     # small pair right
    s.box(3.35,5.75,-D2-0.26,-D2+0.02,1.28,1.44,mat='accent')  # common sill
    s.box(4.42,4.68,-D2-0.26,-D2+0.02,0.95,1.28,mat='accent')  # drop ornament
    for u in (-4.55,-3.35,3.35,4.55):                    # paired round-arched upper windows
        s.win(F,(u+W2)/W,0.95,6.05,8.30,'arch',mat='roof')
    for u in (-3.95,3.95):
        s.box(u-1.05,u+1.05,-D2-0.26,-D2+0.02,5.82,5.98,mat='accent')
        s.box(u-0.13,u+0.13,-D2-0.26,-D2+0.02,5.48,5.82,mat='accent')
    dark(F,0.5,0.75,6.75,8.15)                           # central rectangular light
    for u in (-2.55,2.55):                               # battered pilasters, dropped caps
        s.box(u-0.48,u+0.48,-D2-0.38,-D2+0.02,0,0.85,mat='accent')
        s.box(u-0.34,u+0.34,-D2-0.30,-D2+0.02,0.85,5.55,mat='wall')
        s.box(u-0.50,u+0.50,-D2-0.40,-D2+0.02,5.55,6.05,mat='accent')
        s.box(u-0.14,u+0.14,-D2-0.40,-D2+0.02,5.15,5.55,mat='accent')
    for u,h in ((-5.75,1.15),(-1.55,1.55),(1.55,1.55),(5.75,1.15)):  # straps + stepped crests
        s.box(u-0.20,u+0.20,-D2-0.30,-D2+0.02,EAVE-1.55,EAVE+0.18,mat='accent')
        s.box(u-0.13,u+0.13,-D2-0.30,-D2+0.02,EAVE-1.95,EAVE-1.55,mat='accent')
        s.box(u-0.62,u+0.62,-D2-0.18,-D2+0.45,EAVE+0.18,EAVE+0.18+h*0.55,mat='wall')
        s.box(u-0.40,u+0.40,-D2-0.18,-D2+0.45,EAVE+0.18+h*0.55,EAVE+0.18+h,mat='wall')
        s.box(u-0.52,u+0.52,-D2-0.26,-D2+0.50,EAVE+0.18+h,EAVE+0.34+h,mat='accent')
    for u in (-3.95,0,3.95):                             # small tabs bisecting bays
        s.box(u-0.11,u+0.11,-D2-0.28,-D2+0.02,EAVE-0.85,EAVE+0.18,mat='accent')
        s.box(u-0.26,u+0.26,-D2-0.20,-D2+0.40,EAVE+0.18,EAVE+0.58,mat='wall')
    # marquee seated: fascia box tied to facade, hangers up, posts to ground
    s.box(-1.85,1.85,-D2-1.55,-D2-0.10,3.05,3.85,mat='accent')
    s.box(-1.95,1.95,-D2-1.62,-D2-0.05,3.85,4.02,mat='roof')
    for u in (-1.65,1.65):
        s.column(u,-D2-1.42,0,3.05,0.09)
        s.box(u-0.05,u+0.05,-D2-1.50,-D2-0.12,4.02,4.55,mat='trim')
    s.box(-0.16,0.16,-D2-1.35,-D2-0.10,4.02,5.55,mat='accent')  # blade sign, seated on marquee
    s.chimney(4.2,9.0,6.9,8.7,0.65)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 9.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
