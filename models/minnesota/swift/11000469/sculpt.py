#!/usr/bin/env python3
"""Gethsemane Episcopal Church (11000469), 40 N. Hering St., Appleton.
Evidence: 1879 small woodframe Gothic Revival church 20x52 ft, stucco over board-and-batten c.1920, steeply pitched separate gables over narthex/three-bay nave/chancel, gable-roofed belfry with arched openings+trefoils+cross, pointed-arch double door and stained windows (3 per nave side, 2 circular west, tripartite east), sacristy wing 10x25 ft south of chancel. Text read; Photos PDF not digitized (1924-byte placeholder).
MATCH: GERS 3920c746-49aa-4375-b49d-4ec354a70d29 v4 score 32.7 dist 7.3m area 375.2m2 sources ['Microsoft ML Buildings'] evidence ['dist 7.3m']. awaiting judge; identity_held: score 32.7/dist 7.3m, footprint 375m2 merged/inflated vs ~120m2 church+sacristy; documented dims modelled in north strip of footprint
Anchor = footprint ring vertex-mean (-96.00432456,45.20326779), never NRHP point [-96.00407647699996, 45.20321006800003].
Frame: u at 0deg, modelled bounds u -14..2 v 3.5..9.7 m in footprint frame.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="11000469"; NAME="Gethsemane Episcopal Church"; GERS="3920c746-49aa-4375-b49d-4ec354a70d29"
ANG=0; EAVE=4.0; TOTAL=11.0
U0,U1,V0,V1=-14,2,3.5,9.7
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.4, 0.32, 0.25, 1]; TEXTURE="stucco"
ANCHOR=(-96.00432456,45.20326779)
FOOTPRINTS=[{'gersId': '3920c746-49aa-4375-b49d-4ec354a70d29', 'version': 4, 'outline': [[-96.0042819, 45.2032137], [-96.0041693, 45.2032125], [-96.0041675, 45.2033004], [-96.0042855, 45.2033016], [-96.004286, 45.203277], [-96.0043691, 45.2032779], [-96.0043675, 45.2033572], [-96.0045165, 45.2033588], [-96.0045199, 45.2031906], [-96.0042824, 45.2031882], [-96.0042819, 45.2032137]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000be1d9727460058c0b1cc11e8029a46406cc94f4f440058c0b7d100de029a4640300dc347440058c0c2a15cbf059a46403596b036460058c0bc9c6dc9059a46402975c938460058c0b68311fb049a46403b675595470058c0f23f9e02059a4640946a9f8e470058c0fcb3d59b079a4640b6f292ff490058c049ad41a9079a464099abd50d4a0058c064ed4a26029a4640b2fcaf29460058c070f72812029a4640be1d9727460058c0b1cc11e8029a4640",-96.00432456,45.20326779)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,7.6,axis='u',over=0.35)
    s.walls(-14.6,-11,4.0,9.2,0,3.8); s.roof_gable(-14.6,-11,4.0,9.2,3.8,7.0,axis='u',over=0.3)
    s.walls(-0.5,2.5,-3.5,3.5,0,3.2); s.roof_gable(-0.5,2.5,-3.5,3.5,3.2,5.2,axis='v',over=0.3)
    s.walls(-13.4,-11.8,5.9,7.5,6.4,9.2); s.roof_gable(-13.4,-11.8,5.9,7.5,9.2,10.6,axis='u',over=0.18)
    # Stage 2: openings/features
    S=((U1,V0),(U0,V0)); N=((U0,V1),(U1,V1))
    for t in (0.32,0.52,0.72):
        s.win(S,t,1.0,1.3,3.7,'gothic'); s.win(N,t,1.0,1.3,3.7,'gothic')
    s.win(((-14.6,9.2),(-14.6,4.0)),0.5,1.4,0.25,3.1,'gothic')
    s.win(((-14.6,9.2),(-14.6,4.0)),0.32,0.65,4.6,5.3,'disc')
    s.win(((-14.6,9.2),(-14.6,4.0)),0.68,0.65,4.6,5.3,'disc')
    s.win(((U1,V0),(U1,V1)),0.5,1.7,1.4,4.1,'gothic')
    for t in (0.3,0.65):
        s.win(((-0.5,3.5),(-0.5,-3.5)),t,0.85,1.2,3.0,'gothic')
    s.win(((-0.5,-3.5),(2.5,-3.5)),0.5,0.95,0.2,2.6,'door')
    # Stage 3: materials/refinement
    for seg in (((-13.4,7.5),(-11.8,7.5)),((-11.8,5.9),(-13.4,5.9))):
        s.win(seg,0.5,0.8,7.4,8.9,'arch')
    s.column(-12.6,6.7,10.5,11.7,0.045,mat='trim')
    s.box(-13.0,-12.2,6.64,6.76,11.25,11.35,mat='trim')
    s.steps(((-14.6,9.2),(-14.6,4.0)),0.5,w=2.4,top=0.7,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.0m, nave ridge 7.6m, belfry cross ~11.7m from steep-gable form in text; no photos digitized.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
