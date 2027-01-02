#!/usr/bin/env python3
"""Greene County Courthouse (79001712), Greene and 2nd Sts., Snow Hill.
Evidence: NPS PDFs not digitized. Substitute: NC HPO thematic nomination +
NARA extract + Living New Deal quoting PWA survey -- 1935, Thomas B. Herman,
two-story (three incl. jail/attic) conservative Classical Revival brick,
stone trim, Doric pedimented portico, symmetrical three-part composition,
main block capped by attic, flanking wings, wide frieze band, flat spandrel
panels; plan 95x45 ft. Bay count inferred.
MATCH: named exactly, score 66.7, dist 13.3 m, but area 2342.9 m2 footprint
merges courthouse with later justice-center mass to east/southeast; model is
the historic 95x45 ft block placed in the footprint's west portion, footprint
too-big flagged, identity of GERS held for that reason.
Frame u north along west facade (90 deg), v west; front at +v, block offset
u centre 5.0, v centre 11.0 from anchor (west portion of merged footprint)."""
import sys
from pathlib import Path
REF="79001712"; NAME="Greene County Courthouse"; GERS="45cd28c4-f263-48af-bbf3-8a2f90866f47"
ANG=90.0; EAVE=8.6; TOTAL=11.2; W=29.0; D=13.7
WALL=[0.55,0.32,0.26,1]; ROOF=[0.28,0.28,0.30,1]; ACCENT=[0.84,0.82,0.76,1]; TEXTURE="brick"
ANCHOR=(-77.66988338,35.45543298)
FOOTPRINTS=[{'gersId':GERS,'version':2,'outline':[[-77.6701928, 35.4553534], [-77.6702004, 35.4553391], [-77.6695731, 35.4551161], [-77.6694247, 35.4553933], [-77.6694368, 35.4554517], [-77.6698015, 35.4555764], [-77.669862, 35.4555275], [-77.6699105, 35.4554366], [-77.6699597, 35.455454], [-77.6699055, 35.4555554], [-77.6700985, 35.4556239], [-77.6702351, 35.4553684], [-77.6701928, 35.4553534]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000f0805770e46a53c0ab8f2c0549ba414008f13790e46a53c0888b378d48ba414001b22149da6a53c008b18e3e41ba41409d68b2dad76a53c0a428e1534aba41404aaf720dd86a53c02c34c63d4cba4140f4531c07de6a53c02a6ad55350ba414052b5dd04df6a53c0de76a1b94eba4140cf2f4ad0df6a53c062331bbf4bba4140d548a69ee06a53c08c6a11514cba4140467a51bbdf6a53c01342aca34fba414050a6d1e4e26a53c053e34ae251ba414067c8c221e56a53c0e0d0008349ba4140f0805770e46a53c0ab8f2c0549ba4140",*ANCHOR)
T,_th=uv_transform(ANG)
UC,VC=5.0,11.0; U0,U1,V0,V1=UC-W/2,UC+W/2,VC-D/2,VC+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def massing(s):
    s.walls(U0,U1,V0,V1,0,7.9)                          # two-story wings+main
    s.walls(UC-7.5,UC+7.5,V0,V1,7.9,EAVE)               # raised main block/attic
    s.box(U0,U1,V0,V1,7.9,8.15,mat='roof')              # flat wing roofs
    s.box(UC-7.5,UC+7.5,V0,V1,EAVE,EAVE+0.3,mat='roof')
    s.box(U0,U1,V0,V1,0,0.8,mat='trim')
def openings(s):
    for h0,h1 in ((1.25,3.35),(4.85,6.95)):
        for t in (0.07,0.18,0.29,0.71,0.82,0.93): s.win(F,t,1.25,h0,h1)
        for seg in (Lf,Rt):
            for t in (0.28,0.5,0.72): s.win(seg,t,1.2,h0,h1)
        for t in (0.12,0.3,0.5,0.7,0.88): s.win(Bk,t,1.25,h0,h1)
    s.win(F,0.5,2.1,0.3,3.5,'door'); s.win(F,0.5,1.5,4.85,6.95)
    for t in (0.42,0.5,0.58): s.win(F,t,0.95,8.05,8.55)  # attic windows
def refine(s):
    # Doric pedimented portico, four columns (count inferred from type)
    s.box(UC-5.6,UC+5.6,V1,V1+3.4,0,0.75,mat='trim')
    for du in (-4.5,-1.5,1.5,4.5):
        s.column(UC+du,V1+2.85,0.75,7.55,0.36)
        s.box(UC+du-0.48,UC+du+0.48,V1+2.37,V1+3.33,7.35,7.7,mat='trim')
    s.box(UC-6.0,UC+6.0,V1-0.2,V1+3.55,7.7,8.25,mat='trim')
    s.roof_gable(UC-6.0,UC+6.0,V1-0.6,V1+3.55,8.25,9.75,axis='v',over=0.12,mat='trim',gable='trim')
    for z in (4.05,7.45): s.band(U0,U1,V0,V1,z,z+0.42,mat='trim',off=0.09)  # frieze bands
    s.steps(((U0,V1+3.4),(U1,V1+3.4)),0.5,w=4.2,top=0.75,n=4)
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 8.6m two stories+attic; total 11.2m nominal to attic roof; Overture height 3.21m rejected (merged footprint).",
 photo_credit="NPS PDFs not digitized; NC HPO/NARA text")
def main(): print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
