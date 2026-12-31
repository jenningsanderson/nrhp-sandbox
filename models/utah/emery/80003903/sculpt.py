#!/usr/bin/env python3
"""Emery LDS Church (Off UT 10, Emery).
Evidence: Emery LDS Church: wood-frame clapboard structure lined with adobe brick on stone foundation, main facade east with tower and belfry covered with Mansard roof and metal/wood railing, secondary gables north and south with shingle siding, small bishop's office projecting west, dimensions 36'5" x 84 ft, tall narrow windows.
MATCH: Score 40.0 with margin, 0.0 m, 266 m2, 22.1x12.1 m vs nomination 11.1x25.6 m (284 m2); convergent.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow documented bay rhythm;
gaps/inference labelled in Evidence.
Stage 5 fix round (judge HELD): see README stage-5 note."""
import math, sys
from pathlib import Path
REF="80003903"; NAME='Emery LDS Church'; GERS="dbb79fcc-9c39-4c45-88d3-9a74802647da"
ANG=0; EAVE=5.2; TOTAL=14.4
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.38, 0.33, 0.3, 1]; ACCENT=[0.55, 0.48, 0.4, 1]; TEXTURE="clapboard"
ANCHOR=(-111.247324875, 38.92426435)
FOOTPRINTS=[
 {'gersId': 'dbb79fcc-9c39-4c45-88d3-9a74802647da', 'version': 5, 'outline': [[-111.2471974, 38.9243189], [-111.2474523, 38.9243189], [-111.2474524, 38.9242098], [-111.2471974, 38.9242098], [-111.2471974, 38.9243189]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000002a0b15d2cf5bc09049eb14507643407bf42b42d6cf5bc09049eb145076434045549742d6cf5bc044d2b8814c764340002a0b15d2cf5bc044d2b8814c764340002a0b15d2cf5bc09049eb1450764340",-111.247324875,38.92426435)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-11.0442,11.0399,-6.03,6.03,0,0.65,mat='trim')  # stone foundation
    s.walls(-8.8442,8.6399,-5.63,5.63,0.65,5.2)  # main hall
    s.roof_gable(-8.8442,8.6399,-5.63,5.63,5.2,8.4,axis='u',over=0.5)  # ridge E-W
    s.walls(8.75,10.75,-1.6,1.6,0.65,10.2)  # east tower, raised/narrowed
    s.pyramid(9.75,0,1.45,1.95,10.2,11.6)  # Mansard tower roof
    s.walls(9.15,10.35,-1.05,1.05,11.6,13.0); s.pyramid(9.75,0,0.95,1.4,13.0,14.4)  # belfry + cap
    s.walls(-10.8442,-8.8442,-2.2,2.2,0.65,3.6); s.roof_gable(-10.8442,-8.8442,-2.2,2.2,3.6,5.2,axis='u',over=0.35)  # west bishop office
    s.roof_gable(-3.5,3.5,5.63,6.93,5.2,7.2,axis='v',over=0.35); s.roof_gable(-3.5,3.5,-6.93,-5.63,5.2,7.2,axis='v',over=0.35)  # secondary N/S gables
    W((10.75,-1.6),(10.75,1.6),[0.5],1.25,0.65,3.4,'door'); W((10.75,-1.6),(10.75,1.6),[0.5],0.9,5.2,8.6,'arch')  # tower door/tall window
    for t in (0.12,0.31,0.5,0.69,0.88): W((-8.8442,5.63),(8.6399,5.63),[t],0.85,1.4,4.6,'arch'); W((-8.8442,-5.63),(8.6399,-5.63),[t],0.85,1.4,4.6,'arch')  # five tall narrow side windows each side
    W((10.35,-1.05),(10.35,1.05),[0.5],0.8,11.85,12.85,'arch'); W((9.15,1.05),(10.35,1.05),[0.5],0.8,11.85,12.85,'arch'); W((9.15,-1.05),(10.35,-1.05),[0.5],0.8,11.85,12.85,'arch')  # belfry openings three faces
    s.band(8.75,10.75,-1.6,1.6,9.9,10.22,mat='trim',off=0.12); s.rail(((10.85,-1.7),(10.85,1.7)),10.25,11.0,n=6); s.rail(((8.65,1.7),(10.85,1.7)),10.25,11.0,n=5)  # tower cornice + railing
    s.band(-8.8442,8.6399,-5.63,5.63,4.95,5.22,mat='trim',off=0.08)
    s.steps(((10.75,-1.6),(10.75,1.6)),0.5,w=1.8,top=0.65,n=3)
    s.walls(-3.5,3.5,5.63,6.55,0.65,5.2,mat='roof'); s.walls(-3.5,3.5,-6.55,-5.63,0.65,5.2,mat='roof')  # shingle-sided secondary N/S gable projections
    W((-10.8442,-2.2),(-10.8442,2.2),[0.5],0.95,1.4,3.2)  # bishop's office west window
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.2/ridge 8.4/tower 13.2 m photo proportion; Overture 4.0 m ML rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
