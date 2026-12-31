#!/usr/bin/env python3
"""LDS Moapa Stake Office Building (161 W. Virginia St., Overton).
Evidence: LDS Moapa Stake Office Building / Virmoa Maternity Hospital (1917-19). NPS Text Section 7 + Photos 1-3 viewed: rectangular symmetrical 36x24 ft, cobble/cement foundation, low-pitched side-gabled composition-shingle roof, gable ends rise above roofline as shallow capped parapets, chimneys centred on each gable wall, split-face cement block painted white, front facade four 1/1 double-hung windows two each side of entry with sidelights/transom, east/west elevations two windows either side of chimney, rear three windows + back door.
MATCH: ACCEPT top: score 90.0, point-in-footprint, 88.7 m2 (11x8 m) converges with documented 36x24 ft; margin 66.3 over next. Name in Overture is the current Daughters of Utah Pioneers Museum use.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="02000819"; NAME='LDS Moapa Stake Office Building'; GERS="10d92500-4a2e-4844-9803-7691292213e4"
ANG=0; EAVE=3.4; TOTAL=4.6
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.35, 0.32, 0.3, 1]; ACCENT=[0.25, 0.23, 0.2, 1]; TEXTURE="ashlar"
ANCHOR=(-114.444352925, 36.54031165)
FOOTPRINTS=[
 {'gersId': '10d92500-4a2e-4844-9803-7691292213e4', 'version': 2, 'outline': [[-114.4442915, 36.5403478], [-114.4444137, 36.5403485], [-114.4444144, 36.5402755], [-114.4442921, 36.5402748], [-114.4442915, 36.5403478]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000003999d456f9c5cc097bbe01d2a4542403dd92846719c5cc0a9f8bf232a454240c6771849719c5cc03faa61bf27454240c1d721486f9c5cc02d6d82b92745424003999d456f9c5cc097bbe01d2a454240",-114.444352925,36.54031165)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-5.6,5.6,-4.1,4.1,0,0.45,mat='trim')
    s.walls(-5.4,5.4,-3.9,3.9,0.45,3.4)
    s.roof_gable(-5.4,5.4,-3.9,3.9,3.4,4.35,axis='u',over=0.35)
    s.walls(-5.55,-5.35,-3.9,3.9,3.4,4.15,sides='EW')  # gable parapet W
    s.walls(5.35,5.55,-3.9,3.9,3.4,4.15,sides='EW')  # gable parapet E
    W((-5.4,-3.9),(5.4,-3.9),[0.14,0.32,0.68,0.86],0.95,1.15,2.75)
    W((-5.4,-3.9),(5.4,-3.9),[0.5],1.15,0.45,2.75,'door')
    W((-5.4,3.9),(5.4,3.9),[0.2,0.5,0.8],0.95,1.15,2.75)
    W((-5.4,3.9),(5.4,3.9),[0.36],0.95,0.45,2.6,'door')
    W((5.4,-3.9),(5.4,3.9),[0.22,0.78],0.95,1.15,2.75)
    W((-5.4,3.9),(-5.4,-3.9),[0.22,0.78],0.95,1.15,2.75)
    s.chimney(-5.45,0,3.9,4.6,0.75); s.chimney(5.45,0,3.9,4.6,0.75)
    s.band(-5.4,5.4,-3.9,3.9,3.18,3.4,mat='trim',off=0.06)
    s.steps(((-5.4,-3.9),(5.4,-3.9)),0.5,w=1.8,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.4 m, parapet/chimney top 4.6 m from photo proportion (one story, gable parapets); Overture height 3.23 m consistent.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
