#!/usr/bin/env python3
"""Morrill Hall, University of Nevada/Reno (74001152), University of Nevada campus, Reno.
Evidence read/viewed: Morrill Hall 1885-86 brick 2 stories mansard wood third story deep basement, Italianate Victorian wood-shingled mansard full dormers, central bell tower Gothic arch, 16ft ceilings. Photo1 brick mansard building central tower, dormers, entry steps.
MATCH: Top 3013cf4f score17.5 dist22.5m area432m2 name Morrill Hall assumptive <=25m, name confirms.
Frame: u at 14deg from east, u -12.9..12.9m, v -8.4..8.4m, front +v unless body notes otherwise.
Anchor = footprint ring vertex-mean (-119.81393414545454, 39.53767967272727), never the NRHP point.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage-5 fix applied, held pending independent re-judge (sculptor a558ba99-df9a-4c6c-af6d-d579749e8a49); same-agent self-check only.
"""
import math, sys
from pathlib import Path
REF="74001152"; NAME='Morrill Hall, University of Nevada/Reno'; GERS="3013cf4f-e8fa-43a4-a4b5-3a07e842ee32"
ANG=14; EAVE=9.2; TOTAL=13.8
U0,U1,V0,V1=-12.9,12.9,-8.4,8.4
WALL=[0.55, 0.34, 0.26, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-119.81393414545454,39.53767967272727)
FOOTPRINTS=[
 {'gersId': '3013cf4f-e8fa-43a4-a4b5-3a07e842ee32', 'version': 4, 'outline': [[-119.8137709, 39.5376517], [-119.8138189, 39.5377997], [-119.8138247, 39.5377986], [-119.8140967, 39.5377461], [-119.8141108, 39.5377434], [-119.8140631, 39.5375963], [-119.8139563, 39.537617], [-119.8139583, 39.5376232], [-119.8139154, 39.5376315], [-119.8138814, 39.5376381], [-119.8138791, 39.5376308], [-119.8137709, 39.5376517]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c000000ef7b8ad214f45dc0c4115ac5d1c443407817de9b15f45dc039a6dd9ed6c4434054cb31b415f45dc0d46aa395d6c4434004920b291af45dc099863cddd4c4434081542f641af45dc0e65196c6d4c4434058d81d9c19f45dc0ad799ff4cfc44340e2372adc17f45dc0066344a2d0c44340b2b38de417f45dc012c946d6d0c443407d2d9e3017f45dc054e6e61bd1c44340a7f402a216f45dc0b34a4453d1c4434077595d9816f45dc042a90716d1c44340ef7b8ad214f45dc0c4115ac5d1c44340",*ANCHOR)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
# Stage-5 fix (5772031a-b432-4d3e-9e80-e8765ca1ca58): Steep wood-shingle mansard planes + flat top, paired Gothic bell arches, steep cap/finial, columned entry portico, outward mansard dormers.

def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,k='rect'):
        for t in ts: s.win((p,q),t,w,h0,h1,k)

    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,12.6,2.6,over=.45)  # steep wood-shingled mansard plane
    s.box(U0+2.6,U1-2.6,V0+2.6,V1-2.6,12.6,13.1,mat='roof')  # near-flat mansard top
    s.walls(-2.6,2.6,V1-2,V1+1.6,0,15.2)  # central bell tower
    s.pyramid(0,V1-.2,3.0,2.5,15.2,18.8); s.chimney(0,V1-.2,18.4,19.4,.35,mat='trim')  # steep cap + finial
    W((-2.6,V1+1.6),(2.6,V1+1.6),[.32,.68],1.0,11.4,14.6,'gothic')  # paired Gothic bell arches
    W((-2.6,V1+1.6),(2.6,V1+1.6),[.5],.9,8.2,10.4,'gothic')
    for u in (-4.4,-1.5,1.5,4.4): s.column(u,V1+3.4,.7,4.6,.2)  # columned entry portico
    s.box(-5.4,5.4,V1+1.2,V1+3.9,4.6,5.05,mat='trim'); s.roof_gable(-5.4,5.4,V1+1.2,V1+3.9,5.05,6.2,axis='v',over=.25)
    s.box(-5.4,5.4,V1+1.2,V1+3.9,0,.7,mat='trim'); s.steps(((-5.4,V1+3.9),(5.4,V1+3.9)),.5,w=4,top=.7,n=4)
    W((-2.6,V1+1.6),(2.6,V1+1.6),[.5],1.9,.7,3.9,'door')
    for t in (.1,.24,.38,.62,.76,.9):
        W(F[0],F[1],[t],1.15,1.7,4.4,'arch'); W(F[0],F[1],[t],1.15,5.6,8.5,'arch')
        W(Bk[0],Bk[1],[t],1.1,1.7,4.4,'arch'); W(Bk[0],Bk[1],[t],1.1,5.6,8.5,'arch')
    for seg in (Lf,Rt):
        for t in (.22,.5,.78): W(seg[0],seg[1],[t],1.1,1.7,4.4,'arch'); W(seg[0],seg[1],[t],1.1,5.6,8.5,'arch')
    for u in (-10,-6.5,6.5,10): s.dormer(u,V1-1.4,'N',9.6,w=1.25,h=1.8)  # mansard dormers facing out
    for u in (-10,-6.5,0,6.5,10): s.dormer(u,V0+1.4,'S',9.6,w=1.25,h=1.8)
    s.band(U0,U1,V0,V1,8.75,9.2,mat='trim',off=.09)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 9.2m/total 13.8m from nomination form, photo proportion and Overture height 8.816761016845703.",
 photo_credit="NRHP nomination Photos PDF / substitute source in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",
          extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge","judgeScores":[3.5, 3.5, 3, 3.5, 3],"stage":5}))
if __name__=="__main__":
    main()
