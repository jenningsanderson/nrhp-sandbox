#!/usr/bin/env python3
"""Duncan Public Library (99001427), 301 N. 8th St., Duncan.
Evidence read/viewed: NPS nomination Text Section 7/description + Photos PDF (cache-ok3-2). 1939 WPA Duncan Public Library, single-story L-plan buff brick Colonial Revival, side-gabled asphalt roof cornice returns, centered 13-ft pedimented east portico cameo tympanum, four round + two square Corinthian columns, wrought-iron balustrade, red brick steps, eight-panel door sidelights tripartite transom, east seven bays six 9/9 windows, south/north gable round-arch 9/9 sunburst + octagonal window + triangular vent. Photo viewed: buff brick gable end, regular 9/9 windows.
MATCH: Score 90.0 point-in-footprint area 354 m2 bbox 22.5x20.2 m L-plan; identity confident.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 83.7deg, u -10.8..11.7 m, v -12.0..8.2 m; F=+v Bk=-v Lf=-u Rt=+u.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="99001427"; NAME="Duncan Public Library"; GERS="127fde7b-abb1-4bff-930c-28ae23d2f94a"
ANG=83.73; EAVE=4.1; TOTAL=7.0; W=22.5; D=20.2
U0=-10.83; U1=11.69; V0=-11.97; V1=8.18
WALL=[0.76, 0.64, 0.5, 1]; ROOF=[0.34, 0.32, 0.31, 1]; ACCENT=[0.92, 0.9, 0.84, 1]; TEXTURE="brick"
ANCHOR=(-97.95663815,34.50541999)
FOOTPRINTS=[
 {'gersId': '127fde7b-abb1-4bff-930c-28ae23d2f94a', 'version': 4, 'outline': [[-97.9567397, 34.5053307], [-97.9565213, 34.505311], [-97.9564945, 34.5055133], [-97.9566244, 34.5055249], [-97.9566371, 34.5054288], [-97.9566779, 34.5054325], [-97.9566813, 34.5054072], [-97.956729, 34.5054115], [-97.9567397, 34.5053307]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000003b9226393b7d58c0181527adae4041405b5b1da5377d58c08fa7e507ae4041407313b534377d58c0b598e9a8b44041408f238c55397d58c02668380ab5404140faa8d08a397d58c06f3a13e4b14041409553f1353a7d58c0f2ea1c03b2404140770c34443a7d58c0db94e12eb1404140a088450c3b7d58c0dbc2f352b14041403b9226393b7d58c0181527adae404140",-97.95663815,34.50541999)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    # Stage 5 fix: east seven-bay facade + door on the main east wall (was
    # floating at the footprint edge), pedimented portico assembled in front
    # of it with 4 round + 2 square columns, balustrade, cameo disc on the
    # pediment face, gable-end arch/disc windows on their wall planes.
    s=UVSculptor(PTS,T,_th)
    C=V0+5.5
    E=((U1,C),(U0,C)); F1=((U0,V1),(U1,V1))
    Lf1=((U0,V1),(U0,C)); Rt1=((U1,C),(U1,V1))
    s.walls(U0,U1,C,V1,0,4.1)
    s.roof_gable(U0,U1,C,V1,4.1,7.0,axis='u',over=0.4)
    s.walls(U0,U0+9,V0,C,0,3.9)                               # L-plan wing
    s.roof_gable(U0,U0+9,V0,C,3.9,6.2,axis='u',over=0.35)
    for t in (0.08,0.22,0.36,0.64,0.78,0.92): s.win(E,t,1.05,1.15,3.25)  # six 9/9
    s.win(E,0.5,1.45,0.35,3.15,'door')                        # centre bay door
    s.win(E,0.44,0.38,1.0,3.15); s.win(E,0.56,0.38,1.0,3.15)  # sidelights
    for t in (0.16,0.38,0.62,0.84): s.win(F1,t,1.05,1.15,3.25)
    for seg in (Lf1,Rt1):                                     # gable ends
        s.win(seg,0.5,1.15,1.0,3.35,'arch')
        s.win(seg,0.18,1.0,1.15,3.25); s.win(seg,0.82,1.0,1.15,3.25)
        s.win(seg,0.5,0.62,4.35,5.15,'disc')                  # octagonal window
    # 13-ft pedimented portico projecting east from the facade
    s.box(-2.05,2.05,C-2.4,C,0,0.35,mat='trim')               # portico deck
    s.box(-2.2,2.2,C-2.55,C,3.55,3.85,mat='trim')             # entablature
    s.roof_gable(-2.05,2.05,C-2.4,C,3.85,5.05,axis='v',over=0.18)
    for u in (-1.35,-0.45,0.45,1.35): s.column(u,C-2.15,0.35,3.55,0.17)
    for u in (-1.95,1.95): s.box(u-0.17,u+0.17,C-2.32,C-1.98,0.35,3.55,mat='trim')
    s.rail(((-1.95,C-2.15),(1.95,C-2.15)),0.4,1.15,n=13)      # wrought-iron balustrade
    P1=((1.0,C-2.62),(-1.0,C-2.62))
    s.win(P1,0.5,0.8,4.05,4.8,'disc')                         # cameo tympanum
    s.band(U0,U1,C,V1,3.8,4.1,mat='trim',off=0.09)            # cornice + returns
    s.band(U0,U1,C,V1,0,0.5,mat='trim',off=0.07)
    s.steps(P1,0.5,w=2.8,top=0.35,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.1m/total 7.0m from nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
