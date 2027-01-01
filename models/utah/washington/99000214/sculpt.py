#!/usr/bin/env python3
"""Reber, Frederick, Jr., and Mary F., House (3334 Hamblin Dr., Santa Clara).
Evidence: Classical stone hall-parlor, stone foundation, wood-shingle gable roof, native sandstone random ashlar, four-bay symmetrical facade two central entries covered concrete Bungalow porch hipped wide overhang square piers sandstone plinths, 2/2 sash, coupled window east gable, central chimney; rear lean-to additions sandstone-faced, incorporated stone granary NW under larger roof, garage west. Photo p.1 viewed (stone house behind trees).
MATCH: Reassigned by exact name: 5581ede0 'Frederick, Jr., and Mary F. Reber House' 202 m2, 71 m west of NRHP point; point-in/near candidates ca82/9a5a rejected as neighbours. Complex trace includes rear additions/granary/garage west. Accepted.
Frame u at ANG from east; anchor = footprint ring vertex-mean, never NRHP
point [-113.65978011199996, 37.13376294600005]. No procedural generator; explicit dimensions above.
Unseen elevations follow documented bay rhythm. Photos p.1 viewed."""
import math, sys
from pathlib import Path
REF="99000214"; NAME='Reber, Frederick, Jr., and Mary F., House'; GERS="5581ede0-ca9f-4349-8163-4ed78746bc97"
ANG=179.9; EAVE=3.6; TOTAL=6.8
WALL=[0.64, 0.5, 0.38, 1]; ROOF=[0.42, 0.38, 0.33, 1]; ACCENT=[0.08,0.12,0.16,1]; TEXTURE="ashlar"
ANCHOR=(-113.66058372, 37.13385410)
FOOTPRINTS=[
 {'gersId': '5581ede0-ca9f-4349-8163-4ed78746bc97', 'version': 3, 'outline': [[-113.6604229, 37.133811], [-113.6604227, 37.1338958], [-113.6606286, 37.133896], [-113.6606286, 37.1338552], [-113.6606997, 37.1338552], [-113.6606998, 37.1338114], [-113.6604229, 37.133811]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000e341695e446a5cc02b6c06b8209142404e82925d446a5cc02f09617f2391424058f32dbd476a5cc059880e812391424058f32dbd476a5cc02433cd2a2291424087fe64e7486a5cc02433cd2a22914240525ed0e7486a5cc07e6a61bb20914240e341695e446a5cc02b6c06b820914240",-113.66058372,37.13385410)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
# documented building within trace (shrink fractions 0.96,0.96)
A0=U0+Wd*0.35; A1=U0+Wd*0.98; B0=V0+Dp*0.15; B1=V0+Dp*0.85
def build():
    # Stage 5 fix round (judge largest discrepancy addressed; identity-held stays identity-held).
    if not getattr(Builder,'_wa2_panelized',False):
        install_panelization(Builder,[True,0.9]); Builder._wa2_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # Merged complex trace: house, rear lean-to, granary and garage as separate volumes.
    _hu0,_hu1=U0+Wd*0.56,U0+Wd*0.93                             # hall-parlor house
    _hv0,_hv1=V0+Dp*0.2,V0+Dp*0.84
    s.box(_hu0-0.15,_hu1+0.15,_hv0-0.15,_hv1+0.15,0,0.45,mat='trim')  # stone foundation
    s.walls(_hu0,_hu1,_hv0,_hv1,0.45,3.6)
    s.roof_gable(_hu0,_hu1,_hv0,_hv1,3.6,6.0,axis='u',over=0.45)
    # Four-bay symmetrical facade: two central entries, windows in outer bays.
    W(((_hu0,_hv1),(_hu1,_hv1)),[0.14,0.86],0.92,1.0,2.8)
    W(((_hu0,_hv1),(_hu1,_hv1)),[0.38,0.62],0.98,0.45,2.45,'door')
    # Covered Bungalow porch across facade: hipped wide overhang on square piers/plinth.
    _po=_hv1+2.0
    s.box(_hu0,_hu1,_hv1,_po,0,0.45,mat='trim')
    for _f in (0.04,0.36,0.64,0.96):
        _u=_hu0+(_hu1-_hu0)*_f
        s.box(_u-0.3,_u+0.3,_po-0.55,_po-0.05,0.45,1.05,mat='trim')   # sandstone plinth
        s.box(_u-0.17,_u+0.17,_po-0.42,_po-0.18,1.05,2.85,mat='trim') # square pier
    s.roof_hip(_hu0-0.2,_hu1+0.2,_hv1,_po+0.25,2.85,3.85,inset=1.1,over=0.35)
    # Coupled window in east gable end; regular windows elsewhere, rear not blank.
    W(((_hu1,_hv0),(_hu1,_hv1)),[0.42,0.58],0.68,1.7,3.1)
    W(((_hu0,_hv1),(_hu0,_hv0)),[0.3,0.7],0.9,1.0,2.8)
    W(((_hu1,_hv0),(_hu0,_hv0)),[0.18,0.42,0.66,0.88],0.9,1.0,2.8)
    # Rear lean-to additions, lower, shed roof, regular rear openings.
    s.walls(_hu0+0.4,_hu1-0.4,V0+Dp*0.03,_hv0,0.45,2.55)
    s.roof_shed_v(_hu0+0.4,_hu1-0.4,V0+Dp*0.03,_hv0,2.7,3.2,over=0.3)
    W(((_hu0+0.4,V0+Dp*0.03),(_hu1-0.4,V0+Dp*0.03)),[0.2,0.5,0.8],0.85,0.95,2.2)
    # Incorporated stone granary NW and west garage: separate lower volumes, gaps kept.
    _gu0,_gu1,_gv0,_gv1=U0+Wd*0.06,U0+Wd*0.3,V0+Dp*0.3,V0+Dp*0.85
    s.walls(_gu0,_gu1,_gv0,_gv1,0.3,2.9)
    s.roof_gable(_gu0,_gu1,_gv0,_gv1,2.9,4.6,axis='u',over=0.4)
    W(((_gu0,_gv1),(_gu1,_gv1)),[0.3,0.7],0.75,1.1,2.4)
    W(((_gu0,_gv1),(_gu1,_gv1)),[0.5],0.95,0.3,2.2,'door')
    W(((_gu1,_gv0),(_gu0,_gv0)),[0.3,0.7],0.75,1.1,2.4)
    _au0,_au1,_av0,_av1=U0+Wd*0.34,U0+Wd*0.51,V0+Dp*0.25,V0+Dp*0.8
    s.walls(_au0,_au1,_av0,_av1,0.3,2.55)
    s.box(_au0-0.3,_au1+0.3,_av0-0.3,_av1+0.3,2.55,2.72,mat='roof')   # thin flat slab
    s.band(_au0,_au1,_av0,_av1,2.72,2.95,mat='wall',off=0.1)          # parapet
    W(((_au0,_av1),(_au1,_av1)),[0.5],2.2,0.3,2.2,'door')             # garage door
    W(((_au1,_av0),(_au0,_av0)),[0.3,0.7],0.8,1.1,2.25)
    s.chimney((_hu0+_hu1)/2,(_hv0+_hv1)/2,4.1,6.5,w=0.55)             # central chimney
    s.band(_hu0,_hu1,_hv0,_hv1,3.3,3.6,mat='trim',off=0.09)
    s.band(_hu0,_hu1,_hv0,_hv1,0.45,0.72,mat='trim',off=0.07)
    s.steps(((_hu0,_po),(_hu1,_po)),0.5,w=2.2,top=0.45,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6 m ridge 6.0 m from documented stories/photo proportions; Overture height 2.8158977031707764.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
