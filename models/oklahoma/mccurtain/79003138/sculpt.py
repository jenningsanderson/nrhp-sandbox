#!/usr/bin/env python3
"""Spaulding-Olive House (79003138), 601 Adams, SE, Idabel.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok4-1. 1910 Spaulding-Olive 'Magnolia', white frame two-story 50x30 ft colonial shell, classic portico on four massive Doric columns topped by balustrade, three plain dormers, rear balcony, servants quarters/guest house separate. Photo WSW viewed.
MATCH: chosen south candidate 21.5m score18.5 area242m2 22.9x10.6 E-W; north candidate 23.3m rejected across Adams St (Barnes house likewise south of Adams point) and N-S orientation; identity_held, margin small. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 19.0m at 0deg, v depth 10.6m, front facade at +v, centre offset (0,0)m from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79003138"; NAME="Spaulding-Olive House"; GERS="36ad1959-86d4-4298-bdfc-90d49ae2f112"
ANG=0; EAVE=6.8; TOTAL=9.4; W=19.0; D=10.6; OU=0; OV=0
WALL=[0.94, 0.93, 0.9, 1]; ROOF=[0.36, 0.35, 0.34, 1]; ACCENT=[0.85, 0.83, 0.78, 1]; TEXTURE="clapboard"
ANCHOR=(-94.81943035,33.89397013)
FOOTPRINTS=[{'gersId': '36ad1959-86d4-4298-bdfc-90d49ae2f112', 'version': 4, 'outline': [[-94.819308, 33.8940209], [-94.819556, 33.894015], [-94.8195527, 33.8939194], [-94.8193047, 33.8939252], [-94.819308, 33.8940209]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007a56d28a6fb457c062b8df466ff24040664f029b73b457c0159161156ff240404ef62a8d73b457c046216ef36bf2404062fdfa7c6fb457c0fe8815246cf240407a56d28a6fb457c062b8df466ff24040",-94.81943035,33.89397013)
T,_th=uv_transform(ANG)
U0=OU-W/2; U1=OU+W/2; V0=OV-D/2; V1=OV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0+1.5,U1-1.5,V0,V1-2.6,0,EAVE); s.roof_gable(U0+1.5,U1-1.5,V0,V1-2.6,EAVE,TOTAL,axis='u',over=0.4)
    # Stage 2: openings/features
    s.win(F,.5,1.5,0.3,3.0,'door')
    for t in (.18,.34,.66,.82): s.win(F,t,1.1,1.1,3.1); s.win(F,t,1.1,4.1,6.2)
    for t in (.3,.7):
     s.win(Lf,t,1.25,1.0,3.3); s.win(Lf,t,1.25,4.0,6.4); s.win(Rt,t,1.25,1.0,3.3); s.win(Rt,t,1.25,4.0,6.4)
    # Stage 3: materials/refinement
    s.box(U0+2.0,U1-2.0,V1-2.6,V1+0.55,6.5,7.0,mat='trim')
    for i in range(4): s.column(U0+3.2+i*(W-6.4)/3,V1+0.05,0.3,6.6,0.36)
    s.rail(((U0+2.4,V1+0.2),(U1-2.4,V1+0.2)),6.85,7.65,n=15)
    for u in (OU-5,OU,OU+5): s.dormer(u,V1-3.4,'S',7.35,w=1.1,h=1.25,depth=1.2)
    s.steps(F,.5,w=3.0,top=0.4,n=2)
    # Stage 5 fix: massive Doric portico columns/entablature (above),
    # pediment cap, balustrade, rear balcony, portico floor.
    s.box(U0+2.6,U1-2.6,V1-2.6,V1+0.55,0.0,0.35,mat='trim')
    s.pyramid(OU,V1-1.0,(W-4.4)/2,1.75,7.0,7.85,mat='trim')
    s.rail(((U0+2.3,V1+0.42),(U1-2.3,V1+0.42)),7.0,7.8,n=17)
    s.box(OU-3.6,OU+3.6,V0-1.15,V0,3.35,3.58,mat='roof')
    s.rail(((OU-3.6,V0-1.05),(OU+3.6,V0-1.05)),3.58,4.45,n=13)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.4m from nomination dimensions + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
