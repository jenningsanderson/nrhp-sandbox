#!/usr/bin/env python3
"""Bowers Mansion (76001143), 19 mi. S of Reno off U.S. 395, Reno.
Evidence read/viewed: Bowers Mansion U-shaped Georgian/Italianate, veranda three sides cupola, flat roof bracketed projecting eaves turned balusters quoins, granite+sandstone, eastern 2-story core dog-leg to 1-story els jut 8ft, south el >20ft wide dining/kitchen, north el 24ft storage/library, els ~44ft, west courtyard. Photo1 2-story mansion veranda cupola.
MATCH: Top 565a4d4a score62.4 dist1.8m area446m2 name Bower's Mansion accepted; U plan modelled inside footprint.
Frame: u at -14deg from east, u -13..13m, v -11..11m, front +v unless body notes otherwise.
Anchor = footprint ring vertex-mean (-119.84141583636364, 39.28455067272727), never the NRHP point.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage-5 fix applied, held pending independent re-judge (sculptor a558ba99-df9a-4c6c-af6d-d579749e8a49); same-agent self-check only.
"""
import math, sys
from pathlib import Path
REF="76001143"; NAME='Bowers Mansion'; GERS="565a4d4a-3474-4f82-9582-1fbf4fb870b7"
ANG=-14; EAVE=7.2; TOTAL=9.0
U0,U1,V0,V1=-13,13,-11,11
WALL=[0.76, 0.7, 0.6, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="ashlar"
ANCHOR=(-119.84141583636364,39.28455067272727)
FOOTPRINTS=[
 {'gersId': '565a4d4a-3474-4f82-9582-1fbf4fb870b7', 'version': 1, 'outline': [[-119.8412938, 39.2844334], [-119.8412365, 39.2845978], [-119.8413714, 39.2846262], [-119.8413577, 39.2846386], [-119.8415125, 39.2846712], [-119.8415361, 39.2846051], [-119.8414149, 39.2845837], [-119.8414446, 39.2844982], [-119.8415538, 39.2845212], [-119.8415706, 39.2844686], [-119.8412823, 39.2844134], [-119.8412938, 39.2844334]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c000000f754f3c1d7f55dc0ee714b5068a44340e5ec9dd1d6f55dc0bcc161b36da443408bb26d07d9f55dc0d94a9ea16ea44340386ff7cdd8f55dc0f116a3096fa4434036ab3e57dbf55dc0790e1b1b70a44340d1f93abadbf55dc02d639ef06da443407f77e1bdd9f55dc0c23c1a3d6da443405599733adaf55dc0ac62e06f6aa44340c5347804dcf55dc06482d0306ba443409b11ef4adcf55dc094de927769a44340094db791d7f55dc0a7c585a867a44340f754f3c1d7f55dc0ee714b5068a44340",*ANCHOR)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
# Stage-5 fix (5772031a-b432-4d3e-9e80-e8765ca1ca58): Els windowed all elevations, quoins all corners, dense baluster rails 3 sides, core floor band vs 1-story els, cupola openings.

def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,k='rect'):
        for t in ts: s.win((p,q),t,w,h0,h1,k)

    s.walls(1,13,V0,V1,0,EAVE); s.box(.6,13.4,V0-.4,V1+.4,EAVE,EAVE+.7,mat='roof')  # 2-story eastern core
    s.band(1,13,V0,V1,3.85,4.1,mat='trim',off=.07)  # core floor band vs 1-story els
    s.walls(-13,1,4.5,11,0,3.9); s.box(-13.4,1.4,4.1,11.4,3.9,4.45,mat='roof')  # north el 24ft
    s.walls(-13,1,-11,-4.5,0,3.9); s.box(-13.4,1.4,-11.4,-4.1,3.9,4.45,mat='roof')  # south el
    for (a,b,c,d) in [(1,13,V0,V1),(-13,1,4.5,11),(-13,1,-11,-4.5)]:  # quoins, all corners
        for (u,v) in [(a,c),(a,d),(b,c),(b,d)]: s.box(u-.28,u+.28,v-.28,v+.28,0,3.9 if a<0 else EAVE,mat='trim')
    s.cyl(7,0,2.3,EAVE+.7,EAVE+2.5,mat='trim',seg=12); s.cone(7,0,2.7,EAVE+2.5,EAVE+4.3,mat='roof',seg=12)
    W((5.2,-2.3),(8.8,-2.3),[.25,.5,.75],.7,EAVE+1.1,EAVE+2.2,'arch')  # cupola openings
    s.box(13,15,V0,V1,0,.7,mat='trim'); s.box(1,13,V1,V1+1.9,0,.7,mat='trim'); s.box(1,13,V0-1.9,V0,0,.7,mat='trim')
    s.roof_shed_u(12.8,15.3,V0,V1,4.0,3.6,over=.2); s.roof_shed_v(1,13,V1-.2,V1+2.2,4.0,3.6,over=.2); s.roof_shed_v(1,13,V0-2.2,V0+.2,3.6,4.0,over=.2)
    for v in (-9,-4.5,0,4.5,9): s.column(14.75,v,.7,3.6,.11)
    for u in (2,6,10): s.column(u,V1+1.7,.7,3.6,.11); s.column(u,V0-1.7,.7,3.6,.11)
    s.rail(((14.85,V0),(14.85,V1)),.7,1.6,n=30)  # turned balusters, dense
    s.rail(((1,V1+1.85),(13,V1+1.85)),.7,1.6,n=18); s.rail(((13,V0-1.85),(1,V0-1.85)),.7,1.6,n=18)
    s.brackets(((15.1,V0),(15.1,V1)),3.65,n=14); s.brackets(((13.2,V0),(13.2,V1)),EAVE,n=14)  # bracketed eaves
    for t in (.14,.32,.68,.86): W(Rt[0],Rt[1],[t],1.2,1.4,3.5); W(Rt[0],Rt[1],[t],1.2,4.5,6.7)
    W(Rt[0],Rt[1],[.5],1.4,.7,3.5,'door'); W(Rt[0],Rt[1],[.5],1.2,4.5,6.7)
    for (a,b) in [((-13,11),(1,11)),((1,-11),(-13,-11)),((-13,-11),(-13,-4.5)),((-13,4.5),(-13,11)),((-13,-4.5),(1,-4.5)),((1,4.5),(-13,4.5))]:
        W(a,b,[.2,.5,.8],1.1,1.2,3.2)  # els detailed all elevations, no blank slabs
    for t in (.2,.5,.8): W(F[0],F[1],[t],1.1,4.5,6.7); W(Bk[0],Bk[1],[t],1.1,4.5,6.7)
    s.chimney(4,-6,7.6,9.8,.75,mat='accent'); s.chimney(4,6,7.6,9.8,.75,mat='accent')

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 7.2m/total 9.0m from nomination form, photo proportion and Overture height 6.0.",
 photo_credit="NRHP nomination Photos PDF / substitute source in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",
          extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge","judgeScores":[3.5, 3, 3, 3.5, 4],"stage":5}))
if __name__=="__main__":
    main()
