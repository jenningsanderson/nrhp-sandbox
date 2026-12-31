#!/usr/bin/env python3
"""Justis, Thomas, House (1001 Milltown Rd., Mill Creek Hundred, Wilmington).
Evidence: NPS Text Sec.7 + Photos viewed in cache-NC34. Sec.7: stuccoed stone vernacular Federal, 1804-16 SW section two-story three-bay double-pile side-passage + c.1900 frame Colonial Revival NE wing extending facade to five bays/centre door, three rooms deep forming 1-story rear kitchen wing with large exterior stone chimney. Both stuccoed unified; 9/9 sash paneled shutters first floor, 6/9 louvered second, original six-panel door deep reveal/transom/Federal surround. West endwall windowless 1st/2nd, three small attic windows; rear one window/floor original section. East endwall irregular, Dutch door, three 9/9 second, gable 1/1, full-length screened porch shed roof on four Tuscan columns. Continuous gable roof, endwall chimneys (west interior brick, east exterior brick forward of ridge). Kitchen wing side doors+2/2 windows, west open porch, east gable hood. Photos pp.1 facade NW view,3 door,5 west end viewed.
MATCH: Top candidate kept (score 36.5>=34, name match) over nearer unnamed 1ae981ee (35.2, 4.8 m, 83.9 m2, too small/north) and 3c802b3e (29.2). Footprint u-7..9.5/v-9.6..0.1 main + rear wing u-3.2..4.85/v0.1..5.35 (ANG 35 deg, facade SE); east screened porch restored outside footprint per Sec.7.
Frame u at 35 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Status held, pending independent judge."""
import math, sys
from pathlib import Path
REF="93000989"; NAME="Justis, Thomas, House"; GERS="ae38028d-a3a9-4ee8-8010-23f6c1fb1367"
ANG=35; EAVE=6.8; TOTAL=10.6
WALL=[0.90, 0.87, 0.80, 1]; ROOF=[0.27, 0.26, 0.25, 1]; ACCENT=[0.12, 0.15, 0.13, 1]; TEXTURE="stucco"
ANCHOR=(-75.65833714545455, 39.733968681818176)
FOOTPRINTS=[
 {'gersId': 'ae38028d-a3a9-4ee8-8010-23f6c1fb1367', 'version': 2, 'outline': [[-75.6584015, 39.7339366], [-75.6583398, 39.7338613], [-75.6581829, 39.7339459], [-75.658246, 39.7340181], [-75.6582929, 39.7339944], [-75.6583251, 39.7340325], [-75.6583828, 39.7340047], [-75.6583747, 39.7339913], [-75.6583921, 39.733981], [-75.6583693, 39.7339531], [-75.6584015, 39.7339366]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000ca880b4023ea52c0312b6fa2f1dd4340eea9413d22ea52c068a6c52aefdd434055922bab1fea52c043c472f0f1dd434043aed4b320ea52c006161b4ef4dd4340192c8b7821ea52c03cb94b87f3dd4340b3a899ff21ea52c0bed9e6c6f4dd4340ee8f9cf122ea52c01eceb2ddf3dd4340e240a3cf22ea52c036864a6df3dd4340775c9e1823ea52c05471e316f3dd4340300cfdb822ea52c01fa6d82cf2dd4340ca880b4023ea52c0312b6fa2f1dd4340",-75.65833714545455,39.733968681818176)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-7.2,9.7,-9.8,0.3,0,0.5,mat='trim')
    s.walls(-7.0,9.5,-9.6,0.1,0.3,6.8)  # five-bay main block, two sections unified stucco
    s.roof_gable(-7.0,9.5,-9.6,0.1,6.8,9.8,axis="u",over=0.35)
    s.walls(-3.2,4.85,0.1,5.35,0,3.2)  # 1-story rear kitchen wing
    s.roof_gable(-3.2,4.85,0.1,5.35,3.2,5.0,axis="v",over=0.3)
def openings(s):
    F=((-7.0,-9.6),(9.5,-9.6)); R=((9.5,0.1),(-7.0,0.1))
    W=((-7.0,0.1),(-7.0,-9.6)); E=((9.5,-9.6),(9.5,0.1))
    for t in (0.12,0.31,0.69,0.88): s.win(F,t,1.1,1.35,3.75)  # 9/9 first floor
    s.win(F,0.5,1.15,0.5,3.15,"door")  # centre door at section junction
    for t in (0.12,0.31,0.5,0.69,0.88): s.win(F,t,1.05,4.45,6.25)  # 6/9 second floor
    for t in (0.3,0.5,0.7): s.win(W,t,0.6,7.45,8.35)  # west attic only; blank below
    s.win(E,0.78,1.0,0.5,2.9,"door"); s.win(E,0.58,0.95,1.35,3.4)  # east Dutch door + window
    for t in (0.25,0.5,0.78): s.win(E,t,0.95,4.45,6.25)
    s.win(E,0.5,0.7,7.5,8.5)  # east gable 1/1
    s.win(R,0.82,1.05,1.35,3.75); s.win(R,0.82,0.95,4.45,6.25)  # rear original-section windows
    s.win(R,0.18,0.95,4.45,6.25)
    KE=((4.85,0.1),(4.85,5.35)); KW=((-3.2,5.35),(-3.2,0.1)); KN=((-3.2,5.35),(4.85,5.35))
    s.win(KE,0.55,1.0,0.3,2.6,"door"); s.win(KE,0.25,0.85,1.2,2.7)
    s.win(KW,0.45,1.0,0.3,2.6,"door"); s.win(KW,0.75,0.85,1.2,2.7)
    s.win(KN,0.5,0.85,1.2,2.7)
def refine(s):
    s.band(-7.0,9.5,-9.6,0.1,6.52,6.82,mat='trim',off=0.12)  # box cornice
    s.chimney(-6.45,-4.75,8.4,10.6,w=0.95,mat='roof')  # west interior end chimney
    s.chimney(9.05,-6.6,7.6,10.6,w=0.9,mat='roof')  # east exterior chimney forward of ridge
    s.chimney(1.8,5.15,4.2,6.3,w=1.25,mat='trim')  # kitchen stone chimney, stuccoed
    s.roof_shed_u(9.5,11.05,-9.4,0.0,3.45,2.95,over=0.15)  # east screened porch (outside footprint)
    for v in (-8.8,-5.6,-2.4,0.0): s.column(10.85,v,0,2.95,0.1)
    s.roof_shed_u(-4.35,-3.2,0.4,5.1,2.65,3.15,over=0.12)  # kitchen west open porch
    for v in (0.8,2.7,4.7): s.column(-4.2,v,0,2.65,0.09)
    s.steps(((-7.0,-9.6),(9.5,-9.6)),0.5,w=2.0,top=0.5,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 6.8 m, continuous gable ridge 9.8 m, end chimneys 10.6 m, rear kitchen ridge 5.0 m from Sec.7 two-story form + Photo p.1; Overture height 4.44 m is below eave, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
