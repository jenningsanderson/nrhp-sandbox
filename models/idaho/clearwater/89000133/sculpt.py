#!/usr/bin/env python3
"""US Post Office--Orofino Main (89000133), 320 Michigan Ave., Orofino, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche1-4).
1940 Starved Classicism combined post office/federal building, three stories on raised basement, flat six-bay front facade facing south on Michigan Ave, entry near west corner, projecting belt course atop first story, plain frieze and slightly projecting molded cornice, recessed upper window bays spanning second/third stories, reinforced concrete clad cream terra-cotta panels, polished red granite entry frame/stairs/lamp standards on square buttresses, cast-stone panels beneath upper windows, flat built-up tar roof, eight granite steps, double doors with single-light transom, rooftop penthouse visible in photo. Photo 1 viewed (six-bay front right, three-bay side left, penthouse).
MATCH: Chosen b7f716ac point-in-footprint (true dist 0.0m recomputed), area 371.1m2, rotated ~23deg to Michigan Ave grid; Pizza Factory/Ponderosa candidates 26-34m south/west rejected (named other businesses). Original score/distM not trusted (offset bug).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 23deg from east,
v 90deg CCW; X(f)/Y(f) are fractions across footprint u/v bounds (rooted in outline).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="89000133"; NAME="US Post Office--Orofino Main"; GERS="b7f716ac-ee29-4057-83f7-6bb692c15dcf"
ANG=23; EAVE=11.6; TOTAL=14.2
WALL=[0.88, 0.82, 0.7, 1]; ROOF=[0.4, 0.38, 0.35, 1]; ACCENT=[0.45, 0.22, 0.16, 1]; TEXTURE="ashlar"
ANCHOR=(-116.2525763,46.4804161)
FOOTPRINTS=[
 {'gersId': 'b7f716ac-ee29-4057-83f7-6bb692c15dcf', 'version': 2, 'outline': [[-116.2526793, 46.4804412], [-116.252793, 46.4804074], [-116.2527115, 46.4802754], [-116.252356, 46.4803803], [-116.2524419, 46.4805184], [-116.2525148, 46.4804969], [-116.2524728, 46.4804294], [-116.2526411, 46.4803798], [-116.2526793, 46.4804412]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000001378cce52b105dc054d3e4187f3d474018eab0c22d105dc0d1e05bfd7d3d4740aef4da6c2c105dc0620910aa793d4740c3bcc79926105dc04312071a7d3d4740f728120228105dc029907ea0813d474062f0d53329105dc029aa23ec803d47404bc8ac8328105dc0b984e8b57e3d4740088893452b105dc05b54d5157d3d47401378cce52b105dc054d3e4187f3d4740",-116.2525763,46.4804161)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
_UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0,U1=min(p[0] for p in _UV),max(p[0] for p in _UV)
V0,V1=min(p[1] for p in _UV),max(p[1] for p in _UV)
W,D=U1-U0,V1-V0
def X(f): return U0+f*W
def Y(f): return V0+f*D
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(X(0),X(1),Y(0),Y(1),0,EAVE)
    s.box(X(-.01),X(1.01),Y(-.015),Y(1.015),EAVE,EAVE+0.4,mat='trim')
    s.walls(X(.08),X(.42),Y(.45),Y(.92),EAVE,14.0)
    s.box(X(.06),X(.44),Y(.43),Y(.94),14.0,TOTAL,mat='trim')
    # Stage 2: openings / identity
    s.win(((X(0),Y(0)),(X(1),Y(0))),.10,1.9,1.5,4.3,'door')
    for t in (.26,.42,.58,.74,.90):
        s.win(((X(0),Y(0)),(X(1),Y(0))),t,1.25,1.8,4.4)
    for t in (.10,.26,.42,.58,.74,.90):
        s.win(((X(0),Y(0)),(X(1),Y(0))),t,1.2,5.6,8.2)
        s.win(((X(0),Y(0)),(X(1),Y(0))),t,1.2,8.7,11.1)
        s.win(((X(0),Y(1)),(X(1),Y(1))),t,1.15,5.6,8.2)
        s.win(((X(0),Y(1)),(X(1),Y(1))),t,1.15,8.7,11.1)
    for t in (.22,.5,.78):
        s.win(((X(0),Y(0)),(X(0),Y(1))),t,1.15,1.8,4.4)
        s.win(((X(0),Y(0)),(X(0),Y(1))),t,1.15,5.6,8.2)
        s.win(((X(0),Y(0)),(X(0),Y(1))),t,1.15,8.7,11.1)
        s.win(((X(1),Y(0)),(X(1),Y(1))),t,1.15,5.6,8.2)
        s.win(((X(1),Y(0)),(X(1),Y(1))),t,1.15,8.7,11.1)
    s.win(((X(.08),Y(.45)),(X(.42),Y(.45))),.5,.9,12.4,13.6)
    # Stage 3: materials refinement / features (candidate)
    s.band(X(0),X(1),Y(0),Y(1),4.85,5.25,mat='trim',off=0.10)
    s.band(X(0),X(1),Y(0),Y(1),0,1.45,mat='accent',off=0.06)
    s.steps(((X(0),Y(0)),(X(1),Y(0))),.10,w=3.4,top=1.5,n=8)
    s.column(X(.035),Y(-.02),1.5,3.1,0.17,mat='accent')
    s.column(X(.165),Y(-.02),1.5,3.1,0.17,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.6m/total 14.2m from nomination form, stated dimensions and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
