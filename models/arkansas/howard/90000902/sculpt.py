#!/usr/bin/env python3
"""Howard County Courthouse (90000902), Jct. of N. Main St. and Bishop St., Nashville.
Evidence: 1939 PWA Howard County Courthouse, Art Moderne: two-story load-bearing buff brick, H-shaped plan (taller central block, slightly lower front/east corner blocks, long rear/west office block projecting N+S), flat roofs behind brick parapet, black/green marble entrance surrounds, east front symmetrical monumental marble double-leaf entry+transom with integral flagpole, fixed windows in incised concrete panels, N/S elevations central marble entries flanked by bays (projecting bays 3 and 2 window bays), west rear two entrances + four central windows + flanking bays, 8-pane metal casements, geometric cornice band, single brick chimney at SW rear wall, concrete foundation. Section 7 read; B&W photo viewed.
MATCH: score 90.0 point-in-footprint, area 824.9 m2, margin 75.2; 13-point H outline matches nomination plan. Identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 33.4m at -1.8deg, v depth 32.3m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="90000902"; NAME="Howard County Courthouse"; GERS="7ddc5e26-0514-4878-a6d1-877486e197c8"
ANG=-1.8; EAVE=8.2; TOTAL=9.0; W=33.4; D=32.3
WALL=[0.82, 0.74, 0.6, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.12, 0.12, 0.13, 1]; TEXTURE="brick"
ANCHOR=(-93.84780337,33.94780243)
FOOTPRINTS=[{'gersId': '7ddc5e26-0514-4878-a6d1-877486e197c8', 'version': 2, 'outline': [[-93.8478666, 33.947938], [-93.8479611, 33.9479405], [-93.8479711, 33.9476778], [-93.8478991, 33.9476759], [-93.8478968, 33.9477377], [-93.8477323, 33.9477334], [-93.8477354, 33.9476516], [-93.8476108, 33.9476484], [-93.8475998, 33.94794], [-93.8477477, 33.9479438], [-93.8477506, 33.9478695], [-93.8478691, 33.9478726], [-93.8478666, 33.947938]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000ba974572437657c05d514a0856f94040ef31a2fe447657c0e606431d56f94040009d9328457657c0971293814df94040b43396fa437657c08bdaa2714df940408498f0f0437657c0d7570d784ff94040d310fa3e417657c0d729fb534ff9404056aafa4b417657c04400cba54cf94040216f5e413f7657c0a90df38a4cf9404027463b133f7657c0fe48111956f9404097b0917f417657c015b9f13856f94040858abb8b417657c01db0abc953f940407ef2c17c437657c022e3ace353f94040ba974572437657c05d514a0856f94040",-93.84780337,33.94780243)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
Nseg=((-W2,D2),(W2,D2)); Sseg=((W2,-D2),(-W2,-D2)); Wseg=((-W2,-D2),(-W2,D2)); Eseg=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    # H plan: central taller, east corner blocks lower, west rear office block
    s.walls(-8,12,-7.5,7.5,0,EAVE); s.box(-8,12,-7.5,7.5,EAVE,TOTAL,mat='roof')
    s.walls(8,W2,7.5,D2,0,7.4); s.box(8,W2,7.5,D2,7.4,8.1,mat='roof')
    s.walls(8,W2,-D2,-7.5,0,7.4); s.box(8,W2,-D2,-7.5,7.4,8.1,mat='roof')
    s.walls(-W2,-8,-D2,D2,0,7.4); s.box(-W2,-8,-D2,D2,7.4,8.1,mat='roof')
    # Stage 2
    for t in (0.3,0.42,0.58,0.7):
     s.win(Eseg,t,1.4,1.2,3.4); s.win(Eseg,t,1.4,4.6,7.2)
    s.win(Eseg,0.5,2.4,0.2,3.6,'door')
    for seg in (Nseg,Sseg):
     for t in (0.12,0.28,0.72,0.88): s.win(seg,t,1.3,1.2,3.4); s.win(seg,t,1.3,4.6,6.8)
     s.win(seg,0.5,2.0,0.2,3.4,'door')
    for t in (0.35,0.45,0.55,0.65): s.win(Wseg,t,1.3,1.2,3.4); s.win(Wseg,t,1.3,4.6,6.8)
    for t in (0.22,0.78): s.win(Wseg,t,1.8,0.2,3.4,'door')
    # Stage 3
    s.box(W2,W2+0.35,-2.2,2.2,0,4.6,mat='accent')  # black marble east entry surround
    s.box(-2.2,2.2,D2,D2+0.3,0,4.2,mat='accent'); s.box(-2.2,2.2,-D2-0.3,-D2,0,4.2,mat='accent')
    s.column(W2+0.2,0,4.6,11.5,0.05,mat='accent')  # integral flagpole
    s.band(-8,12,-7.5,7.5,7.7,8.2,mat='trim',off=0.07)
    s.chimney(-W2+0.4,-D2+2.5,6.5,9.3,0.9)
    s.steps(Eseg,0.5,w=3.4,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 9.0m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Text PDF photo pages (Photos PDF placeholder)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
