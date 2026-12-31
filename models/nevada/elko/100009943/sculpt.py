#!/usr/bin/env python3
"""El Rancho Hotel and Casino (1949), 1629 Lake Ave, Wells.
Evidence: NPS Text/Photos NOT digitized (PNG placeholder both); substitute
nomination PDF via Nevada museums/SHPO (nvmuseums.org El-Rancho-reduced.pdf)
Section 7 + exterior Photos 0001-0003 viewed. Two-story brick commercial
building, storefront row first floor, double-hung/single-hung second floor,
brick belt/soldier courses, concrete aggregate panels between second-floor
windows with tan insets above, flat asphalt roof below brick parapet with
concrete cap, front (SE, Lake Ave) three bays: southern larger bay two small
storefronts + original overhead metal awning/sign 'El Rancho Hotel Bar &
Casino', centre bay two large storefront windows flanking main entrance,
northern bay three large storefront windows, transoms over centre/north
storefronts, paneled bulkheads, wood pilasters; second floor asymmetrical
windows/panels per bay; NE elevation five standard + two narrow second-floor
windows, first-floor exit/kitchen doors; SW two second-floor windows, NW rear
three + three boarded; large two-sided neon roof sign at SE corner (horse
with two riders, 'El Rancho Hotel / Cafe Bar Casino') — sign panels modelled,
horse/lettering not.
Match: 846a4b8a point-in-footprint, 755.8 m2, 34.4x21.9 m, score 103.
Frame u=NE along front, v=NW; front -v, southern bay -u.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100009943"; NAME="El Rancho Hotel and Casino"; GERS="846a4b8a-86fd-4501-b5d4-baa4adfc7c66"
ANG=43; EAVE=7.8; TOTAL=11.4
WALL=[0.62, 0.32, 0.24, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-114.96482455, 41.112045625)
FOOTPRINTS=[
 {'gersId': '846a4b8a-86fd-4501-b5d4-baa4adfc7c66', 'version': 1, 'outline': [[-114.9647654, 41.1122237], [-114.9650637, 41.1120107], [-114.9648837, 41.1118676], [-114.9645854, 41.1120805], [-114.9647654, 41.1122237]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000fe5360b7bebd5cc006aba0585d8e4440a283899ac3bd5cc0aaa6da5d568e444062fc8fa7c0bd5cc0b2bd71ad518e4440becc66c4bbbd5cc0790261a7588e4440fe5360b7bebd5cc006aba0585d8e4440",-114.96482455,41.112045625)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.walls(-17.2,17.2,-11,11,0,7.8)
    s.box(-17.2,17.2,-11,11,7.55,7.95,mat='roof')  # flat roof behind parapet
    s.band(-17.2,17.2,-11,11,7.8,8.25,mat='wall',off=0.12)  # brick parapet
    W((-5.5,-11),(5.5,-11),[0.18,0.82],3.4,0.7,3.3); W((-5.5,-11),(5.5,-11),[0.5],1.7,0.1,3.1,'door')  # centre bay storefronts+entry
    W((5.5,-11),(17.2,-11),[0.18,0.5,0.82],2.8,0.7,3.3)  # northern bay three storefronts
    W((-17.2,-11),(-5.5,-11),[0.22,0.72],2.6,0.7,3.1); W((-17.2,-11),(-5.5,-11),[0.45,0.92],1.0,0.1,2.9,'door')  # southern small storefronts
    W((-16,-11),(16,-11),[0.08,0.2,0.34,0.5,0.64,0.78,0.92],1.15,4.7,6.6)  # second-floor front windows
    W((17.2,-11),(17.2,11),[0.18,0.36,0.54,0.72,0.88],1.15,4.7,6.6)  # NE side second floor
    W((17.2,-11),(17.2,11),[0.35,0.8],1.0,0.1,2.7,'door')  # NE exit/kitchen doors
    W((-17.2,11),(-17.2,-11),[0.35,0.65],1.15,4.7,6.6)  # SW two windows
    W((17.2,11),(-17.2,11),[0.15,0.3,0.45,0.62,0.76,0.9],1.15,4.7,6.6)  # rear windows/boarded
    s.band(-17.2,17.2,-11,11,4.45,4.65,mat='trim',off=0.06); s.band(-17.2,17.2,-11,11,6.85,7.05,mat='trim',off=0.06)  # soldier/belt courses
    for u in (-13.5,-9.5,-2,2,8.5,13.5): s.box(u-0.75,u+0.75,-11.16,-11.02,4.7,6.6,mat='trim')  # concrete aggregate panels
    s.box(-17.2,-5.5,-12.3,-11,3.35,3.55,mat='accent')  # southern metal awning
    s.box(-17.2,-5.5,-12.35,-12.2,3.55,4.25,mat='trim')  # awning sign band (lettering not modelled)
    s.box(-16.8,-11.2,-10.6,-10.35,8.6,11.3,mat='accent')  # rooftop neon sign panel, front
    s.box(-16.9,-16.65,-10.6,-5.2,8.6,11.3,mat='accent')  # rooftop sign panel, side (two-sided SE corner)
    s.column(-16.4,-10.4,8.25,8.7,0.09); s.column(-11.6,-10.4,8.25,8.7,0.09)  # sign supports; horse/lettering not modelled
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave/parapet 7.8 m two-story commercial from substitute Photos 0001-0003; total 11.4 m includes rooftop neon sign panels.",photo_credit="Substitute nomination PDF (Nevada SHPO/museums), NPS not digitized")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
