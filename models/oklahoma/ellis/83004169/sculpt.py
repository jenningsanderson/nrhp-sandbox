#!/usr/bin/env python3
"""Bank of Gage (83004169), 18 Main St., Gage.
Evidence read/viewed: NPS nomination Text Section 7 + Photos (in Text PDF where Photos PDF not digitized). Two-story brick bank+store, flat tar roof, 3 chimneys (1 projecting), machicolated beltcourse/cornice, recessed NE-corner bank entry on single square brick column with 3-pane toplight, east storefront recessed entry flanked by 6x6 display windows + clerestory, 6x8 bank window, upper double/single double-hung rhythm, metal awnings, corner pilasters. Photos viewed.
MATCH: score 90.0 point-in-footprint, margin 58.9 over adjacent 460.6m2 row building; footprint 13.2x29.9m smaller than nomination 60x120ft (18.3x36.6m) - identity held, footprint may exclude addition/party-wall strip. GERS 3df0c924-07c4-4898-9491-344ae8374a50 v1 score 90.0 dist 0.0m area 392.8m2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13.2m at -59deg, v depth 29.9m. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83004169"; NAME="Bank of Gage"; GERS="3df0c924-07c4-4898-9491-344ae8374a50"
ANG=-59; EAVE=7.6; TOTAL=8.0; W=13.2; D=29.9
WALL=[0.42, 0.22, 0.18, 1]; ROOF=[0.25, 0.24, 0.24, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-99.75721725,36.320482925)
FOOTPRINTS=[{'gersId': '3df0c924-07c4-4898-9491-344ae8374a50', 'version': 1, 'outline': [[-99.7570363, 36.3205011], [-99.7571122, 36.320603], [-99.7573982, 36.3204647], [-99.7573223, 36.3203629], [-99.7570363, 36.3205011]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a198614873f058c0806a172e06294240c499ba8674f058c0efffe3840929424027c34c3679f058c0e002bffc0429424004c2f3f777f058c0052dc9a601294240a198614873f058c0806a172e06294240",-99.75721725,36.320482925)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-5 fix: ground floor actually recessed at NE bank entry + east storefront
    for i in range(6):  # panelled upper walls (render legibility, same plane)
        a=-D2+i*D/6; b=-D2+(i+1)*D/6
        s.seg((W2,a),(W2,b),3.8,EAVE); s.seg((-W2,b),(-W2,a),0,EAVE)
    for i in range(3):
        a=-W2+i*W/3; b=-W2+(i+1)*W/3
        s.seg((a,D2),(b,D2),3.8,EAVE); s.seg((b,-D2),(a,-D2),0,EAVE)
    s.seg((-W2,D2),(2.2,D2),0,3.8)                       # front solid west of recess
    s.seg((2.2,D2-1.6),(W2-0.45,D2-1.6),0,3.8)          # recessed bank-entry back wall
    s.seg((2.2,D2),(2.2,D2-1.6),0,3.8)                  # recess return
    for a,b in ((D2,11.0),(11.0,6.5),(3.5,-2.0),(-2.0,-8.0),(-8.0,-D2)):  # east solid flanks, panelled
        s.seg((W2,a),(W2,b),0,3.8)
    s.seg((W2-1.2,6.5),(W2-1.2,3.5),0,3.8)              # recessed storefront entry back
    s.seg((W2,6.5),(W2-1.2,6.5),0,3.8); s.seg((W2-1.2,3.5),(W2,3.5),0,3.8)
    s.box(2.2,W2,D2-1.6,D2,3.62,3.8,mat='trim'); s.box(W2-1.2,W2,3.5,6.5,3.62,3.8,mat='trim')  # recess soffits
    s.box(-W2,W2,-D2,D2,EAVE,TOTAL,mat='roof')
    s.win(F,0.28,1.83,0.55,2.99)  # documented 6x8ft bank window
    s.win(((2.2,D2-1.6),(W2-0.45,D2-1.6)),0.55,1.2,0.15,2.95,'door')
    s.win(((2.2,D2-1.6),(W2-0.45,D2-1.6)),0.55,1.8,3.05,3.55)  # 3-pane toplight
    for t in (0.22,0.5,0.78): s.win(F,t,1.0,4.4,6.7)
    for v in (8.5,1.5):  # 6x6ft display windows + clerestory flanking recessed entry
        t=(D2-v)/D; s.win(Rt,t,1.83,0.6,2.43); s.win(Rt,t,1.83,2.55,3.25)
    s.win(((W2-1.2,6.5),(W2-1.2,3.5)),0.5,1.2,0.15,3.0,'door')
    # east upper documented rhythm: double,double,single,double,single (+2 south singles inferred)
    for v in (11.0,7.5,0.5):
        for dv in (-0.45,0.45): s.win(Rt,(D2-(v+dv))/D,0.75,4.4,6.7)
    for v in (4.0,-3.0,-7.0,-11.0): s.win(Rt,(D2-v)/D,1.0,4.4,6.7)
    for t in (0.18,0.42,0.66,0.88): s.win(Lf,t,1.0,4.4,6.7)
    s.win(Lf,0.35,1.1,0.15,2.9,'door'); s.win(Lf,0.62,1.0,1.0,3.0)
    s.win(Bk,0.5,1.1,0.15,2.9,'door')
    for t in (0.25,0.75): s.win(Bk,t,1.0,4.4,6.7)
    s.band(-W2,W2,-D2,D2,3.75,4.05,mat='trim',off=0.09)
    s.band(-W2,W2,-D2,D2,7.15,7.6,mat='trim',off=0.12)
    s.box(W2-0.45,W2,D2-0.45,D2,0,3.8,mat='wall')  # single square brick corner column
    s.box(-W2,2.2,D2,D2+0.95,3.32,3.44,mat='trim')  # thin front metal awning
    s.box(W2,W2+0.95,-1.0,12.0,3.32,3.44,mat='trim')  # east awning, storefront zone only
    for cu,cv in ((-W2,D2),(W2,D2),(W2,-D2),(-W2,-D2)):  # corner pilasters
        s.box(cu-0.2,cu+0.2,cv-0.2,cv+0.2,0,EAVE,mat='trim')
    s.brackets(F,7.15,n=14); s.brackets(Rt,7.15,n=28)  # machicolated cornice course
    s.chimney(-2,6,EAVE,8.7,0.8); s.chimney(2,-4,EAVE,8.2,0.7); s.chimney(-1,-11,EAVE,8.2,0.7)
    s.steps(F,0.72,w=1.8,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.0m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
