#!/usr/bin/env python3
"""Tri-State Zinc and Lead Ore Producers Association Office (03000097), 508 N. Connell Ave., Picher, Oklahoma.
Evidence: Section 7 + Photos 1-2 viewed: one-story gray wood-sided Bungalow office, asphalt hipped roof (historic zinc), wide boxed eaves, hipped dormers with double triple-pane windows on N/E/S roof slopes, wrap-around porch along facade and south elevation on eight square wood supports, paired 1/1 wood windows with black screens, exterior brick chimney west side, stucco-finished concrete foundation.
MATCH: score 90.0 point-in-footprint, dist 0.0m, area 291.9m2, margin 90.0 (sole candidate); footprint 20.4x15.3m includes porch. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -87.0deg, modelled rect u[-10.3,10.2] v[-7.4,7.9] (footprint u[-10.3,10.2] v[-7.4,7.9]), eave 3.4m total 5.7m.
Held: awaiting independent judge; porch extent within footprint inferred from photos. No procedural generator; explicit dimensions from evidence."""
import sys
from pathlib import Path
REF="03000097"; NAME='Tri-State Zinc and Lead Ore Producers Association Office'; GERS="13b02cdb-d541-4a3a-853a-6b40cbc6fc06"
ANG=-87.0; EAVE=3.4; TOTAL=5.7
WALL=[0.55, 0.56, 0.55, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.12, 0.12, 0.13, 1]; TEXTURE="wood"
ANCHOR=(-94.831326,36.991231)
FOOTPRINTS=[{'gersId': '13b02cdb-d541-4a3a-853a-6b40cbc6fc06', 'version': 1, 'outline': [[-94.8312432, 36.9913205], [-94.831415, 36.9913205], [-94.8314033, 36.9911406], [-94.8312432, 36.9911425], [-94.8312432, 36.9913205]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006fc1ad1633b557c05cad1397e37e4240d99942e735b557c05cad1397e37e424056d22fb635b557c0715ef7b1dd7e42406fc1ad1633b557c07d96e7c1dd7e42406fc1ad1633b557c05cad1397e37e4240",-94.831326,36.991231)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-10.3,10.2,-7.4,7.9
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(U0+1.6,U1-1.6,V0+1.8,V1-1.8,0,EAVE)
    s.roof_hip(U0+1.6,U1-1.6,V0+1.8,V1-1.8,EAVE,TOTAL,inset=5.2,over=0.55)
    # Stage 2: openings/features
    for t in (0.22,0.42,0.62,0.82): s.win(F,t,1.5,1.0,2.7); s.win(B,t,1.5,1.0,2.7)
    s.win(F,0.52,1.1,0.25,2.6,'door')
    for t in (0.3,0.55,0.8): s.win(L,t,1.4,1.0,2.7); s.win(R,t,1.4,1.0,2.7)
    # Stage 3: materials/refinement
    s.box(U0,U1,V1-1.8,V1,0.18,0.42,mat='trim'); s.roof_shed_v(U0,U1,V1-1.9,V1+0.25,3.55,3.15,over=0.1)  # east porch
    s.box(U1-1.6,U1,V0,V1,0.18,0.42,mat='trim'); s.roof_shed_u(U1-1.7,U1+0.25,V0,V1,3.55,3.15,over=0.1)  # south porch
    for u in [U0+0.6+i*2.7 for i in range(7)]: s.column(u,V1-0.25,0.42,3.2,0.13)
    for v in [V0+0.8+i*2.6 for i in range(5)]: s.column(U1-0.25,v,0.42,3.2,0.13)
    s.dormer(0,V1-2.6,'N',4.15,w=1.7,h=1.0,depth=1.5); s.dormer(0,V0+2.6,'S',4.15,w=1.7,h=1.0,depth=1.5)
    s.dormer(U0+3.2,0,'E',4.15,w=1.7,h=1.0,depth=1.5)
    s.chimney(0,V0+1.2,3.2,6.3,0.8); s.band(U0+1.6,U1-1.6,V0+1.8,V1-1.8,0,0.55,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.7m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF / labelled substitute (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
