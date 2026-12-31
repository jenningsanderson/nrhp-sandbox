#!/usr/bin/env python3
"""Longino, Dr. H. A., House (82002098), 317 W. Main St., Magnolia.
Evidence: 1910 Dr H. A. Longino House: two-storey three-bay salmon brick veneer, low-pitched hipped terra-cotta tile roof with central dormer and cresting, broad entablature wrapping house/porch/porte-cochere, large front porch on brick piers terminating in NE porte-cochere, French doors with small-paned sidelights/transoms opening to porch-roof balustrade, 12/1 double-hung windows symmetrically arranged, narrow brick quoins, three chimneys, west dining alcove projection, rear south porch. Section 7 read; embedded photos mostly interior/carriage house.
MATCH: Nearest candidate 11.5m, score 28.5, area 270.2m2, complex 20.2x18.8m outline fits house+porch/porte-cochere; smaller/west neighbours rejected. Assumptive nearest <=25m on W. Main; identity_held.
Frame: u at 0deg from east, W=20.3m D=18.7m from footprint bbox; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82002098"; NAME="Longino, Dr. H. A., House"; GERS="7b5a1a42-0cb4-4718-8abb-4e87aacd16bd"
ANG=0; EAVE=7.0; TOTAL=9.3; W=20.3; D=18.7
WALL=[0.72, 0.45, 0.36, 1]; ROOF=[0.6, 0.34, 0.24, 1]; ACCENT=[0.18, 0.22, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-93.24327698,33.26689549)
FOOTPRINTS=[{'gersId': '7b5a1a42-0cb4-4718-8abb-4e87aacd16bd', 'version': 4, 'outline': [[-93.2433308, 33.2669415], [-93.2433673, 33.2669417], [-93.2433686, 33.2668161], [-93.2432865, 33.2668156], [-93.2432866, 33.2667999], [-93.2432249, 33.2667994], [-93.243224, 33.2668891], [-93.2431516, 33.2668886], [-93.2431509, 33.2669582], [-93.2433011, 33.2669592], [-93.243301, 33.2669682], [-93.2433305, 33.2669684], [-93.2433308, 33.2669415]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000020759bb924f57c0fc389a232ba240409d9a7054934f57c025b847252ba24040e477e459934f57c0ecc5ab0727a24040bb438a01924f57c004087a0327a2404086a3f501924f57c0bd89c67f26a24040aac42bff904f57c0d4cb947b26a240408c6665fb904f57c056140a6c29a24040167ebacb8f4f57c06e56d86729a240408ddfcac88f4f57c01333b1af2ba240402ce5c63e924f57c0e4ae14b82ba2404062855b3e924f57c0370994032ca24040a3e716ba924f57c0618841052ca24040020759bb924f57c0fc389a232ba24040",-93.24327698,33.26689549)
_T0,_th=uv_transform(ANG)
def T(u,v):
    return _T0(u+1.6,v+-1.28)
W2=W/2; D2=D/2
Nf=((-W2,D2),(W2,D2)); Sf=((W2,-D2),(-W2,-D2)); Ef=((W2,-D2),(W2,D2)); Wf=((-W2,D2),(-W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2+2.0,W2-3.2,-D2+2.2,D2-2.8,0,EAVE)
    s.roof_hip(-W2+2.0,W2-3.2,-D2+2.2,D2-2.8,EAVE,TOTAL,inset=5.8,over=0.5)
    s.box(-W2+1.2,W2-2.4,D2-2.8,D2+0.1,3.35,3.62,mat='trim')
    for u in (-7.5,-2.5,2.5,6.8):
        s.box(u-0.42,u+0.42,D2-0.75,D2+0.05,0,3.35,mat='wall')
    s.box(W2-3.2,W2+0.2,D2-6.5,D2+0.1,3.35,3.62,mat='trim')
    for v in (D2-6.2,D2-0.6):
        s.box(W2-0.85,W2-0.05,v-0.42,v+0.42,0,3.35,mat='wall')
    # Stage 2: openings/features
    for t in (0.24,0.76):
        s.win(Nf,t,1.5,0.55,3.15); s.win(Nf,t,1.5,4.15,6.55)
    s.win(Nf,0.5,1.8,0.35,3.2,'door'); s.win(Nf,0.5,1.7,4.0,6.6,'door')
    for side in (Ef,Wf):
        for t in (0.28,0.52,0.76):
            s.win(side,t,1.25,1.15,3.25); s.win(side,t,1.25,4.25,6.5)
    for t in (0.3,0.5,0.7):
        s.win(Sf,t,1.25,1.15,3.25); s.win(Sf,t,1.25,4.25,6.5)
    s.dormer(0,D2-4.4,'N',7.45,w=1.7,h=1.5,depth=1.7)
    # Stage 3: materials/refinement
    s.band(-W2+2.0,W2-3.2,-D2+2.2,D2-2.8,6.55,7.02,mat='trim',off=0.12)
    s.rail(((-W2+1.4,D2-0.05),(W2-2.6,D2-0.05)),3.62,4.42,n=15)
    for u,v in ((W2-4.2,1.5),(W2-4.2,-3.5),(-W2+3.2,-4.5)):
        s.chimney(u,v,7.4,9.55,0.85)
    s.steps(Nf,0.5,w=2.8,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 9.3m from nomination form, storey count and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Text PDF embedded photos")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
