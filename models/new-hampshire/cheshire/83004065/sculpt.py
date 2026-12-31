#!/usr/bin/env python3
"""Piper, Rufus, Homestead (83004065), Pierce Rd., Dublin.
Evidence read/viewed: NPS nomination Text (Dublin MRA inventory form) + Photos PDF, cache-cheshire-7. Handsome white frame extended-plan farmhouse in 4 sections: nearest road a 2.5-story central-chimney 2-bay Federal front block (1832) with elliptical fan above doorway and sidelights, connected to shingled barn by long 1.5-story dormered ell (1817 original farmhouse) and 1-story addition; 6/6 windows predominate, ell narrow 9/6. Photo 1 viewed: tall white gable-front block right with dark shutters, lower ell/additions extending left to barn.
MATCH: Chosen f53ed21d v4 score30.1 dist9.9m area73.5m2 height7.74m. Duplicate NRHP point shared with 83004067 Solomon Piper: assignment by form/height convergence - this tall 8.2x11.0m footprint is the 2.5-story Rufus front block; ell/barn are the separate neighbouring footprint 51ce87bd, flagged not modelled here (matched building only). Assumptive identity_held due duplicate point. Anchor = footprint ring vertex-mean, never NRHP point [-72.00098767099996, 42.87281672600005].
Frame: u east, v north (ANG=0), explicit dimensions inside footprint outline.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83004065"; NAME="Piper, Rufus, Homestead"; GERS="f53ed21d-ad35-476e-b1b0-cb995990adfe"
ANG=0.0; EAVE=6.0; TOTAL=8.8
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.28, 0.27, 0.26, 1]; ACCENT=[0.12, 0.14, 0.13, 1]; TEXTURE="clapboard"
ANCHOR=(-72.0011291, 42.8727133)
FOOTPRINTS=[{'gersId': 'f53ed21d-ad35-476e-b1b0-cb995990adfe', 'version': 4, 'outline': [[-72.0010788, 42.8727567], [-72.0011664, 42.8727633], [-72.0011795, 42.87267], [-72.0010919, 42.8726634], [-72.0010788, 42.8727567]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000003aed0ac110052c0b4eed57db66f4540a9763c1c130052c0145333b5b66f45403e7b2e53130052c0a4198ba6b36f454098b2c2e3110052c045b52d6fb36f454003aed0ac110052c0b4eed57db66f4540",-72.0011291,42.8727133)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-3.6,3.6,-5.0,5.0,0,EAVE)  # 1832 front block only; ell/barn separate footprint
    s.roof_gable(-3.6,3.6,-5.0,5.0,EAVE,TOTAL,axis='v',over=0.35)
    F=((-3.6,-5.0),(3.6,-5.0))  # 2-bay Federal front
    s.win(F,0.30,1.2,0.15,2.9,'door'); s.win(F,0.30,0.9,3.9,5.7)
    s.win(F,0.72,1.0,1.0,2.9); s.win(F,0.72,1.0,3.9,5.7)
    s.win(F,0.51,0.75,6.7,8.0)  # gable window
    for seg in (((-3.6,5.0),(-3.6,-5.0)),((3.6,-5.0),(3.6,5.0))):
        for t in (0.22,0.5,0.78): s.win(seg,t,0.95,1.0,2.9); s.win(seg,t,0.95,3.9,5.7)
    Bk=((3.6,5.0),(-3.6,5.0)); s.win(Bk,0.35,0.95,1.0,2.9); s.win(Bk,0.65,0.95,3.9,5.7)
    s.chimney(0.0,0.4,7.8,9.5,w=0.95,mat='roof')  # central brick chimney, dark masonry not white
    s.band(-3.6,3.6,-5.0,5.0,5.7,6.0,mat='trim',off=0.08)
    for u in (-1.44,1.44):  # dark shutters flanking front windows (photo)
        for h0,h1 in ((1.0,2.9),(3.9,5.7)):
            s.box(u-0.78,u-0.55,-5.18,-5.02,h0,h1,mat='accent'); s.box(u+0.55,u+0.78,-5.18,-5.02,h0,h1,mat='accent')
    # elliptical fanlight over door + sidelights + pilastered surround
    s.win(F,0.30,1.15,2.95,3.65,'arch')
    s.win(F,0.155,0.42,0.55,2.9); s.win(F,0.445,0.42,0.55,2.9)  # sidelights
    s.box(-2.35,-2.15,-5.2,-5.0,0.15,3.7,mat='trim'); s.box(-0.55,-0.35,-5.2,-5.0,0.15,3.7,mat='trim')
    s.box(-2.4,-0.3,-5.22,-5.0,3.7,3.92,mat='trim')  # surround entablature
    for u in (-3.55,3.55): s.box(u-0.14,u+0.14,-5.16,-5.0,0.2,5.7,mat='trim')  # corner pilasters
    s.steps(F,0.30,w=1.9,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 8.8m from 2.5-story form + photo (Overture height 7.74m consistent, not used directly).",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
