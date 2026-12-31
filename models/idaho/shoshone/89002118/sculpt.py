#!/usr/bin/env python3
"""US Post Office--Kellogg Main (89002118), 302 S. Division, Kellogg, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-5).
Classical Revival one-story red brick post office on concrete basement platform, flat tar roof, terra cotta sills/lintels/coping. East front symmetrical: centered entry, two window bays each side, fixed 20-light windows (orig 8/12 sash), fluted pilasters/entablature, 5 concrete steps granite landing, lanterns. North facade four bays; square brick chimney rear; loading platform south rear lower. Photos from NE/east/SE.
MATCH: Chosen ce5049bf v2 (score 40.0, dist 0.0 m, 18.3x18.6 m) top with margin; rejected 7024ed47 oversize block west and small south blocks.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, model 18.3x18.6 m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="89002118"; NAME='US Post Office--Kellogg Main'; GERS="ce5049bf-b7e8-43fa-b9a9-4b3a76fa0caf"
ANG=0; EAVE=5.0; TOTAL=5.6; W=18.3; D=18.6
WALL=[0.55, 0.28, 0.2, 1]; ROOF=[0.35, 0.33, 0.3, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="brick"
ANCHOR=(-116.12171004999999,47.534520900000004)
FOOTPRINTS=[
 {'gersId': 'ce5049bf-b7e8-43fa-b9a9-4b3a76fa0caf', 'version': 2, 'outline': [[-116.1215884, 47.534605], [-116.1218317, 47.534605], [-116.1218317, 47.5344368], [-116.1215884, 47.5344368], [-116.1215884, 47.534605]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ab64b61ac8075dc098a3c7ef6dc447406ec72f17cc075dc098a3c7ef6dc447406ec72f17cc075dc0b3e3d06c68c44740ab64b61ac8075dc0b3e3d06c68c44740ab64b61ac8075dc098a3c7ef6dc44740",-116.12171004999999,47.534520900000004)
T,_th=uv_transform(ANG)
# model centre = footprint uv bbox centre + hand shift (inset for merged footprints)
_uv=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
OX=(max(p[0] for p in _uv)+min(p[0] for p in _uv))/2+(0)
OY=(max(p[1] for p in _uv)+min(p[1] for p in _uv))/2+(0)
U0,U1,V0,V1=OX-W/2,OX+W/2,OY-D/2,OY+D/2
CX,CY=OX,OY
S=((U0,V0),(U1,V0)); N=((U1,V1),(U0,V1)); E=((U1,V0),(U1,V1)); Wd=((U0,V1),(U0,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    def WIN(seg,ts,w,h0,h1,kind='rect'):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.25,U1+0.25,V0-0.25,V1+0.25,EAVE,EAVE+0.55,mat='accent')
    s.walls(U0+3,U1-3,V0-2.2,V0,0,3.4)
    s.win(E,0.5,1.9,0.9,3.8,'door'); WIN(E,[0.14,0.32,0.68,0.86],1.7,1.5,4.1)
    WIN(N,[0.16,0.38,0.62,0.84],1.7,1.5,4.1)
    WIN(S,[0.25,0.75],1.4,1.5,3.9); s.win(Wd,0.5,1.4,1.5,3.9)
    s.steps(E,0.5,w=3.2,top=0.9,n=5)
    s.band(U0,U1,V0,V1,4.55,4.8); s.chimney(U0+4,V0+4,5.0,7.6,1.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.0m/total 5.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
