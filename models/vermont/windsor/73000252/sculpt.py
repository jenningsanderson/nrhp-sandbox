#!/usr/bin/env python3
"""Cavendish Universalist Church (73000252), Cavendish, Windsor County, VT.
Evidence: 1844 Greek Revival church, rectangular c.25x40ft documented, gable end front (east), massive snecked-ashlar stone walls alternating large blocks/flat slabs (Section 7).
Evidence: Slate roof, diamond date stone 1844 near front gable apex, tall windows.
Evidence: Photos viewed; tower/steeple form from photos.
Match: weak reassigned by exact name: 97e81633 'Cavendish Universalist Church' 57m; nearer unnamed footprint rejected. Chosen 97e81633-1327-47e3-94cd-150b48ff0c19 score 25.0 dist 57.3m.
Footprint problem: assumptive-flagged; footprint 17.6x13.6m far larger than documented 12.2x7.6m (merged/oversize), modelled inside footprint, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -42.0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate),
stage-5 fix round (judge HELD; pending re-judge)."""
import sys
from pathlib import Path
REF="73000252"; NAME='Cavendish Universalist Church'; GERS="97e81633-1327-47e3-94cd-150b48ff0c19"
ANG=-42.0; EAVE=5.4; TOTAL=9.2
WALL=[0.56, 0.53, 0.47]; ROOF=[0.42, 0.44, 0.48]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="ashlar"
ANCHOR=(-72.60548675, 43.3841847)
FOOTPRINTS=[
 {'gersId': '97e81633-1327-47e3-94cd-150b48ff0c19', 'version': 1, 'outline': [[-72.6056239, 43.384192], [-72.6054632, 43.3840862], [-72.6053496, 43.3841774], [-72.6055103, 43.3842832], [-72.6056239, 43.384192]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000430bbf8ac22652c042b115342db145409ebbb8e8bf2652c026ec91bc29b1454063a93f0cbe2652c0606e9cb92cb1454009f945aec02652c07c33203130b14540430bbf8ac22652c042b115342db14540",-72.60548675,43.3841847)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-8.8,8.8,-6.8,6.8,0,5.4)
    s.roof_gable(-8.8,8.8,-6.8,6.8,5.4,9.2,axis='u')
    # stage-2 identity/openings
    W(((-8.8,-6.8),(8.8,-6.8)),[0.125, 0.375, 0.625, 0.875],1.05,1.4,4.6)
    W(((8.8,6.8),(-8.8,6.8)),[0.125, 0.375, 0.625, 0.875],1.05,1.4,4.6)
    W(((-8.8,6.8),(-8.8,-6.8)),[0.167, 0.5, 0.833],1.05,1.4,4.6)
    W(((8.8,-6.8),(8.8,6.8)),[0.167, 0.5, 0.833],1.05,1.4,4.6)
    s.win(((8.8,-6.8),(8.8,6.8)),0.5,1.25,0.25,2.85,'door')
    s.box(6.8,8.8,-1.8,1.8,0,9.9,mat='wall')
    s.win(((8.8,-6.8),(8.8,6.8)),0.5,1.0,7.6,8.8,'arch')
    # stage-3 materials/refinement
    s.band(-8.8,8.8,-6.8,6.8,5.0,5.4,mat='trim',off=0.08)
    def tri(mat,a,b,c):  # pediment/gable triangle in u/v/h coords
        s.B.g.triangle(mat,P(T(a[0],a[1]),a[2]),P(T(b[0],b[1]),b[2]),P(T(c[0],c[1]),c[2]))
    # stage-5: staged open belfry, diamond date stone, tall windows
    s.band(6.8,8.8,-1.8,1.8,9.45,9.9,mat='trim',off=0.12)
    for u in (7.0,8.6):
        for v in (-1.6,1.6): s.column(u,v,9.9,12.3,r=0.14)
    for seg in (((6.8,-1.8),(8.8,-1.8)),((6.8,1.8),(8.8,1.8)),
                ((6.8,-1.8),(6.8,1.8)),((8.8,-1.8),(8.8,1.8))):
        s.win(seg,0.5,1.0,10.1,12.15,'arch')  # open belfry stage
    s.pyramid(7.8,0,1.45,1.45,12.3,14.9,mat='roof')
    s.cyl(7.8,0,0.07,14.9,15.8,mat='trim',seg=8)
    s.box(8.8,8.98,-0.34,0.34,7.75,8.43,mat='trim')  # diamond date stone (1844)
    s.win(((8.8,-6.8),(8.8,6.8)),0.5,0.5,7.9,8.3,'disc',mat='roof')
    for seg in (((-8.8,-6.8),(8.8,-6.8)),((8.8,6.8),(-8.8,6.8))):
        for t in (0.125,0.375,0.625,0.875): s.win(seg,t,1.1,1.3,4.8,'gothic')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.4m/ridge 9.2m, tower 15.4m; Overture height 18.0m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
