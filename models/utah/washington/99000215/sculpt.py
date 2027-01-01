#!/usr/bin/env python3
"""Leavitt, Lemuel and Mary Ann, House (1408 Quail, Santa Clara).
Evidence: c.1900 one-story brick Victorian Eclectic hall/parlor, sandstone foundation, wood shake roof, front west four bays two inner entries, brick relieving arches, larger left window, 2/2 sash, Bungalow porch battered columns concrete plinths/wall, rear ell flush north gable central chimney, flat-roof section south rear, salmon brick common bond, central chimney front. Photo p.1 viewed (porch, brick).
MATCH: Reassigned by exact name: 29be6a10 'Lemuel & Mary Ann Leavitt House' 114 m2, 58 m south; point-in 2dc38a4d (269 m2 merged/modern) rejected. Accepted.
Frame u at ANG from east; anchor = footprint ring vertex-mean, never NRHP
point [-113.65591840199994, 37.132768200000044]. No procedural generator; explicit dimensions above.
Unseen elevations follow documented bay rhythm. Photos p.1 viewed."""
import math, sys
from pathlib import Path
REF="99000215"; NAME='Leavitt, Lemuel and Mary Ann, House'; GERS="29be6a10-0a5a-4079-a8f8-ff86a249dcb0"
ANG=89.6; EAVE=3.6; TOTAL=6.8
WALL=[0.68, 0.46, 0.36, 1]; ROOF=[0.42, 0.38, 0.33, 1]; ACCENT=[0.08,0.12,0.16,1]; TEXTURE="brick"
ANCHOR=(-113.65586165, 37.13218940)
FOOTPRINTS=[
 {'gersId': '29be6a10-0a5a-4079-a8f8-ff86a249dcb0', 'version': 3, 'outline': [[-113.6559191, 37.1321387], [-113.6558051, 37.1321381], [-113.6558042, 37.1322401], [-113.6559182, 37.1322407], [-113.6559191, 37.1321387]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000098d41a94fa695cc09a84c1ebe99042403343f4b5f8695cc01d07b9e6e990424016e52db2f8695cc0215c5c3eed9042407a765490fa695cc09ed96443ed90424098d41a94fa695cc09a84c1ebe9904240",-113.65586165,37.13218940)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
# documented building within trace (shrink fractions 0.96,0.96)
A0=U0+Wd*0.05; A1=U0+Wd*0.7; B0=V0+Dp*0.08; B1=V0+Dp*0.92
def build():
    if not getattr(Builder,'_wa2_panelized',False):
        install_panelization(Builder,[True,0.9]); Builder._wa2_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # Stage 1: footprint lock + massing/roof
    s.box(A0-0.15,A1+0.15,B0-0.15,B1+0.15,0,0.45,mat='trim')  # foundation
    s.walls(U0+Wd*0.05,U0+Wd*0.7,V0+Dp*0.08,V0+Dp*0.92,0.45,3.6)  # volume 1
    s.roof_gable(U0+Wd*0.05,U0+Wd*0.7,V0+Dp*0.08,V0+Dp*0.92,3.6,6.0,axis='v',over=0.5)
    s.walls(U0+Wd*0.65,U0+Wd*0.98,V0+Dp*0.45,V0+Dp*0.92,0.45,3.2)  # volume 2
    s.roof_gable(U0+Wd*0.65,U0+Wd*0.98,V0+Dp*0.45,V0+Dp*0.92,3.2,5.2,axis='v',over=0.5)
    # Stage 2: identity - openings, porch, signature features
    W(((A0,B1),(A1,B1)),[0.113, 0.887],0.95,1.0,2.9,'rect')  # W windows
    W(((A1,B0),(A0,B0)),[0.25, 0.75],0.95,1.0,2.9,'rect')  # E windows
    W(((A1,B0),(A1,B1)),[0.167, 0.5, 0.833],0.95,1.0,2.9,'rect')  # N windows
    W(((A0,B1),(A0,B0)),[0.167, 0.5, 0.833],0.95,1.0,2.9,'rect')  # S windows
    W(((A0,B1),(A1,B1)),[0.42, 0.58],1.0,0.45,2.45,'door')  # front door(s) W
    # open porch on columns (never solid box)
    _pc=(A0+A1)/2; _pu0,_pu1=_pc-(A1-A0)*0.3,_pc+(A1-A0)*0.3; _pv=B1; _po=_pv+1.9
    s.box(_pu0,_pu1,min(_pv,_po),max(_pv,_po),0,0.45,mat='trim')  # porch deck
    for _i in range(3): s.column(_pu0+(_pu1-_pu0)*(_i+0.5)/3,_po-1*0.25,0.45,2.85,r=0.13)
    s.roof_hip(_pu0,_pu1,min(_pv,_po),max(_pv,_po),2.85,3.75,inset=0.7,over=0.3)
    s.chimney(U0+Wd*0.35,V0+Dp*0.5,3.0,6.8,w=0.75)  # chimney seated in roof
    s.chimney(U0+Wd*0.82,V0+Dp*0.68,3.0,6.0,w=0.75)  # chimney seated in roof
    # Stage 3: materials/refinement - trim bands, steps
    s.band(A0,A1,B0,B1,3.2800000000000002,3.6,mat='trim',off=0.09)  # eave cornice/frieze
    s.band(A0,A1,B0,B1,0.45,0.73,mat='trim',off=0.07)  # water table
    s.steps(((A0,B1),(A1,B1)),0.5,w=2.2,top=0.45,n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6 m ridge 6.0 m from documented stories/photo proportions; Overture height 5.49491024017334.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
