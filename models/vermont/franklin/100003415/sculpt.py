#!/usr/bin/env python3
"""Quincy Hotel (100003415), Enosburgh, Franklin County, VT.
Evidence: Three-story south-facing hotel main block, nine symmetrical bays each story, white clapboard lower floors and wood-shingle third story, flat roof/entablature (Section 7).
Evidence: Colonial Revival eight-bay porch + porte-cochere on Tuscan columns, centred single-bay second-story porch, 2/2 windows.
Evidence: Late-19th-century east/west rear additions, west three-story lower roofline; Photos PDF placeholder, photos in Text PDF.
Match: confident: point-in footprint. Chosen 36918aef-f4c8-4e8a-9749-e50603ca8112 score 90.0 dist 0.0m.
Footprint problem: merged main block + additions/porch zone; modelled as main, west addition and east one-story addition
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -8.1 deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (independent judge stage 3, mean 2.60 HELD): eight-bay porch and porte-cochere on Tuscan columns with deck/entablature, centred second-story porch, nine bays, shingle third story band."""
import sys
from pathlib import Path
REF="100003415"; NAME='Quincy Hotel'; GERS="36918aef-f4c8-4e8a-9749-e50603ca8112"
ANG=-8.1; EAVE=10.6; TOTAL=11.4
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.13, 0.17, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-72.80329980833334, 44.90852295833333)
FOOTPRINTS=[
 {'gersId': '36918aef-f4c8-4e8a-9749-e50603ca8112', 'version': 1, 'outline': [[-72.8033496, 44.9086588], [-72.8034398, 44.9086679], [-72.8034589, 44.9085736], [-72.8034757, 44.9085753], [-72.8035013, 44.9084488], [-72.8031848, 44.9084167], [-72.8031828, 44.9084264], [-72.8031216, 44.9084202], [-72.8031087, 44.9084838], [-72.8032081, 44.9084939], [-72.8031975, 44.9085463], [-72.8033689, 44.9085638], [-72.8033496, 44.9086588]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000004dd070146a3352c07e9c7aee4e7446408253c48e6b3352c066b6d03a4f74464087cbe0de6b3352c02601c5234c7446405ea857256c3352c009ba07324c744640c872b7906c3352c0940bdf0c487446403c293861673352c0f3d198ff467446406cadd458673352c05969f7504774464084ad2358663352c04d03f51c4774464084680822663352c010f97832497446407858f2c2673352c0c98e328749744640a7ae7c96673352c06eb3c23e4b744640e70764656a3352c02daa8fd14b7446404dd070146a3352c07e9c7aee4e744640",-72.80329980833334,44.90852295833333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    s.walls(-14.6,10.6,-10.4,3.8,0,10.6)
    s.box(-14.6,10.6,-10.4,3.8,10.6,11.1,mat='roof')
    s.walls(-13.2,-6.0,3.8,14.3,0,9.4)
    s.box(-13.2,-6.0,3.8,14.3,9.4,9.9,mat='roof')
    s.walls(7.6,15.5,-9.3,-2.2,0,3.6)
    s.box(7.6,15.5,-9.3,-2.2,3.6,4.0,mat='roof')
    W(((-14.6,-10.4),(10.6,-10.4)),[0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944],1.05,1.0,3.4,'rect')
    W(((10.6,3.8),(-14.6,3.8)),[0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944],1.05,1.0,3.4,'rect')
    W(((-14.6,3.8),(-14.6,-10.4)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.4,'rect')
    W(((10.6,-10.4),(10.6,3.8)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.4,'rect')
    W(((-14.6,-10.4),(10.6,-10.4)),[0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944],1.05,4.4,7.0,'rect')
    W(((10.6,3.8),(-14.6,3.8)),[0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944],1.05,4.4,7.0,'rect')
    W(((-14.6,3.8),(-14.6,-10.4)),[0.125, 0.375, 0.625, 0.875],1.05,4.4,7.0,'rect')
    W(((10.6,-10.4),(10.6,3.8)),[0.125, 0.375, 0.625, 0.875],1.05,4.4,7.0,'rect')
    W(((-14.6,-10.4),(10.6,-10.4)),[0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944],1.05,7.9,10.2,'rect')
    W(((10.6,3.8),(-14.6,3.8)),[0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944],1.05,7.9,10.2,'rect')
    W(((-14.6,3.8),(-14.6,-10.4)),[0.125, 0.375, 0.625, 0.875],1.05,7.9,10.2,'rect')
    W(((10.6,-10.4),(10.6,3.8)),[0.125, 0.375, 0.625, 0.875],1.05,7.9,10.2,'rect')
    W(((-13.2,3.8),(-6.0,3.8)),[0.167, 0.5, 0.833],1.05,1.0,3.2,'rect')
    W(((-6.0,14.3),(-13.2,14.3)),[0.167, 0.5, 0.833],1.05,1.0,3.2,'rect')
    W(((-13.2,14.3),(-13.2,3.8)),[0.167, 0.5, 0.833],1.05,1.0,3.2,'rect')
    W(((-6.0,3.8),(-6.0,14.3)),[0.167, 0.5, 0.833],1.05,1.0,3.2,'rect')
    W(((-13.2,3.8),(-6.0,3.8)),[0.167, 0.5, 0.833],1.05,4.2,6.6,'rect')
    W(((-6.0,14.3),(-13.2,14.3)),[0.167, 0.5, 0.833],1.05,4.2,6.6,'rect')
    W(((-13.2,14.3),(-13.2,3.8)),[0.167, 0.5, 0.833],1.05,4.2,6.6,'rect')
    W(((-6.0,3.8),(-6.0,14.3)),[0.167, 0.5, 0.833],1.05,4.2,6.6,'rect')
    W(((-13.2,3.8),(-6.0,3.8)),[0.167, 0.5, 0.833],1.05,7.4,9.0,'rect')
    W(((-6.0,14.3),(-13.2,14.3)),[0.167, 0.5, 0.833],1.05,7.4,9.0,'rect')
    W(((-13.2,14.3),(-13.2,3.8)),[0.167, 0.5, 0.833],1.05,7.4,9.0,'rect')
    W(((-6.0,3.8),(-6.0,14.3)),[0.167, 0.5, 0.833],1.05,7.4,9.0,'rect')
    W(((7.6,-9.3),(15.5,-9.3)),[0.167, 0.5, 0.833],1.05,0.8,3.1,'rect')
    W(((15.5,-2.2),(7.6,-2.2)),[0.167, 0.5, 0.833],1.05,0.8,3.1,'rect')
    W(((7.6,-2.2),(7.6,-9.3)),[0.25, 0.75],1.05,0.8,3.1,'rect')
    W(((15.5,-9.3),(15.5,-2.2)),[0.25, 0.75],1.05,0.8,3.1,'rect')
    s.win(((-14.6,-10.4),(10.6,-10.4)),0.5,1.25,0.25,2.85,'door')
    # Colonial Revival porch + porte-cochere: deck, Tuscan columns, entablature
    s.box(-14.6,10.6,-12.5,-10.4,0,0.45,mat='trim')  # porch deck (main block width)
    s.box(-14.6,10.6,-12.5,-10.4,3.35,3.72,mat='roof')
    s.box(-14.6,10.6,-12.62,-12.3,3.0,3.38,mat='trim')  # entablature/frieze
    for u in (-13.9,-10.4,-6.9,-3.4,0.1,3.6,7.1,10.0): s.column(u,-12.2,0.45,3.35,r=0.17)  # eight bays
    s.box(-2.6,2.6,-14.6,-12.5,0,0.45,mat='trim'); s.box(-2.6,2.6,-14.6,-12.5,3.35,3.72,mat='roof')  # porte-cochere
    for u,v in ((-2.3,-14.3),(2.3,-14.3)): s.column(u,v,0.45,3.35,r=0.17)
    # centred single-bay second-story porch
    s.box(-1.9,1.9,-12.4,-10.4,3.72,4.0,mat='trim')
    for u in (-1.6,1.6): s.column(u,-12.15,4.0,6.75,r=0.14)
    s.box(-1.9,1.9,-12.4,-10.4,6.75,7.1,mat='roof'); s.rail(((-1.8,-12.3),(1.8,-12.3)),4.0,4.9,n=9)
    s.band(-14.6,10.6,-10.4,3.8,7.25,7.65,mat='trim',off=0.09); s.band(-14.6,10.6,-10.4,3.8,10.15,10.65,mat='trim',off=0.11); s.chimney(-10,8,9.7,11.4,w=0.8,mat='wall')
    s.band(-14.6,10.6,-10.4,3.8,7.65,7.9,mat='roof',off=0.07)  # wood-shingle third story, lower edge
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.6m/flat 11.1m; Overture height 11.1m agrees.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
