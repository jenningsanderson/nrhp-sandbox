#!/usr/bin/env python3
"""Joy Farm (71000048), Salter Hill Rd., Silver Lake.
Evidence read/viewed: NPS nomination Text Section 7 + Photos PDF (cache-carroll-1). 1.5-story white clapboard main house, 2 interior chimneys, modified gable roof flattened at ridge to railed deck; east front 4 bays each gabled dormer, northern bay recessed as wing, center door under flat-roof porch on 2 square posts, dormer door to balcony, stair to deck; north screen porch, south 2+4 windows, west gentler roof slope, projecting 2nd floor, full screen porch. Barn north and octagonal shingled tower east are separate contributing structures, not modelled in main footprint. Photos: east front with dormers/deck/barn, tower.
MATCH: Chosen d7198957 v1 score30.0 dist148.5m area307.3 named 'E. E. Cummings House' with polygon-overlap 1.00; NRHP point is farm-complex centroid far north, so distance is not identity evidence. Rejected c5dc8fed 254.4m2 rectangle north of house as barn (text/photo: barn near north end). Name+polygon convergence = confident despite score<34. Anchor = footprint ring vertex-mean, never NRHP point [-71.18447153416078, 43.917714417725925].
Frame: u at -90deg, U -10.02..15.26, V -7.98..6.1499999999999995 rooted in Overture footprint extents.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="71000048"; NAME='Joy Farm'; GERS="d7198957-278f-4a33-b83c-e363dbd60f03"
ANG=-90; EAVE=3.45; TOTAL=7.2  # stage6 raised eave/ridge (was long+low)
U0=-10.02; U1=15.26; V0=-7.98; V1=6.1499999999999995
WALL=[0.95, 0.94, 0.9, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.25, 0.25, 0.25, 1]; TEXTURE="clapboard"
ANCHOR=(-71.18490291666667, 43.91631258333334)
FOOTPRINTS=[
 {'gersId': 'd7198957-278f-4a33-b83c-e363dbd60f03', 'version': 1, 'outline': [[-71.1849849, 43.9161732], [-71.1848244, 43.9161803], [-71.1848399, 43.91636], [-71.18488, 43.9163582], [-71.184884, 43.9164046], [-71.1850043, 43.9163992], [-71.1849849, 43.9161732]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000003ff0e7cad6cb51c060bcd52945f545402e60b829d4cb51c0a7de646545f54540bd5fbb6ad4cb51c068aed3484bf54540cf6bec12d5cb51c0f135ba394bf545406f63b323d5cb51c0b573f5be4cf54540a487461cd7cb51c0500aa9914cf545403ff0e7cad6cb51c060bcd52945f54540",-71.18490291666667,43.91631258333334)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))

def build():
    s=UVSculptor(PTS,T,_th)
    # stage5: main block shortened (19.3m, was 22.3m overlong) and roof raised;
    # facades are the actual wall planes (windows no longer float on footprint edge)
    A0,A1,VW,VE=U0+3.5,U1-2.5,V0+1.5,V1-1.0   # u ends, west/east wall v
    s.walls(A0,A1,VW,VE,0,EAVE)
    s.walls(U1-6.5,A1,V0+0.5,V1-2.5,0,3.0)  # recessed northern wing bay
    # asymmetric roof: steep east slope, gentler/longer west slope, flattened ridge deck
    RIDGE_V,RIDGE_H=-0.2,7.2
    s.B.g.quad('roof',P(s.T(A0-0.35,VE+0.35),EAVE),P(s.T(A1+0.35,VE+0.35),EAVE),
               P(s.T(A1+0.35,RIDGE_V),RIDGE_H),P(s.T(A0-0.35,RIDGE_V),RIDGE_H))
    s.B.g.quad('roof',P(s.T(A1+0.35,VW-0.9),3.55),P(s.T(A0-0.35,VW-0.9),3.55),
               P(s.T(A0-0.35,RIDGE_V),RIDGE_H),P(s.T(A1+0.35,RIDGE_V),RIDGE_H))
    for u in (A0,A1):
        s.B.g.triangle('wall',P(s.T(u,VW),EAVE),P(s.T(u,VE),EAVE),P(s.T(u,RIDGE_V),RIDGE_H))
    s.box(A0+3.0,A1-3.0,RIDGE_V-1.15,RIDGE_V+1.15,RIDGE_H-0.28,RIDGE_H,mat='trim')  # ridge deck
    s.rail(((A0+3.0,RIDGE_V+1.1),(A1-3.0,RIDGE_V+1.1)),RIDGE_H,RIDGE_H+0.75,n=12)
    s.rail(((A0+3.0,RIDGE_V-1.1),(A1-3.0,RIDGE_V-1.1)),RIDGE_H,RIDGE_H+0.75,n=12)
    # projecting second floor on west (jetty over the west screen porch)
    s.box(A0,A1,VW-0.55,VW+0.05,2.95,4.35,mat='wall')
    s.brackets(((A0+0.3,VW-0.6),(A1-0.3,VW-0.6)),2.95,n=14)
    for t in (0.16,0.36,0.56,0.76,0.92):
        s.win(((A1,VW-0.58),(A0,VW-0.58)),t,0.85,3.25,4.15)  # regular upper west sash in jetty
    # west full screen porch: shed roof, regular columns, dark screen panels between
    s.roof_shed_v(A0,A1,V0+0.15,VW-0.4,2.62,2.95,over=0.12)
    for i in range(7):
        u=A0+0.4+i*(A1-A0-0.8)/6; s.column(u,V0+0.45,0,2.62,0.09)
    for i in range(6):
        a=A0+0.85+i*(A1-A0-1.1)/6; b=a+(A1-A0-1.1)/6-0.95
        s.seg((b,V0+0.45),(a,V0+0.45),0.5,2.35,mat='accent')  # screen panel, open gaps between bays
    # north screen porch at the U1 end
    s.box(A1,A1+1.9,VW+0.4,VE-0.4,2.62,2.86,mat='roof')
    for v in (VW+0.6,-0.7,VE-0.6): s.column(A1+1.65,v,0,2.62,0.09)
    for v0,v1 in ((VW+0.9,-2.2),(-1.4,1.6),(2.4,VE-0.9)):  # north screen panels with open gaps
        s.seg((A1+1.65,v1),(A1+1.65,v0),0.5,2.35,mat='accent')
    s.seg((A1,VE-0.45),(A1+1.65,VE-0.45),0.5,2.35,mat='accent')
    F=((A0,VE),(A1,VE)); Bk=((A1,VW),(A0,VW)); Lf=((A0,VW),(A0,VE)); Rt=((A1,VE),(A1,VW))
    for u in (-4.5,0.0,4.5,9.0):  # stage6 dormers project to eave line, larger
        s.dormer(u,VE+0.3,'N',3.1,w=1.9,h=2.0,depth=2.2)
        s.box(u-1.05,u+1.05,VE+0.16,VE+0.44,2.95,3.14,mat='trim')  # dormer sill/fascia
    s.win(F,0.27,1.1,0.2,2.5,'door')  # center door under entry porch/balcony
    for t in (0.105,0.571,0.805): s.win(F,t,0.95,0.9,2.4)  # stage6 ground sash aligned under dormers (4th bay = center door)
    for t in (0.22,0.5,0.78): s.win(Bk,t,0.9,0.9,2.4)  # west ground sash behind screen porch
    for t in (0.3,0.65): s.win(Lf,t,0.9,0.9,2.4); s.win(Rt,t,0.9,0.9,2.4)
    s.box(-3.4,0.8,VE,VE+1.85,2.65,2.88,mat='trim')  # stage6 wider entry flat roof/balcony
    s.column(-3.2,VE+1.65,0,2.65,0.1); s.column(0.6,VE+1.65,0,2.65,0.1)
    s.rail(((-3.4,VE+1.8),(0.8,VE+1.8)),2.88,3.8,n=8)
    s.rail(((-3.35,VE+1.8),(-3.35,VE+0.1)),2.88,3.8,n=4)  # balcony side rails
    s.rail(((0.75,VE+0.1),(0.75,VE+1.8)),2.88,3.8,n=4)
    s.brackets(((-3.2,VE+1.7),(0.6,VE+1.7)),2.65,n=6)
    for u in (A0,A1): s.box(u-0.14,u+0.14,VE-0.05,VE+0.14,0,EAVE,mat='trim')  # east cornerboards
    s.seg((A0,VE+0.36),(A1,VE+0.36),EAVE-0.22,EAVE+0.02,mat='trim',off=0.02)  # east eave fascia
    s.chimney(-4,RIDGE_V,5.9,7.85,0.8,mat='accent'); s.chimney(6,RIDGE_V,5.9,7.85,0.8,mat='accent')
    s.band(A0,A1,VW,VE,0,0.45,mat='accent',off=0.05)
    s.steps(F,0.27,w=1.8,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.45m/total 7.2m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
