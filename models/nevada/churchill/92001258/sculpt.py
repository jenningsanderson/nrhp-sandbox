#!/usr/bin/env python3
"""Churchill County Courthouse (10 Williams St., Fallon).
Evidence: Churchill County Courthouse (1903, Ben Leon), 10 Williams St, Fallon. Evidence: NPS Text Section 7 + Photos pp.1-2 viewed (1987 looking SW). Two-story frame Neo-classical, N-S longitudinal axis, north terminus of main street, monumental pedimented portico paired Ionic columns, second-floor porch/balustrade, hipped asphalt roof, hipped cupola with stylized fanlights centrally above portico, pediment inscribed CHURCHILL 1903 (lettering not modelled), extended eave simple board cornice, three-bay weatherboard walls cornerboards, 1/1 double-hung simple surrounds projecting sills, masonry foundation. Fire/telephone/search-rescue buildings on parcel NOT modelled.
MATCH: REASSIGNED by name: candidates at NRHP point (59a8a146 459 m2 score 33.9 etc., ~390 m W) rejected - point is offset west toward county admin complex; chosen 17e6a3ff named 'Churchill County Courthouse' (709 m2, 24.9x28.6 m rectangle) from jail-record candidate list, adjacent east of jail parcel per both nominations. Duplicate check: not used by any other model. Anchor unverified, identity flagged.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="92001258"; NAME="Churchill County Courthouse"; GERS="17e6a3ff-7a24-4768-b320-3191df7a3f2a"
ANG=0; EAVE=7.4; TOTAL=13.2
WALL=[0.94, 0.92, 0.88, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.3, 0.28, 0.26, 1]; TEXTURE="clapboard"
ANCHOR=(-118.77739235, 39.475553000000005)
FOOTPRINTS=[
 {'gersId': '17e6a3ff-7a24-4768-b320-3191df7a3f2a', 'version': 2, 'outline': [[-118.7772475, 39.4756815], [-118.7775345, 39.4756833], [-118.7775372, 39.4754245], [-118.7772502, 39.4754227], [-118.7772475, 39.4756815]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000075594c6cbeb15dc0f7e7a221e3bc4340c0401020c3b15dc06e60bc30e3bc4340195b632bc3b15dc0cc9bc3b5dabc4340ce739f77beb15dc05523aaa6dabc434075594c6cbeb15dc0f7e7a221e3bc4340",-118.77739235,39.475553000000005)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-12.4,12.4,-14.4,14.4,0,0.8,mat='trim')  # masonry foundation
    s.walls(-9,9,-11,10,0.8,7.4)  # main block shrunk inside oversize rectangle, front south -v
    s.roof_hip(-9,9,-11,10,7.4,10.0,6.5,over=0.65)
    # stage-5: open monumental portico (no solid sides); paired columns below
    s.roof_gable(-7.5,7.5,-14.8,-10.5,7.65,10.4,axis='v',over=0.5)  # pediment
    s.box(-7.5,7.5,-14.75,-10.9,7.15,7.68,mat='trim')  # portico entablature
    for u in (-6.4,-5.2,-0.6,0.6,5.2,6.4): s.column(u,-14.25,0.8,7.15,0.3); s.box(u-0.42,u+0.42,-14.67,-13.83,6.82,7.16,mat='trim')  # paired Ionic columns + capitals
    W((-7,-11),(7,-11),[0.5],1.9,0.85,3.6,'door'); W((-7,-11),(7,-11),[0.5],1.7,4.6,7.0,'arch')
    W((-9,-11),(9,-11),[0.1,0.9],1.15,1.6,3.9); W((-9,-11),(9,-11),[0.1,0.9],1.15,4.7,6.9)  # three-bay front
    W((-9,10),(-9,-11),[0.18,0.42,0.66,0.88],1.15,1.6,3.9); W((-9,10),(-9,-11),[0.18,0.42,0.66,0.88],1.15,4.7,6.9)
    W((9,-11),(9,10),[0.18,0.42,0.66,0.88],1.15,1.6,3.9); W((9,-11),(9,10),[0.18,0.42,0.66,0.88],1.15,4.7,6.9)
    W((-9,10),(9,10),[0.25,0.5,0.75],1.15,1.6,3.9); W((-9,10),(9,10),[0.25,0.5,0.75],1.15,4.7,6.9)
    s.box(-6.9,6.9,-14.5,-11.0,3.95,4.25,mat='trim')  # second-floor porch deck
    s.rail(((-6.8,-14.25),(6.8,-14.25)),4.25,5.2,n=18)
    s.box(-3.4,3.4,-14.95,-14.7,8.3,9.5,mat='trim')  # pediment inscription panel, lettering not modelled
    s.box(-2.9,2.9,-8.6,-3.4,9.55,10.05,mat='trim')  # cupola drum above portico
    s.walls(-2.6,2.6,-8.3,-3.7,10.0,12.05)  # raised cupola
    s.roof_hip(-2.6,2.6,-8.3,-3.7,12.05,13.2,1.6,over=0.45)
    W((-2.6,-8.3),(2.6,-8.3),[0.28,0.72],1.15,10.35,11.85,'arch')  # cupola fanlights
    W((-2.6,-3.7),(-2.6,-8.3),[0.5],1.3,10.35,11.85,'arch'); W((2.6,-8.3),(2.6,-3.7),[0.5],1.3,10.35,11.85,'arch')
    s.band(-9,9,-11,10,7.05,7.4,mat='trim',off=0.1)
    s.steps(((-7,-14.4),(7,-14.4)),0.5,w=3.0,top=0.8,n=4)
    # stage-5: cornerboards, portico side rails, cupola cornice
    for u in (-9,9): s.box(u-0.16,u+0.16,-11.16,-10.84,0.8,7.4,mat='trim')
    s.rail(((-6.85,-14.25),(-6.85,-11.1)),4.25,5.2,n=6); s.rail(((6.85,-11.1),(6.85,-14.25)),4.25,5.2,n=6)
    s.band(-2.6,2.6,-8.3,-3.7,11.8,12.08,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4/pediment 10.4, cupola top 13.2 m from 1987 photo proportion (two stories+portico+cupola).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
