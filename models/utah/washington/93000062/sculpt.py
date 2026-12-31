#!/usr/bin/env python3
"""Leeds CCC Camp Historic District (96 W. Mulberry, Leeds).
Evidence: Leeds CCC Camp Building 4: coursed rubble red-orange sandstone/concrete, concrete foundation, simple rectangle, faces SW door near center windows each side, casements 2x3 panes other sides, gabled roof (collapsed at nomination, modelled intact form), wood plank gable ends. District photo p.1 viewed (site panorama).
MATCH: Score 39.7, 0.3 m, named Officers' Headquarters = Building 4 (commander HQ, 496 sf=46 m2; trace 59 m2). District: model matched building only, other 3 buildings/terraces flagged not modelled. Accepted.
Frame u at ANG from east; anchor = footprint ring vertex-mean, never NRHP
point [-113.36746463399999, 37.23477477400007]. No procedural generator; explicit dimensions above.
Unseen elevations follow documented bay rhythm. Photos p.1 viewed."""
import math, sys
from pathlib import Path
REF="93000062"; NAME='Leeds CCC Camp Historic District'; GERS="d8042a29-b32f-44bd-89e0-de6295319fa5"
ANG=139.36; EAVE=2.9; TOTAL=4.6
WALL=[0.6, 0.38, 0.26, 1]; ROOF=[0.5, 0.48, 0.45, 1]; ACCENT=[0.08,0.12,0.16,1]; TEXTURE="ashlar"
ANCHOR=(-113.36740855, 37.23475012)
FOOTPRINTS=[
 {'gersId': 'd8042a29-b32f-44bd-89e0-de6295319fa5', 'version': 1, 'outline': [[-113.3674337, 37.2348004], [-113.3674748, 37.2347613], [-113.3673831, 37.2347004], [-113.3673426, 37.2347384], [-113.3674337, 37.2348004]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b13ca30884575cc03a8b83f00d9e4240aa0606b584575cc0e8ee84a80c9e424099e6673483575cc0d72da7a90a9e42405e5b898a82575cc0c48e6be80b9e4240b13ca30884575cc03a8b83f00d9e4240",-113.36740855,37.23475012)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
# documented building within trace (shrink fractions 0.88,0.88)
A0=CU-Wd*0.88/2; A1=CU+Wd*0.88/2; B0=CV-Dp*0.88/2; B1=CV+Dp*0.88/2
def build():
    if not getattr(Builder,'_wa2_panelized',False):
        install_panelization(Builder,[True,0.9]); Builder._wa2_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # Stage 1: footprint lock + massing/roof
    s.box(A0-0.15,A1+0.15,B0-0.15,B1+0.15,0,0.45,mat='trim')  # foundation
    s.walls(A0,A1,B0,B1,0.45,2.9)
    s.roof_gable(A0,A1,B0,B1,2.9,4.6,axis='u',over=0.5)
    # Stage 2: identity - openings, porch, signature features
    W(((A0,B1),(A1,B1)),[0.113, 0.887],0.95,1.0,2.4,'rect')  # S windows
    W(((A1,B0),(A0,B0)),[0.25, 0.75],0.95,1.0,2.4,'rect')  # N windows
    W(((A0,B1),(A0,B0)),[0.25, 0.75],0.95,1.0,2.4,'rect')  # E windows
    W(((A1,B0),(A1,B1)),[0.25, 0.75],0.95,1.0,2.4,'rect')  # W windows
    W(((A0,B1),(A1,B1)),[0.5],1.1,0.45,2.0999999999999996,'door')  # front door(s) S
    # Stage 3: materials/refinement - trim bands, steps
    s.band(A0,A1,B0,B1,2.58,2.9,mat='trim',off=0.09)  # eave cornice/frieze
    s.band(A0,A1,B0,B1,0.45,0.73,mat='trim',off=0.07)  # water table
    s.steps(((A0,B1),(A1,B1)),0.5,w=2.2,top=0.45,n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 2.9 m ridge 4.6 m from documented stories/photo proportions; Overture height None.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
