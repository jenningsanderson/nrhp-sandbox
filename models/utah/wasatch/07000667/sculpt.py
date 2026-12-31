#!/usr/bin/env python3
"""Wilson House and Farmstead (94 E. 250 North, Midway).
Evidence: 1894 1.5-story Victorian brick cross-wing cottage, 1915 bungalow remodel: wide simple gable with one secondary gable, seamed metal roof, pot-rock foundation painted red, 1/1 double-hung main windows, three-part upper windows in wide north/south gables, Queen Anne window in smaller east gable, two rebuilt chimneys, enclosed rear porch; stone granary and wagon shed are separate contributing outbuildings, NOT modelled. Photos p.1 viewed (north front, full-width porch on posts). Section 7 read.
MATCH: Top candidate score 37.4, margin 9.6, 224.7 m2 south of NRHP point (house faces north to 250 North, yard north/pasture south); rotated parallelogram ML trace, identity held. Next candidate north across street rejected as neighbour.
Frame u at 45 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="07000667"; NAME='Wilson House and Farmstead'; GERS="a83de61c-5ad7-4c6a-804e-c416b0a76511"
ANG=45; EAVE=3.6; TOTAL=6.4
WALL=[0.62, 0.25, 0.2, 1]; ROOF=[0.45, 0.48, 0.5, 1]; ACCENT=[0.15, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-111.471290625, 40.51776805)
FOOTPRINTS=[
 {'gersId': 'a83de61c-5ad7-4c6a-804e-c416b0a76511', 'version': 5, 'outline': [[-111.4714236, 40.517735], [-111.4713337, 40.5176671], [-111.4711576, 40.517801], [-111.4712476, 40.5178691], [-111.4714236, 40.517735]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000124e4cd2bde5bc04e7ff623454244402cc0d2542ade5bc08a5b60ea42424440c2d0347227de5bc0056b9c4d474244406294b1eb28de5bc0f20de088494244400124e4cd2bde5bc04e7ff62345424440",-111.471290625,40.51776805)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    # stage-5: house-only volume centred in trace; porch inside north edge
    s.box(U0+2.5,U1-2.5,V0+0.6,V1-0.2,0,0.55,mat='wall')
    s.walls(U0+2.5,U1-2.5,V0+0.6,V1-2.2,0.55,3.6)
    s.walls(CU+0.8,CU+6.0,V0+0.6,V1-2.2,0.55,3.6)
    s.roof_gable(U0+2.5,U1-2.5,V0+0.6,V1-2.2,3.6,6.4,axis='u',over=0.45)
    s.roof_gable(CU+0.8,CU+6.0,V0+0.6,V1-2.2,3.6,6.9,axis='v',over=0.45)
    W((CU+0.8,V1-2.2),(CU+6.0,V1-2.2),[0.5],1.1,0.55,2.7,'door')
    W((CU+0.8,V1-2.2),(CU+6.0,V1-2.2),[0.16,0.84],0.95,1.0,2.6)
    W((CU+0.8,V1-2.2),(CU+6.0,V1-2.2),[0.32,0.5,0.68],0.72,3.95,5.35)
    W((U0+2.5,V1-2.2),(CU+0.8,V1-2.2),[0.3,0.72],1.0,1.0,2.6)
    W((U0+2.5,V0+0.6),(U1-2.5,V0+0.6),[0.18,0.42,0.78],1.0,1.0,2.6)
    W((U0+2.5,V0+0.6),(U0+2.5,V1-2.2),[0.5],0.9,1.0,2.6)
    W((U0+2.5,V0+0.6),(U0+2.5,V1-2.2),[0.5],0.8,4.0,5.2)
    W((U1-2.5,V0+0.6),(U1-2.5,V1-2.2),[0.5],0.9,1.0,2.6)
    s.roof_shed_v(U0+2.5,U1-2.5,V1-2.2,V1-0.2,3.35,2.9,over=0.2)
    for t in (0.04,0.2,0.36,0.52,0.68,0.84,0.97):
        s.column(U0+2.5+(Wd-5.0)*t,V1-0.45,0.55,2.95,0.12)
    s.rail(((U0+2.9,V1-0.45),(U1-2.9,V1-0.45)),0.55,1.45,n=18)
    s.chimney(CU-3.5,CV-1.4,5.2,7.0,0.7,mat='wall'); s.chimney(CU+3.4,CV-1.4,5.6,7.4,0.7,mat='wall')
    s.band(U0+2.5,U1-2.5,V0+0.6,V1-2.2,0.55,1.05,mat='wall',off=0.09)
    s.band(U0+2.5,U1-2.5,V0+0.6,V1-2.2,3.35,3.62,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6/ridge 6.4 m from photo proportion 1.5 story + porch; Overture height 4.23 m is ML roof mean, not eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
