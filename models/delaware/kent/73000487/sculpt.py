#!/usr/bin/env python3
"""Eden Hill (W end of Water St., Dover). Evidence: NPS Text Sec.7 + Photos pp.1-2 viewed (single front view from east). Sec.7: two principal sections - double-pile side-hall structure to south, lower two-room section to north, small mid-19th-c. office adjoining dining room to north; stuccoed facade faces east, division between three-bay south section and two-bay north portion discernible, entry in center bay with reeded entablature, box cornice across frontage, water-table evidence on north section; west rear wall brick three-course English bond with box cornice and two doors; south gable wall dominated by two chimneys, attic window and two second-story windows, two doors to garden. Photo: white stucco, dark shutters, south block left with entry, north block right slightly lower/projecting, small gabled office appendage at north end, two tall chimneys.
MATCH: Top candidate score 38.4, dist 1.6 m, area 203.7 m2; footprint in facade frame is a clean two-depth plan (south section shallower to rear, north section deeper) matching the two-section description. Eden Hill Medical Center candidate (148 m, 4584 m2) rejected by size/use. East facade modelled on v-min edge, south gable at u-min. Anchor unverified.
Frame u at 110 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="73000487"; NAME="Eden Hill"; GERS="eb700c2d-0076-4060-b43a-b613a88b5249"
ANG=110; EAVE=6.8; TOTAL=11.4
WALL=[0.88, 0.85, 0.79, 1]; ROOF=[0.3, 0.29, 0.3, 1]; ACCENT=[0.12, 0.13, 0.15, 1]; TEXTURE="stucco"
ANCHOR=(-75.53676156666667, 39.15165943333333)
FOOTPRINTS=[
 {'gersId': 'eb700c2d-0076-4060-b43a-b613a88b5249', 'version': 2, 'outline': [[-75.53679, 39.151654], [-75.5367563, 39.1515815], [-75.5366375, 39.1516148], [-75.5367018, 39.151753], [-75.5368572, 39.1517095], [-75.5368266, 39.1516438], [-75.53679, 39.151654]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000700000078b471c45ae252c05f27f56569934340019b18375ae252c0dd96c80567934340a913d04458e252c077cb1f1d6893434014ad815259e252c0f2086ea46c934340d1274dde5be252c00b7f86376b934340dda7f45d5be252c012d264106993434078b471c45ae252c05f27f56569934340",-75.53676156666667,39.15165943333333)
T,_th=uv_transform(ANG)

def massing(s):
    # u: south->north along east facade (v=-8.4); v increases to rear (west)
    s.box(-8.3,0.3,-8.5,2.6,0,0.45,mat='trim'); s.box(0.1,8.0,-8.5,6.0,0,0.45,mat='trim')
    s.walls(-8.2,0.2,-8.3,2.4,0,6.8)                   # south double-pile section, 3 bays
    s.roof_gable(-8.2,0.2,-8.3,2.4,6.8,10.8,axis="u",over=0.32)  # stage5: steepened to photo pitch
    s.walls(0.2,7.9,-8.3,5.8,0,6.0)                    # lower north section, 2 bays, deeper to rear
    s.roof_gable(0.2,7.9,-8.3,5.8,6.0,10.0,axis="u",over=0.32)  # stage5: steepened; deep north plan kept, ridge step at junction
    s.walls(6.4,7.9,-9.5,-8.3,0,2.9)                   # small north office appendage (photo, projects east)
    s.roof_gable(6.4,7.9,-9.5,-8.3,2.9,4.1,axis="v",over=0.18)
def openings(s):
    E=((-8.2,-8.3),(7.9,-8.3))                          # east stucco facade, 5 bays
    for u in (-6.8,-4.0,-1.2,2.4,5.6):
        s.win(E,(u+8.2)/16.1,1.05,3.9,6.1 if u<0 else 5.5)
    for u in (-6.8,-1.2,2.4,5.6): s.win(E,(u+8.2)/16.1,1.05,1.2,3.4)
    s.win(E,(-4.0+8.2)/16.1,1.2,0.45,3.3,"door")        # entry, center bay of south section
    s.win(((-8.2,-8.3),(-8.2,2.4)),0.5,0.8,7.5,8.9)     # south attic window
    for t in (0.28,0.72):
        s.win(((-8.2,-8.3),(-8.2,2.4)),t,0.95,4.0,6.0)  # south gable second-story windows
        s.win(((-8.2,-8.3),(-8.2,2.4)),t,1.05,0.4,2.9,"door")  # two garden doors
    W=((7.9,5.8),(0.2,5.8)); W2=((0.2,2.4),(-8.2,2.4))  # west rear brick wall
    for t in (0.25,0.65): s.win(W,t,0.95,1.2,3.3); s.win(W,t,0.95,3.9,5.5)
    s.win(W,0.88,1.1,0.4,3.0,"door")
    for t in (0.3,0.7): s.win(W2,t,0.95,1.2,3.4); s.win(W2,t,0.95,4.0,6.1)
    s.win(W2,0.5,1.1,0.4,3.0,"door")                    # second rear door
    N=((7.9,-8.3),(7.9,5.8))
    for t in (0.25,0.55): s.win(N,t,0.95,1.2,3.3); s.win(N,t,0.95,3.8,5.4)
    s.win(((6.4,-9.5),(7.9,-9.5)),0.5,0.7,0.9,2.4)      # office window
def refine(s):
    s.seg((7.9,5.8),(0.2,5.8),0,6.0,mat='accent',off=0.03)       # rear brick, north segment
    s.seg((0.2,2.4),(-8.2,2.4),0,6.8,mat='accent',off=0.03)      # rear brick, south segment (stage5)
    s.band(-8.2,0.2,-8.3,2.4,6.45,6.8,mat='trim',off=0.09)       # box cornice, south
    s.band(0.2,7.9,-8.3,5.8,5.68,6.0,mat='trim',off=0.09)        # box cornice, north
    s.band(0.2,7.9,-8.3,5.8,0.75,0.92,mat='trim',off=0.07)       # water table, north section
    for u in (-6.8,-4.0,-1.2,2.4,5.6):                            # dark shutters, east facade
        for h0,h1 in ((1.2,3.4),(3.9,6.0)):
            if u==-4.0 and h0<2: continue
            s.box(u-0.82,u-0.56,-8.48,-8.28,h0,h1,mat='accent'); s.box(u+0.56,u+0.82,-8.48,-8.28,h0,h1,mat='accent')
    s.box(-4.85,-3.15,-8.55,-8.25,3.3,3.62,mat='trim')            # reeded entablature over entry
    s.chimney(-7.7,-6.4,8.4,11.4,w=0.95); s.chimney(-7.7,0.6,8.4,11.4,w=0.95)  # two south-gable chimneys
    s.chimney(7.3,-1.2,8.0,10.7,w=0.9)                             # north chimney (photo)
    s.steps(((-8.2,-8.3),(7.9,-8.3)),(-4.0+8.2)/16.1,w=2.0,top=0.45,n=3)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage5 steepened roofs: south eave 6.8/ridge 10.8 m, lower north eave 6.0/ridge 10.0 m (Photo front-from-east proportions, two stories each). Overture height 5.32 m is below eaves, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
