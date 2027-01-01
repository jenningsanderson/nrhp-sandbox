#!/usr/bin/env python3
"""Gile, Ephraim C., House (85001907), 311 8th Ave., S., Princeton. Evidence: ca.1872 1.5-story Gothic Revival brick house, L-plan, squared-columned porch width of front inside el (enclosed ca.1965), moderately sloped asphalt roof, two narrow street dormers, 6/6 sash throughout, scrollwork beneath eaves, heavy Gothic window cornice mouldings/finials, rear summer-kitchen wing extended to garage 1950s. Photo looking northwest viewed: front gable wing + side wing dormers. MATCH: Nearest 14206b14 score29.9 dist10.1m area189.8m2 L-shaped bbox15.2x16.1m assumptive <=25m identity_held; L form converges with nomination. Anchor=footprint ring vertex-mean, never NRHP point. Frame u at 0.0deg, footprint extent 15.2x16.1m, front per body comments. No procedural generator; explicit dimensions from evidence."""
import math,sys
from pathlib import Path
REF="85001907"; NAME='Gile, Ephraim C., House'; GERS="14206b14-e77f-453a-8a75-bd45f173d7ee"
ANG=0.0; EAVE=4.7; TOTAL=7.6; W=15.17; D=16.13; CU=1.50; CV=-0.86
WALL=[0.55, 0.32, 0.25, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-93.58512081,45.56596127)
FOOTPRINTS=[{'gersId':'14206b14-e77f-453a-8a75-bd45f173d7ee','version':4,'outline':[[-93.5851458, 45.565884], [-93.5850119, 45.5658805], [-93.5850042, 45.566023], [-93.5851327, 45.5660264], [-93.5851344, 45.5659945], [-93.585196, 45.5659961], [-93.5851989, 45.5659436], [-93.5851426, 45.5659421], [-93.5851458, 45.565884]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor,footprint_from_wkb,uv_transform,ModelSpec,write_model
PTS=footprint_from_wkb("0103000000010000000900000013995e07736557c032aa0ce36ec846405591c0d5706557c0d978b0c56ec8464073c174b5706557c054e4107173c846407e946cd0726557c01856968d73c84640eff08dd7726557c0a29bfd8172c846400070ecd9736557c0ef94698f72c84640ee4916e6736557c0b4b002d770c84640c59ff2f9726557c0fc766dca70c8464013995e07736557c032aa0ce36ec84640",-93.58512081,45.56596127)
_T0,_th=uv_transform(ANG)
T=lambda u,v:_T0(u+CU,v+CV)  # centre model on footprint uv bbox centre
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)

    # L plan: east front-gable wing + south/west side wing (footprint pts approx)
    s.walls(0,7.6,-8,7.6,0,EAVE); s.roof_gable(0,7.6,-8,7.6,EAVE,TOTAL,axis='v',over=0.4)
    s.walls(-7.4,0.4,-8,-0.5,0,4.3); s.roof_gable(-7.4,0.4,-8,-0.5,4.3,6.6,axis='u',over=0.4)
#S2
    s.win(((0,7.6),(7.6,7.6)),0.5,1.15,5.0,6.6); s.win(((0,7.6),(7.6,7.6)),0.28,1.05,1.0,3.4); s.win(((0,7.6),(7.6,7.6)),0.72,1.05,1.0,3.4)
    s.win(((0,7.6),(7.6,7.6)),0.5,1.15,0.25,2.7,'door')
    for u in (-5.6,-2.4): s.dormer(u,-1.4,'N',3.55,w=1.05,h=1.45)
    for t in (0.25,0.55,0.85): s.win(((7.6,7.6),(7.6,-8)),t,1.05,1.0,3.4); s.win(((7.6,-8),(-7.4,-8)),t,1.05,1.0,3.4)
    for t in (0.3,0.7): s.win(((-7.4,-0.5),(0.4,-0.5)),t,1.05,1.0,3.3)
#S3
    s.box(-7.2,0.2,-0.6,1.7,2.95,3.2,mat='roof')  # porch roof inside el
    for u in (-6.8,-4.6,-2.4,-0.2): s.column(u,1.45,0.25,2.95,0.13)
    s.box(-7.2,0.2,-0.6,1.7,0,0.25,mat='trim')
    s.brackets(((0,7.75),(7.6,7.75)),4.7,n=9); s.brackets(((-7.4,-0.35),(0.4,-0.35)),4.3,n=9)  # scrollwork eaves suggestion
    s.column(3.8,7.7,7.35,8.25,0.07)  # gable finial
    s.chimney(3.8,-3,6.6,8.2,0.8)
    s.steps(((0,7.6),(7.6,7.6)),0.5,w=1.9,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.7m/total 7.6m from nomination form, photo proportion and footprint extent; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
