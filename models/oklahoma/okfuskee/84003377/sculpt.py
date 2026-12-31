#!/usr/bin/env python3
"""Okfuskee County Courthouse (84003377), 209 North 3rd St., Okemah.
Evidence: Section 7 + photo viewed (SE corner, 1983): 1926 large approx-square faced-stone courthouse, stair-stepped 'wedding cake' three layered portions, fluted pilasters with Doric capitals between 1st/2nd floor bays, dentil/modillion cornice above 2nd floor, arched clerestory windows E/W upper, garlands/roping, attic balustraded parapet with trio of stone urns at each corner, recessed centered entrances each side framed by pilasters/frieze.
MATCH: named candidate score 56.2 dist 8.8m name-sim 1.00, margin 21.9 over 52.8m2 neighbour (rejected: too small); 28.4x21.7m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, u -11.4..17.1m, v -8.7..13.1m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003377"; NAME='Okfuskee County Courthouse'; GERS="d30844c4-3d22-4183-a1a5-bc9be02fdd8d"
ANG=0; EAVE=8.2; TOTAL=13.4
U0=-11.40; U1=17.07; V0=-8.71; V1=13.06
WALL=[0.85, 0.8, 0.7, 1]; ROOF=[0.5, 0.48, 0.45, 1]; ACCENT=[0.22, 0.24, 0.27, 1]; TEXTURE="ashlar"
ANCHOR=(-96.30393510,35.43314822)
FOOTPRINTS=[{'gersId': 'd30844c4-3d22-4183-a1a5-bc9be02fdd8d', 'version': 4, 'outline': [[-96.3040602, 35.4330694], [-96.3037469, 35.43307], [-96.3037474, 35.4332664], [-96.3040608, 35.4332659], [-96.3040602, 35.4330694]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f9c0e9b8751358c0fdf26ed16eb74140ba70d696701358c07a7077d66eb74140af4fef98701358c0533afd4575b74140b8ff6dbb751358c06b7ccb4175b74140f9c0e9b8751358c0fdf26ed16eb74140",-96.30393510,35.43314822)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.walls(U0+2.2,U1-2.2,V0+2.2,V1-2.2,EAVE,11.0); s.box(U0+2.2,U1-2.2,V0+2.2,V1-2.2,10.85,11.0,mat='roof')
    s.walls(U0+4.4,U1-4.4,V0+4.4,V1-4.4,11.0,12.9); s.box(U0+4.4,U1-4.4,V0+4.4,V1-4.4,12.75,12.9,mat='roof')
    for seg,n in ((F,5),(Bk,5),(Lf,4),(Rt,4)):
        for i in range(n):
            t=(i+0.5)/n
            if abs(t-0.5)<0.01: s.win(seg,t,1.8,0.15,3.2,'door')
            else: s.win(seg,t,1.4,1.0,3.4)
            s.win(seg,t,1.4,4.6,7.4)
    for t in (0.2,0.4,0.6,0.8): s.win(((U0+2.2,V1-2.2),(U1-2.2,V1-2.2)),t,1.2,8.7,10.6,'arch'); s.win(((U1-2.2,V0+2.2),(U1-2.2,V1-2.2)),t,1.2,8.7,10.6,'arch'); s.win(((U0+2.2,V1-2.2),(U0+2.2,V0+2.2)),t,1.2,8.7,10.6,'arch')
    for t in (0.25,0.5,0.75): s.win(((U0+4.4,V1-4.4),(U1-4.4,V1-4.4)),t,0.8,11.5,12.4)
    s.band(U0,U1,V0,V1,7.75,8.2,mat='trim',off=0.14)  # dentil/modillion cornice
    s.band(U0,U1,V0,V1,3.95,4.15,mat='wall',off=0.05)
    for u in [U0+2.8+i*4.6 for i in range(6)]: s.box(u-0.28,u+0.28,V1-0.05,V1+0.18,0,7.75,mat='trim'); s.box(u-0.28,u+0.28,V0-0.18,V0+0.05,0,7.75,mat='trim')
    for u,v in ((U0+4.4,V0+4.4),(U1-4.4,V0+4.4),(U0+4.4,V1-4.4),(U1-4.4,V1-4.4)):
        for du,dv in ((0,0),(0.75,0),(0,0.75)): s.cyl(u+du*(1 if u<U1-5 else -1),v+dv*(1 if v<V1-5 else -1),0.24,12.9,13.4,mat='trim')
    s.rail(((U0+4.4,V1-4.4),(U1-4.4,V1-4.4)),12.9,13.25,n=14); s.rail(((U0+4.4,V0+4.4),(U1-4.4,V0+4.4)),12.9,13.25,n=14)
    #STAGE5 fix: Doric pilasters, garlands, arched clerestory all sides
    for u in [U0+2.8+i*4.6 for i in range(6)]:
        for vv in (V1,V0):
            s.box(u-0.45,u+0.45,vv-0.05 if vv==V1 else vv-0.38,vv+0.38 if vv==V1 else vv+0.05,0,7.75,mat='trim')
            s.box(u-0.62,u+0.62,vv-0.05 if vv==V1 else vv-0.48,vv+0.48 if vv==V1 else vv+0.05,7.15,7.75,mat='trim')  # Doric capital
    for i in range(5):  # garland swags between pilasters, front
        u=U0+5.1+i*4.6; s.win(((u-1.1,V1+0.3),(u+1.1,V1+0.3)),0.5,1.7,6.55,7.25,'disc')
    for t in (0.2,0.4,0.6,0.8): s.win(((U1-2.2,V0+2.2),(U0+2.2,V0+2.2)),t,1.35,8.6,10.7,'arch')  # south clerestory, was missing
    for i in range(18):  # dentils under main cornice, front
        u=U0+0.8+i*(U1-U0-1.6)/17; s.box(u-0.2,u+0.2,V1,V1+0.34,7.45,7.8,mat='trim')

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 13.4m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok2-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
