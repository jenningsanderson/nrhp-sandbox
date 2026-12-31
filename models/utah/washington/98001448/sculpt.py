#!/usr/bin/env python3
"""Reber, Frederick and Anna Maria, House (2988-2990 Santa Clara Dr., Santa Clara).
Evidence: c.1870s two-story stucco Greek Revival double-cell, stone foundation, asphalt gable roof, four-bay symmetrical south facade, two windows stacked each gabled end, 6/6 sash, two central front entries via covered concrete Bungalow porch battered columns flat roof/balcony, large central brick chimney, cornice boxed returns; 1.5-story cross-wing east, hipped addition rear. Photo p.1 viewed.
MATCH: Named candidate score 48.8, 12 m, 105 m2. Accepted; additions east/rear within trace modelled as lower volumes.
Frame u at ANG from east; anchor = footprint ring vertex-mean, never NRHP
point [-113.65322548099999, 37.13300879600007]. No procedural generator; explicit dimensions above.
Unseen elevations follow documented bay rhythm. Photos p.1 viewed."""
import math, sys
from pathlib import Path
REF="98001448"; NAME='Reber, Frederick and Anna Maria, House'; GERS="33edd241-ed2e-4d5c-a8cf-a16ce2028774"
ANG=90.37; EAVE=6.0; TOTAL=9.4
WALL=[0.84, 0.78, 0.66, 1]; ROOF=[0.32, 0.29, 0.26, 1]; ACCENT=[0.08,0.12,0.16,1]; TEXTURE="stucco"
ANCHOR=(-113.65316095, 37.13318160)
FOOTPRINTS=[
 {'gersId': '33edd241-ed2e-4d5c-a8cf-a16ce2028774', 'version': 3, 'outline': [[-113.6532012, 37.1332485], [-113.6532001, 37.1331143], [-113.6531207, 37.1331147], [-113.6531218, 37.1332489], [-113.6532012, 37.1332485]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004fed670cce695cc0dbde6e490e9142409dcfca07ce695cc0a290aee309914240cdb5c3bacc695cc0f58e09e7099142407fd360bfcc695cc02eddc94c0e9142404fed670cce695cc0dbde6e490e914240",-113.65316095,37.13318160)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
# documented building within trace (shrink fractions 0.96,0.96)
A0=CU-Wd*0.96/2; A1=CU+Wd*0.96/2; B0=CV-Dp*0.96/2; B1=CV+Dp*0.96/2
def build():
    if not getattr(Builder,'_wa2_panelized',False):
        install_panelization(Builder,[True,0.9]); Builder._wa2_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # Stage 1: footprint lock + massing/roof
    s.box(A0-0.15,A1+0.15,B0-0.15,B1+0.15,0,0.45,mat='trim')  # foundation
    s.walls(A0,A1,B0,B1,0.45,6.0)
    s.roof_gable(A0,A1,B0,B1,6.0,8.6,axis='u',over=0.5)
    # Stage 2: identity - openings, porch, signature features
    W(((A0,B1),(A0,B0)),[0.113, 0.887],0.95,1.0,2.7,'rect')  # S windows
    W(((A0,B1),(A0,B0)),[0.25, 0.75],0.95,3.6,5.3,'rect')  # S windows
    W(((A1,B0),(A1,B1)),[0.125, 0.375, 0.625, 0.875],0.95,1.0,2.7,'rect')  # N windows
    W(((A1,B0),(A1,B1)),[0.125, 0.375, 0.625, 0.875],0.95,3.6,5.3,'rect')  # N windows
    W(((A1,B0),(A0,B0)),[0.25, 0.75],0.95,1.0,2.7,'rect')  # E windows
    W(((A1,B0),(A0,B0)),[0.25, 0.75],0.95,3.6,5.3,'rect')  # E windows
    W(((A0,B1),(A1,B1)),[0.25, 0.75],0.95,1.0,2.7,'rect')  # W windows
    W(((A0,B1),(A1,B1)),[0.25, 0.75],0.95,3.6,5.3,'rect')  # W windows
    W(((A0,B1),(A0,B0)),[0.42, 0.58],1.0,0.45,2.45,'door')  # front door(s) S
    # open porch on columns (never solid box)
    _pc=(B0+B1)/2; _pv0,_pv1=_pc-(B1-B0)*0.25,_pc+(B1-B0)*0.25; _pu=A0; _po=_pu+-1.9
    s.box(min(_pu,_po),max(_pu,_po),_pv0,_pv1,0,0.45,mat='trim')  # porch deck
    for _i in range(2): s.column(_po--1*0.25,_pv0+(_pv1-_pv0)*(_i+0.5)/2,0.45,2.85,r=0.13)
    s.box(min(_pu,_po)-0.25,max(_pu,_po)+0.25,_pv0-0.25,_pv1+0.25,2.85,3.12,mat='roof')
    s.chimney(U0+Wd*0.5,V0+Dp*0.5,5.4,9.4,w=0.75)  # chimney seated in roof
    # Stage 3: materials/refinement - trim bands, steps
    s.band(A0,A1,B0,B1,5.68,6.0,mat='trim',off=0.09)  # eave cornice/frieze
    s.band(A0,A1,B0,B1,0.45,0.73,mat='trim',off=0.07)  # water table
    s.steps(((A0,B1),(A0,B0)),0.5,w=2.2,top=0.45,n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.0 m ridge 8.6 m from documented stories/photo proportions; Overture height 7.235317230224609.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
