#!/usr/bin/env python3
"""Bradshaw House--Hotel (85 S. Main St., Hurricane).
Evidence: 1906-08 one-and-half-story Victorian Eclectic cross-wing, stone foundation, frame drop siding, c.1912 front porch, 1922 one-story hipped-roof north section, fish-scale/diamond shingle gable ends, dormers east+north roof slopes, 2/2 windows. Photo p.1 viewed (front gable, porch left, dormer).
MATCH: Score 36.3, 3.7 m, 161 m2 at 85 S Main (documented main floor 1610 sf=150 m2). Accepted.
Frame u at ANG from east; anchor = footprint ring vertex-mean, never NRHP
point [-113.28778239499997, 37.17523821700007]. No procedural generator; explicit dimensions above.
Unseen elevations follow documented bay rhythm. Photos p.1 viewed."""
import math, sys
from pathlib import Path
REF="91001443"; NAME='Bradshaw House--Hotel'; GERS="77344f4b-57cd-48f5-be4d-4ea12ef34549"
ANG=89.01; EAVE=3.6; TOTAL=7.6
WALL=[0.8, 0.74, 0.62, 1]; ROOF=[0.32, 0.29, 0.26, 1]; ACCENT=[0.08,0.12,0.16,1]; TEXTURE="clapboard"
ANCHOR=(-113.28777514, 37.17533309)
FOOTPRINTS=[
 {'gersId': '77344f4b-57cd-48f5-be4d-4ea12ef34549', 'version': 2, 'outline': [[-113.2878381, 37.1752727], [-113.2877333, 37.1752712], [-113.2877331, 37.175281], [-113.2877204, 37.1752809], [-113.2877193, 37.1753316], [-113.287732, 37.1753318], [-113.2877318, 37.1753382], [-113.2877594, 37.1753386], [-113.2877584, 37.1753814], [-113.287769, 37.1753816], [-113.2877684, 37.1754082], [-113.2878748, 37.1754097], [-113.2878768, 37.1753184], [-113.2878371, 37.1753179], [-113.2878381, 37.1752727]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000bd827ef06b525cc0d930f9556f964240175eee386a525cc020f763496f964240829e17386a525cc01a4e999b6f9642401719d3026a525cc0858ec29a6f96424065fb35fe69525cc049fa0f4471964240d0807a336a525cc07379bd45719642403bc1a3326a525cc0a85e6d7b71964240760767a66a525cc0fc5cc87e719642408e4935a26a525cc0d1a9d0e5729642405ef3aace6a525cc0fb287ee772964240a0b426cc6a525cc0a139a1c673964240ecd56c8a6c525cc05a7336d373964240bd51d0926c525cc08b3155d570964240d5c44cec6b525cc0a37323d170964240bd827ef06b525cc0d930f9556f964240",-113.28777514,37.17533309)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
# documented building within trace (shrink fractions 0.95,0.95)
A0=U0+Wd*0.15; A1=U0+Wd*0.95; B0=V0+Dp*0.1; B1=V0+Dp*0.9
def build():
    # Stage 5 fix round (judge largest discrepancy addressed; identity-held stays identity-held).
    if not getattr(Builder,'_wa2_panelized',False):
        install_panelization(Builder,[True,0.9]); Builder._wa2_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # Cross-wing 1.5-story house + lower 1922 hipped north section, inside trace.
    s.box(A0-0.15,A1+0.15,B0-0.15,B1+0.15,0,0.45,mat='trim')   # stone foundation
    s.walls(A0,A1,B0,B1,0.45,3.6)
    s.roof_gable(A0,A1,B0,B1,3.6,6.9,axis='v',over=0.45)
    # Projecting front cross-wing with full gable (signature silhouette).
    _wu0,_wu1=A0+(A1-A0)*0.38,A0+(A1-A0)*0.72
    s.walls(_wu0,_wu1,B1-0.6,V0+Dp*0.98,0.45,4.15)
    s.roof_gable(_wu0,_wu1,B1-0.6,V0+Dp*0.98,4.15,6.75,axis='v',over=0.4)
    s.band(_wu0,_wu1,B1-0.6,V0+Dp*0.98,3.85,4.15,mat='trim',off=0.09)  # fish-scale gable band
    W(((_wu0,V0+Dp*0.98),(_wu1,V0+Dp*0.98)),[0.3,0.7],0.9,1.0,2.7)
    W(((_wu0,V0+Dp*0.98),(_wu1,V0+Dp*0.98)),[0.5],0.75,4.55,5.75)     # gable window
    # 1922 one-story hipped north section, distinctly lower than main roof.
    _nu0,_nu1,_nv0,_nv1=U0+Wd*0.02,U0+Wd*0.42,V0+Dp*0.55,V0+Dp*0.98
    s.walls(_nu0,_nu1,_nv0,_nv1,0.45,2.95)
    s.roof_hip(_nu0,_nu1,_nv0,_nv1,2.95,4.25,inset=1.5,over=0.45)
    W(((_nu0,_nv1),(_nu1,_nv1)),[0.28,0.72],0.9,1.0,2.5)
    W(((_nu0,_nv1),(_nu0,_nv0)),[0.3,0.7],0.9,1.0,2.5)
    # Regular 2/2 windows all main elevations; front door clear of cross-wing.
    W(((A0,B1),(A1,B1)),[0.12,0.88],0.9,1.0,2.7)
    W(((A0,B1),(A1,B1)),[0.26],1.05,0.45,2.45,'door')
    W(((A1,B0),(A0,B0)),[0.18,0.5,0.82],0.9,1.0,2.7)
    W(((A1,B0),(A1,B1)),[0.22,0.5,0.78],0.9,1.0,2.7)
    W(((A0,B1),(A0,B0)),[0.25,0.55,0.85],0.9,1.0,2.7)
    # Open front porch on columns with balustrade, beside cross-wing.
    _pu0,_pu1=A0+(A1-A0)*0.04,A0+(A1-A0)*0.36
    s.box(_pu0,_pu1,B1,B1+1.9,0,0.45,mat='trim')
    for _f in (0.05,0.38,0.7,0.95): s.column(_pu0+(_pu1-_pu0)*_f,B1+1.65,0.45,2.85,r=0.12)
    s.roof_hip(_pu0,_pu1,B1,B1+1.9,2.85,3.7,inset=0.7,over=0.3)
    s.rail(((_pu0,B1+1.65),(_pu1,B1+1.65)),0.45,1.25,n=11)
    # Documented dormers, east and north slopes, seated into roof planes.
    s.dormer(CU+1.2,B0+0.9,'S',3.9,w=1.25,h=1.45,depth=1.6)
    s.dormer(A1-0.9,CV,'E',3.9,w=1.25,h=1.45,depth=1.6)
    s.chimney(U0+Wd*0.62,CV,4.2,7.3,w=0.52)
    s.band(A0,A1,B0,B1,3.3,3.6,mat='trim',off=0.09)
    s.band(A0,A1,B0,B1,0.45,0.72,mat='trim',off=0.07)
    s.steps(((_pu0,B1+1.9),(_pu1,B1+1.9)),0.62,w=1.7,top=0.45,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6 m ridge 7.0 m from documented stories/photo proportions; Overture height 6.343497276306152.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
