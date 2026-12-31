#!/usr/bin/env python3
"""St. Mary's Catholic Church (15000144), 14920 SE. 232 Rd., Kinsley.
Evidence: 1904, rebuilt 1928 after fire; smooth-cut limestone Gothic Revival, west front, red clay tile gable-front roof, central projecting tower with double door+Gothic transom, round stained-glass window above, square stone belfry with Gothic louvered vents + metal steeple/crucifix (photo: copper-orange spire), quoin-like rough stones, one Gothic window each side of tower under angled parapet, five Gothic stained-glass windows each north/south, east rear two doors + round window, cellar door south rear. Text-embedded Photos 1-7 viewed; Photos PDF is placeholder.
MATCH: Chosen 8871dcb9 298.6m2 24.5x12.1m E-W nave, dist27.9 score12.1; only church-scale footprint, second candidate 131.4m2 south is school/hall per nomination setting. Point offset north of building. identity_held: assumptive (dist>25m, score<34) but isolated rural site + size/orientation convergence.
Frame: u at -1.3deg, U -12.24..12.24, V -6.08..6.09 from footprint outline; anchor=ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="15000144"; NAME="St. Mary's Catholic Church"; GERS="8871dcb9-9bb5-43c5-bef6-de1488ffc9e4"
ANG=-1.3; EAVE=5.9; TOTAL=16.4
U0=-12.24; U1=12.24; V0=-6.08; V1=6.09; W=U1-U0; D=V1-V0
WALL=[0.76, 0.68, 0.53, 1]; ROOF=[0.55, 0.22, 0.16, 1]; ACCENT=[0.25, 0.3, 0.45, 1]; TEXTURE="stone"
ANCHOR=(-99.6422041,37.984936675)
FOOTPRINTS=[{'gersId': '8871dcb9-9bb5-43c5-bef6-de1488ffc9e4', 'version': 4, 'outline': [[-99.6420632, 37.9849892], [-99.642342, 37.984994], [-99.642345, 37.9848842], [-99.6420662, 37.9848793], [-99.6420632, 37.9849892]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c47d3f9017e958c0e474482014fe424039b69e211ce958c0cc608c4814fe4240f2ef332e1ce958c06fac7aaf10fe42407db7d49c17e958c0f200608610fe4240c47d3f9017e958c0e474482014fe4240",-99.6422041,37.984936675)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,9.3,axis='u',over=0.35)
    s.walls(U0-1.3,U0+1.9,-2.0,2.0,0,10.6)
    s.pyramid(U0+0.3,0,2.05,2.45,10.6,15.6,mat='roof')
    # Stage 2 openings
    Wf=((U0,V1),(U0,V0)); Ef=((U1,V0),(U1,V1)); Nf=((U0,V1),(U1,V1)); Sf=((U1,V0),(U0,V0))
    Tf=((U0-1.3,2.0),(U0-1.3,-2.0))
    s.win(Tf,0.5,1.9,0.15,3.4,'gothic')
    s.win(Tf,0.5,0.95,4.6,5.6,'disc')
    s.win(Tf,0.5,1.05,8.3,10.2,'gothic')
    for seg in (Nf,Sf):
        for t in (0.18,0.36,0.54,0.72,0.9): s.win(seg,t,1.05,1.7,4.9,'gothic')
    s.win(Wf,0.16,1.0,1.9,4.6,'gothic'); s.win(Wf,0.84,1.0,1.9,4.6,'gothic')
    s.win(Ef,0.5,0.95,5.4,6.4,'disc'); s.win(Ef,0.14,1.05,0.15,2.6,'door'); s.win(Ef,0.86,1.05,0.15,2.6,'door')
    # Stage 3 refinement
    for seg in (((U0-1.3,-2.0),(U0+1.9,-2.0)),((U0+1.9,2.0),(U0-1.3,2.0))):
        s.win(seg,0.22,0.95,8.3,10.2,'gothic')
    s.band(U0-1.3,U0+1.9,-2.0,2.0,7.9,8.15,mat='trim',off=0.1)
    s.band(U0,U1,V0,V1,5.55,5.9,mat='trim',off=0.08)
    for dv in (-2.0,2.0):
        for du in (U0-1.3,U0+1.9): s.box(du-0.28,du+0.28,dv-0.28,dv+0.28,0,10.6,mat='trim')
    s.column(U0+0.3,0,15.4,16.9,0.055,mat='trim')
    s.box(U0-0.15,U0+0.75,-0.07,0.07,16.15,16.3,mat='trim')
    s.chimney(U1-1.6,V1-1.0,7.8,10.4,0.8)
    s.steps(Tf,0.5,w=2.6,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.9m/total 16.4m from nomination dimensions/photo proportion; Overture height 4.411581993103027 not relied on.",photo_credit="NRHP nomination text/photos")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
