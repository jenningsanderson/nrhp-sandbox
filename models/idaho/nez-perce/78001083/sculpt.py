#!/usr/bin/env python3
"""First Christian Church (78001083), 7th Ave. and 7th St., Lewiston, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-5).
Neo-Classical Revival beige pressed brick church 82x82 ft (25x25 m), dome 28 ft (8.5 m) diameter, two similar facades on 7th Ave and 7th St, three bays, inset center bay four Ionic columns supporting pedimented gable, all facade openings round-arched stained glass, entry behind columns. Photo Seventh Avenue side from southeast: portico, dome with lantern, side windows two levels, chimneys.
MATCH: Chosen 21e87aa6 v4 (score 90, point-in-footprint); main square 26.5x26.5 m modeled (text 25 m, footprint incl portico/annex), west annex strip demoted. Rejected e4c881d8 neighbor and named Truth Baptist.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, model 26.5x26.5 m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001083"; NAME='First Christian Church'; GERS="21e87aa6-e5c9-4779-b5f3-3b1fd328de84"
ANG=0; EAVE=8.6; TOTAL=14.6; W=26.5; D=26.5
WALL=[0.8, 0.7, 0.55, 1]; ROOF=[0.45, 0.42, 0.38, 1]; ACCENT=[0.92, 0.9, 0.84, 1]; TEXTURE="brick"
ANCHOR=(-117.022687125,46.413815112500004)
FOOTPRINTS=[
 {'gersId': '21e87aa6-e5c9-4779-b5f3-3b1fd328de84', 'version': 4, 'outline': [[-117.0227645, 46.4136861], [-117.0224185, 46.413685], [-117.0224168, 46.4139235], [-117.0227601, 46.4139247], [-117.0227606, 46.4138536], [-117.0228062, 46.4138537], [-117.0228066, 46.4137972], [-117.0227637, 46.4137971], [-117.0227645, 46.4136861]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000a0c03bf974415dc0a72787aaf3344740d314014e6f415dc042ec4ca1f334474062b8df466f415dc0dfc5fb71fb344740d649c7e674415dc0d9c00c7cfb344740ca28e0e874415dc07baa9e27f934474059c922a875415dc00f6a7528f93447408248d0a975415dc09396804ef73447404dc2e0f574415dc0fed6a94df7344740a0c03bf974415dc0a72787aaf3344740",-117.022687125,46.413815112500004)
T,_th=uv_transform(ANG)
# model centre = footprint uv bbox centre + hand shift (inset for merged footprints)
_uv=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
OX=(max(p[0] for p in _uv)+min(p[0] for p in _uv))/2+(1.6)
OY=(max(p[1] for p in _uv)+min(p[1] for p in _uv))/2+(0)
U0,U1,V0,V1=OX-W/2,OX+W/2,OY-D/2,OY+D/2
CX,CY=OX,OY
S=((U0,V0),(U1,V0)); N=((U1,V1),(U0,V1)); E=((U1,V0),(U1,V1)); Wd=((U0,V1),(U0,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    def WIN(seg,ts,w,h0,h1,kind='rect'):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,10.6,inset=5.5,over=0.5)
    s.walls(U0-3.4,U0,CY-3.2,CY+3.2,0,5.2); s.roof_hip(U0-3.4,U0,CY-3.2,CY+3.2,5.2,6.8,inset=1.4,over=0.3)
    s.cyl(CX,CY,4.3,10.2,11.6,mat='accent',seg=16)
    WIN(S,[0.14,0.86],1.6,2.2,6.8,'arch'); s.win(S,0.5,2.2,0.4,4.6,'arch'); WIN(S,[0.36,0.64],1.3,2.6,6.4,'arch')
    WIN(E,[0.14,0.86],1.6,2.2,6.8,'arch'); s.win(E,0.5,2.2,0.4,4.6,'arch'); WIN(E,[0.36,0.64],1.3,2.6,6.4,'arch')
    WIN(N,[0.25,0.5,0.75],1.4,2.4,6.4,'arch'); WIN(Wd,[0.25,0.75],1.4,2.4,6.4,'arch')
    s.cone(CX,CY,4.5,11.6,TOTAL,mat='roof',seg=16); s.cyl(CX,CY,0.9,TOTAL-0.2,TOTAL+0.9,mat='accent',seg=10)
    for du in (-4.6,-1.6,1.6,4.6): s.column(CX+du,V0-1.8,0,7.4,0.34)
    s.box(CX-6.2,CX+6.2,V0-2.5,V0,7.4,8.1,mat='accent'); s.pyramid(CX,V0-1.25,6.2,1.25,8.1,9.5,mat='accent')
    for dv in (-4.6,-1.6,1.6,4.6): s.column(U1+1.8,CY+dv,0,7.4,0.34)
    s.box(U1,U1+2.5,CY-6.2,CY+6.2,7.4,8.1,mat='accent')
    s.band(U0,U1,V0,V1,8.2,8.6); s.chimney(U0+4,V1-4,9.5,12.2,0.9); s.chimney(U1-4,V0+5,9.5,12.0,0.9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 14.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
