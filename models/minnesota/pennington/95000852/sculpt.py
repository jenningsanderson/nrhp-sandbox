#!/usr/bin/env python3
"""Minneapolis St. Paul and Sault Ste. Marie Depot (95000852), Jct. of Third St. and Atlantic Ave., Thief River Falls.
Evidence: 1913-14 Soo Line depot, two-story Flemish brick 140x50ft overall, steep gambrel roofs copper panels vertical sides/green asphalt slopes, limestone string courses/sills/coping, diamond finials, south facade offset double doorway with porte-cochere on battered brick columns, 'Thief River Falls' limestone panel, four 3-over-1 second windows in gable, shed dormers, east facade two-story five-sided bay, six second + eight first 3-over-1 windows, large brackets, stepped-parapet one-story addition north end, single-story 25x80ft baggage/express wing parallel to tracks off north/east with low gable copper roof, chimney, paired windows/doors, north gable like south, west facade two gable ends. Section 7 + Photos viewed (south, west, east/track sides). Now City Hall.
MATCH: score 90.0 point-in-footprint, margin 85.1; footprint 771.4m2 named 'City Hall', complex L/merged outline (main block + east strip, later city-hall additions). Modelled historic main block + baggage wing within outline; identity confident, footprint complex/too-big. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 89.7deg, U (-23, 19), V (-2.5, 10.5) (m rel. anchor). No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="95000852"; NAME="Minneapolis St. Paul and Sault Ste. Marie Depot"; GERS="aa015045-9c6f-4795-b4d6-e2924c0d2136"
ANG=89.7; EAVE=7.4; TOTAL=10.6; U0,U1=(-23, 19); V0,V1=(-2.5, 10.5); W=U1-U0; D=V1-V0
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.36, 0.42, 0.38, 1]; ACCENT=[0.84, 0.8, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-96.17621097142857, 48.11940847142857)
FOOTPRINTS=[{'gersId': 'aa015045-9c6f-4795-b4d6-e2924c0d2136', 'version': 2, 'outline': [[-96.1761972, 48.1195948], [-96.1763147, 48.1195952], [-96.1763156, 48.1194743], [-96.1763521, 48.1194744], [-96.1763523, 48.1194513], [-96.1762484, 48.119451], [-96.1762499, 48.1192431], [-96.1761855, 48.1192428], [-96.1761859, 48.1191824], [-96.1761223, 48.1191822], [-96.1761219, 48.1192426], [-96.1760572, 48.1192424], [-96.176054, 48.1196708], [-96.1761966, 48.1196713], [-96.1761972, 48.1195948]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f00000065e99ed0460b58c0c662e5e14e0f4840769373bd480b58c0196140e54e0f484093f139c1480b58c0339b11ef4a0f48402e85515a490b58c0c85ae8ef4a0f4840c344285b490b58c07b7b212e4a0f48403b7e5ea7470b58c0bc3c9d2b4a0f4840171ba9ad470b58c007639f5b430f4840e2218c9f460b58c049241b59430f48400ba139a1460b58c020216f5e410f48402aa67796450b58c0f6a1c15c410f48400027ca94450b58c01fa56d57430f48406c0e6b85440b58c0f525c055430f48401e15ff77440b58c0a1246e5f510f4840a6aa1ace460b58c089e29f63510f484065e99ed0460b58c0c662e5e14e0f4840",-96.17621097142857,48.11940847142857)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # main block (u=north, v=west; south gable at U0, tracks/east at V0)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.45)  # gambrel approximated steep gable
    s.box(U0,U1,V0,V1,0,0.65,mat='trim')
    # baggage/express wing east-north, one story
    s.walls(5,29,-11.2,-3.4,0,3.9)
    s.roof_gable(5,29,-11.2,-3.4,3.9,5.6,axis='u',over=0.35)
    # Stage 2: openings/features
    # south gable (Lf): offset double door, 4 upper windows; north gable (Rt) similar
    s.win(Lf,0.58,2.0,0.2,3.3,'door'); s.win(Lf,0.30,1.05,0.2,3.0,'door')
    for t in (0.24,0.42,0.60,0.78):
        s.win(Lf,t,1.05,5.0,7.1); s.win(Rt,t,1.05,5.0,7.1)
    # east/track facade (Bk): 8 first + 6 second windows around center bay
    for t in (0.07,0.17,0.27,0.37,0.63,0.73,0.83,0.93): s.win(Bk,t,1.1,1.15,3.55)
    for t in (0.12,0.24,0.36,0.64,0.76,0.88): s.win(Bk,t,1.1,4.6,7.0)
    # west facade (F): windows under two gables + small center windows
    for t in (0.18,0.30,0.70,0.82): s.win(F,t,1.1,1.15,3.55); s.win(F,t,1.1,4.6,7.0)
    for t in (0.45,0.5,0.55): s.win(F,t,0.7,1.4,2.8)
    # baggage wing east/west paired windows + doors, north double door
    for t in (0.15,0.38,0.62,0.85):
        s.win(((5,-11.2),(29,-11.2)),t,1.35,1.05,3.15)
        s.win(((29,-3.4),(5,-3.4)),t,1.35,1.05,3.15)
    s.win(((29,-11.2),(29,-3.4)),0.5,1.9,0.2,3.2,'door')
    s.win(((29,-11.2),(29,-3.4)),0.16,1.05,0.9,3.3); s.win(((29,-11.2),(29,-3.4)),0.84,1.05,0.9,3.3)
    # Stage 3: materials/refinement
    # porte-cochere south on battered brick columns
    s.box(U0-4.6,U0,0.2,7.6,3.55,3.95,mat='roof')
    s.roof_gable(U0-4.6,U0,0.2,7.6,3.95,5.15,axis='u',over=0.25)
    for v in (0.9,6.9): s.box(U0-4.35,U0-3.55,v-0.4,v+0.4,0,3.55,mat='wall')
    s.box(U0-0.12,U0,1.6,6.2,4.05,4.75,mat='trim')  # 'Thief River Falls' panel south, lettering not modelled
    # east five-sided bay approximated projecting box + sign panel
    s.box(-3.6,3.6,V0-1.5,V0,0,7.0,mat='wall')
    s.box(-2.6,2.6,V0-1.62,V0-1.5,4.0,4.7,mat='trim')
    s.win((( -3.6,V0-1.5),(3.6,V0-1.5)),0.5,1.7,0.2,3.3,'door')
    # shed dormers east/west flanking bay, limestone bands, brackets, finials, chimney
    for u in (-13,13):
        s.box(u-3.2,u+3.2,V0-0.7,V0+1.6,7.15,8.75,mat='wall'); s.box(u-3.45,u+3.45,V0-0.95,V0+1.7,8.75,9.0,mat='roof')
        s.box(u-3.2,u+3.2,V1-1.6,V1+0.7,7.15,8.75,mat='wall'); s.box(u-3.45,u+3.45,V1-1.7,V1+0.95,8.75,9.0,mat='roof')
    s.band(U0,U1,V0,V1,3.72,3.98,mat='trim',off=0.07)
    s.band(U0,U1,V0,V1,6.95,7.4,mat='trim',off=0.1)
    s.brackets(Bk,6.95,n=16)
    for u in (U0+0.3,U1-0.3): s.column(u,4.0,TOTAL-0.2,TOTAL+0.85,0.14,mat='trim')
    s.chimney(17,-4.3,4.8,7.1,0.85,mat='wall')  # baggage wing chimney
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4/total 10.6m from two-story gambrel photo proportion; Overture height 7.57m approx eave.",photo_credit="NRHP nomination Text/Photos PDFs (see README evidence quality)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
