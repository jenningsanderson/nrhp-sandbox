#!/usr/bin/env python3
"""First Presbyterian Church (80001332), Locust and 1st St., E., Lapwai, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-5).
1909 one-and-a-half-story frame church lap siding + board-and-batten wainscot band, shingled roof, faces south, L-plan: nave block right front gable uneven sides, smaller gabled ell left projecting west set back, square outset tower at front intersection open balustraded belfry pyramidal roof containing entrance, rear one-story shed section + chimney, outset entry porch gable roof, overhanging eaves flared tower cornice, round window + triple windows nave front, pointed-arch gable window group side. Photos from south/southwest.
MATCH: Chosen b534dc52 v5 (score 90, point-in-footprint, 13.6x25.3 m rect incl rear addition); L massing inset within footprint, rear addition demoted. Rejected neighbor blocks.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, model 13.6x25.3 m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80001332"; NAME='First Presbyterian Church'; GERS="b534dc52-da30-475e-b84b-69ff6c5e0613"
ANG=0; EAVE=4.6; TOTAL=8.8; W=13.6; D=25.3
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.6, 0.5, 0.4, 1]; TEXTURE="wood"
ANCHOR=(-116.80345285,46.40348625)
FOOTPRINTS=[
 {'gersId': 'b534dc52-da30-475e-b84b-69ff6c5e0613', 'version': 5, 'outline': [[-116.8033643, 46.403373], [-116.803367, 46.4036005], [-116.8035414, 46.4035995], [-116.8035387, 46.403372], [-116.8033643, 46.403373]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000088d118526a335dc0728bf9b9a1334740e1eb6b5d6a335dc01b13622ea9334740da7ee8386d335dc04a97fe25a93347408164952d6d335dc0a10f96b1a133474088d118526a335dc0728bf9b9a1334740",-116.80345285,46.40348625)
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
    s.walls(CX-0.5,U1,V0+4,V1-5,0,EAVE); s.roof_gable(CX-0.5,U1,V0+4,V1-5,EAVE,8.2,axis='v',over=0.5)
    s.walls(U0,CX-0.5,V0+7,V1-5,0,4.2); s.roof_gable(U0,CX-0.5,V0+7,V1-5,4.2,7.4,axis='u',over=0.45)
    s.walls(U0+1,U1-1,V1-5,V1,0,3.2); s.roof_shed_v(U0+1,U1-1,V1-5,V1,4.4,3.4,over=0.35)
    s.walls(CX-3.4,CX+0.6,V0,V0+4.4,0,7.6)
    s.win(((CX-3.4,V0),(CX+0.6,V0)),0.5,1.5,0.3,3.2,'door')
    WIN(((CX-0.5,V0+4),(U1,V0+4)),[0.35,0.55,0.75],1.05,1.2,3.6)
    s.win(((CX-0.5,V0+4),(U1,V0+4)),0.55,1.1,5.4,6.6,'disc')
    WIN(E,[0.45,0.65,0.85],1.0,1.4,3.8,'gothic'); WIN(Wd,[0.5,0.75],1.0,1.4,3.6)
    s.win(((CX-3.4,V0),(CX+0.6,V0)),0.5,1.3,4.6,5.9)
    for du,dv in ((-1.7,-1.7),(1.7,-1.7),(-1.7,1.7),(1.7,1.7)): s.column(CX-1.4+du,V0+2.2+dv,7.6,9.7,0.17)
    s.rail(((CX-3.1,V0+0.5),(CX+0.3,V0+0.5)),8.15,8.95,n=7)
    s.pyramid(CX-1.4,V0+2.2,2.55,2.55,9.7,12.3)
    s.box(CX-1.48,CX-1.32,V0+2.12,V0+2.28,12.3,13.0,mat='accent')
    s.roof_gable(CX-3.9,CX+1.1,V0-1.6,V0,3.5,4.7,axis='v',over=0.3)
    s.band(U0,U1,V0+4,V1-5,0.0,1.05,mat='accent'); s.chimney(CX+2,V1-3,4.0,6.2,0.7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 8.8m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
