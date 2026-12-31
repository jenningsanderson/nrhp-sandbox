#!/usr/bin/env python3
"""Lyman, William and Julia, House (191 S. Main St., Parowan).
Evidence: Lyman House c.1895, 191 S Main, Parowan: 1.5-story painted soft-fired brick Victorian Eclectic central-passage house, 14in brick walls, west 3-bay symmetrical facade, gable roof with N/S gable ends, cornice returns/dentils, 3 gable dormers with Gothic bargeboards, 2 corbelled chimneys on ridge, central rebuilt 2-story west porch (Ionic columns, balustrade), single-story south bay with flat roof/balustrade, rear (east) 1.5-story L addition + 1-story shed kitchen. Text Section 7 + Photos pp.1-8 viewed.
MATCH: Nearest candidate c30d43ff (7.2 m, score 32.8, 143 m2) chosen over near-tied 45605969 south (7.7 m, 32.3, plain rectangle): chosen irregular outline has east rear ell/bay protrusion matching Section 7 rear L addition and south bay, west edge aligned to Main St. Margin tiny, anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF='00000355'; NAME='Lyman, William and Julia, House'; GERS='c30d43ff-914f-4ae6-8821-5dc47df9308c'
ANG=0; EAVE=4.6; TOTAL=7.2
WALL=[0.92, 0.9, 0.86, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.25, 0.25, 0.25, 1]; TEXTURE='brick'
ANCHOR=(-112.82712345, 37.839473733333335)
FOOTPRINTS=[
 {'gersId': 'c30d43ff-914f-4ae6-8821-5dc47df9308c', 'version': 3, 'outline': [[-112.8270701, 37.83951], [-112.8271173, 37.8395098], [-112.8271171, 37.8394885], [-112.8272076, 37.8394881], [-112.8272075, 37.8394796], [-112.8272292, 37.8394795], [-112.8272288, 37.8394086], [-112.8270679, 37.8394093], [-112.8270682, 37.8394508], [-112.8270486, 37.8394509], [-112.827049, 37.8395049], [-112.8270701, 37.8395048], [-112.8270701, 37.83951]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
# Panelised walls: single-quad walls overpaint openings in painter renders and read as blank.
install_panelization(Builder,[True,1.6])
PTS=footprint_from_wkb('0103000000010000000d000000f7bf6db7ee345cc01d554d1075eb42402c5d667def345cc0f4d59f0e75eb4240979d8f7cef345cc01e6ff25b74eb42402b4025f8f0345cc0ca70975874eb424061e0b9f7f0345cc05fd4491174eb4240f612be52f1345cc0cb14731074eb4240cc931051f1345cc0967db2bd71eb4240928433aeee345cc0a8ba91c371eb4240f1a375afee345cc0ef4cb21f73eb4240f74c405dee345cc0840c892073eb424021cced5eee345cc0772a85e574eb4240f7bf6db7ee345cc0e26aaee474eb4240f7bf6db7ee345cc01d554d1075eb4240',-112.82712345,37.839473733333335)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)

    s.box(-9.6,5.2,-7.5,1.9,0,0.6,mat='trim')
    s.walls(-9.3,4.9,-7.2,1.6,0.6,4.6)
    s.roof_gable(-9.3,4.9,-7.2,1.6,4.6,7.0,axis='v',over=0.45)
    s.walls(4.9,6.6,-2.5,3.4,0.6,3.8)
    s.roof_gable(4.9,6.6,-2.5,3.4,3.8,5.4,axis='v',over=0.3)
    s.box(0.5,3.5,-8.3,-7.2,0.6,3.4,mat='wall')
    s.box(0.3,3.7,-8.5,-7.0,3.4,3.65,mat='roof')
 
    W((-9.3,-7.2),(-9.3,1.6),[0.22,0.78],1.0,1.1,3.4)
    W((-9.3,-7.2),(-9.3,1.6),[0.5],1.15,0.6,3.2,'door')
    W((-9.3,-7.2),(4.9,-7.2),[0.25,0.55,0.85],1.0,1.1,3.4)
    W((-9.3,1.6),(4.9,1.6),[0.3,0.65],1.0,1.1,3.4)
    W((4.9,-7.2),(4.9,1.6),[0.3,0.7],0.95,1.1,3.2)
    W((6.6,-2.5),(6.6,3.4),[0.35,0.7],0.9,1.0,2.9)
    for v in (-5.6,-2.8,0.0): s.dormer(-8.6,v,'W',4.3,w=1.25,h=1.5,depth=1.6)
    s.roof_hip(-11.2,-9.3,-4.6,-0.8,3.5,4.15,0.7,over=0.25)
    for v in (-4.35,-2.7,-1.05): s.column(-10.95,v,0.6,3.5,0.14)
    s.box(-11.2,-9.3,-4.6,-0.8,0.35,0.62,mat='trim')
    s.rail(((-10.95,-4.5),(-10.95,-0.9)),3.55,4.35,n=9)
    s.steps(((-11.2,-4.6),(-11.2,-0.8)),0.5,w=1.6,top=0.6,n=3)
 
    s.band(-9.3,4.9,-7.2,1.6,4.35,4.62,mat='trim',off=0.09)
    s.chimney(-2.2,-4.6,6.2,7.7,0.75,mat='accent'); s.chimney(-2.2,-0.6,6.2,7.7,0.75,mat='accent')
    s.rail(((0.5,-8.25),(3.5,-8.25)),3.65,4.35,n=8)
    for u in (-8.6,-5.5,-2.4,0.7,3.8): s.box(u-0.09,u+0.09,-7.35,-7.15,4.05,4.45,mat='trim')

    # stage-5: central rebuilt 2-story west porch - upper deck, Ionic columns/capitals, entablature
    s.box(-11.2,-9.3,-4.6,-0.8,3.42,3.62,mat='trim')
    for v in (-4.35,-2.7,-1.05):
        s.column(-10.95,v,3.62,6.0,0.15); s.box(-11.18,-10.72,v-0.23,v+0.23,5.78,6.02,mat='trim')
    s.roof_hip(-11.2,-9.3,-4.6,-0.8,6.0,6.62,0.65,over=0.22); s.box(-11.28,-10.98,-4.6,-0.8,5.72,6.02,mat='trim')
    s.rail(((-10.95,-4.5),(-10.95,-0.9)),0.62,1.5,n=9)
    # west 3-bay facade: upper sash, dormer bargeboards, dentil brackets, cornice returns
    W((-9.3,-7.2),(-9.3,1.6),[0.22,0.5,0.78],0.95,3.75,4.45)
    for v in (-5.6,-2.8,0.0):
        for dv in (-0.68,0.68): s.box(-9.42,-9.2,v+dv-0.09,v+dv+0.09,4.3,5.75,mat='trim')
        s.win(((-9.3,v-0.6),(-9.3,v+0.6)),0.5,0.5,5.45,5.95,'disc')
    s.brackets(((-9.45,-7.2),(-9.45,1.6)),4.3,n=12)
    for v in (-7.2,1.6): s.box(-9.55,-8.6,v-0.16,v+0.16,4.3,4.65,mat='trim')
    # south bay windows + belt; rear L addition sash and shed kitchen; regular side sash
    W((0.5,-8.3),(3.5,-8.3),[0.5],1.3,1.1,3.1); W((3.5,-8.3),(3.5,-7.2),[0.5],0.7,1.1,3.1)
    s.band(0.5,3.5,-8.3,-7.2,0.6,0.95,mat='trim',off=0.07)
    W((6.6,-2.5),(6.6,3.4),[0.52],0.9,1.0,2.9); W((4.9,3.4),(6.6,3.4),[0.5],0.85,1.0,2.9)
    s.box(4.9,7.6,3.4,5.6,0.6,2.9,mat='wall'); s.roof_shed_v(4.9,7.6,3.4,5.6,3.35,2.95,over=0.2)
    W((7.6,3.4),(7.6,5.6),[0.5],0.9,0.6,2.7,'door')
    W((-9.3,-7.2),(4.9,-7.2),[0.4,0.7],1.0,3.75,4.45); W((-9.3,1.6),(4.9,1.6),[0.48,0.82],1.0,1.1,3.4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6/ridge 7.0 m from photo proportion (1.5 story, dormers); Overture height 5.1 m is between eave and ridge, not used directly.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
