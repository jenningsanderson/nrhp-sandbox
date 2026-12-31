#!/usr/bin/env python3
"""Randolph Tabernacle (Off UT 16, Randolph).
Evidence: Randolph Tabernacle (1898-1914), one-story brick Victorian Eclectic with two-story tower, original c.50x120 ft, 3 bays wide x 4 deep, false buttresses, round-arch opening each bay, polygonal rear bay with tent roof, irregular gable/gablet roofs with fishscale shingles and stickwork, tower at front of southernmost bay with main entrance, bell-cast roof to vented square panel then domed slate-fishscale section, red brick with yellow-brick pilasters/corbelling/bands/arches, windows 3 vertical panes + semicircular transom. Large early-1980s rear addition modelled as low east volume. Photo 1 viewed.
MATCH: Top candidate 3648ceee score 64.5, dist 0.5 m, name 'Randolph Tabernacle', but 1570 m2 merged complex trace (62x38 m) far larger than 50x120 ft original - tabernacle + rear addition + adjoining volumes. Accepted by name/point, identity held for merged trace; original chapel+tower sculpted in west portion, addition east.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86000724"; NAME='Randolph Tabernacle'; GERS="3648ceee-42ea-4c2c-8c8d-94d69d15a0e6"
ANG=0; EAVE=7.0; TOTAL=17.6
WALL=[0.54, 0.27, 0.2, 1]; ROOF=[0.36, 0.33, 0.31, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="brick"
ANCHOR=(-111.1855847882353, 41.665104299999996)
FOOTPRINTS=[
 {'gersId': '3648ceee-42ea-4c2c-8c8d-94d69d15a0e6', 'version': 4, 'outline': [[-111.1853464, 41.6650495], [-111.1852963, 41.6650494], [-111.185296, 41.6651045], [-111.1853466, 41.6651047], [-111.1853462, 41.6651825], [-111.1856152, 41.6651833], [-111.1856154, 41.6651531], [-111.185633, 41.6651531], [-111.1857466, 41.6651532], [-111.1857464, 41.6653207], [-111.1860429, 41.6653208], [-111.1860432, 41.6649728], [-111.1857157, 41.6649726], [-111.1857156, 41.664997], [-111.1855448, 41.6649968], [-111.1855447, 41.6650297], [-111.1853464, 41.6650294], [-111.1853464, 41.6650495]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000120000009b9b25b7dccb5bc04f5c8e5720d54440782403e5dbcb5bc0ba9cb75620d544401805c1e3dbcb5bc012f6ed2422d54440305bfcb7dccb5bc03c759b2622d5444006dc4eb6dccb5bc08eaf3db324d54440fe68931ee1cb5bc035acf3b924d5444093286a1fe1cb5bc0a0aa9dbc23d54440bc033c69e1cb5bc0a0aa9dbc23d54440f715b545e3cb5bc0356a74bd23d544406256de44e3cb5bc009ed8b3a29d54440cbc97a20e8cb5bc09eac623b29d544402ae9bc21e8cb5bc0625d26d41dd54440a4761ac4e2cb5bc038de78d21dd54440d916afc3e2cb5bc01478279f1ed5444058fc4bf7dfcb5bc0eaf8799d1ed544408d9ce0f6dfcb5bc0312f76b11fd544409b9b25b7dccb5bc073f0f1ae1fd544409b9b25b7dccb5bc04f5c8e5720d54440",-111.1855847882353,41.665104299999996)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(-36.3,-13.7,-14.8,20.3,0,0.6,mat='trim')  # chapel plinth only (no merged-trace slab)
    for i in range(6): s.box(-13.5+i*5.6,-13.5+(i+1)*5.6,-12.2,8.9,0,0.4,mat='trim')  # segmented plinth
    s.walls(-36.0,-14.0,-12.0,20.0,0.6,7.0)  # original chapel, west portion of merged trace (flagged)
    s.roof_gable(-36.0,-14.0,-12.0,20.0,7.0,10.8,axis='v',over=0.4)
    s.roof_gable(-30.0,-14.0,-12.0,4.0,7.5,10.0,axis='u',over=0.3)  # broadside front gable
    s.walls(-18.5,-13.5,-14.5,-9.5,0.6,12.4)  # two-story front tower, southern bay
    s.pyramid(-16.0,-12.0,2.95,2.95,12.4,14.3)  # bell-cast roof
    s.walls(-17.5,-14.5,-13.5,-10.5,14.1,15.5)  # vented square panel
    s.cone(-16.0,-12.0,2.15,15.5,17.6,seg=8)  # domed fishscale cap
    s.cyl(-36.5,4.0,2.6,0.6,6.4,seg=6); s.cone(-36.5,4.0,3.0,6.4,8.6,seg=6)  # polygonal rear bay + tent roof
    s.walls(-13.5,19.8,-11.9,8.6,0.4,3.1)  # 1980s addition demoted: low, flat-roofed, subordinate
    for i in range(6): s.box(-13.8+i*5.65,-13.8+(i+1)*5.65,-12.2,8.9,3.1,3.35,mat='roof')  # flat roof, flat, segmented planes
    s.walls(19.8,24.0,-8.3,0.0,0.4,2.9); s.box(19.6,24.2,-8.5,0.2,2.9,3.12,mat='roof')
    # openings/features

    W(((-18.5,-14.5),(-13.5,-14.5)),[0.5],2.0,0.6,3.8,'door')
    W(((-18.5,-14.5),(-13.5,-14.5)),[0.5],1.35,4.6,7.6,'arch'); W(((-18.5,-14.5),(-13.5,-14.5)),[0.5],1.35,8.4,11.4,'arch')
    W(((-17.5,-13.5),(-14.5,-13.5)),[0.3,0.7],0.55,14.35,15.25)  # vented panel openings
    W(((-36.0,-12.0),(-18.5,-12.0)),[0.18,0.45,0.72,0.92],1.7,1.6,5.6,'arch')
    W(((-14.0,-9.5),(-14.0,20.0)),[0.15,0.38,0.62,0.86],1.7,1.6,5.6,'arch')
    W(((-36.0,20.0),(-14.0,20.0)),[0.25,0.55,0.85],1.7,1.6,5.6,'arch')
    W(((-13.5,-11.9),(19.8,-11.9)),[0.15,0.38,0.62,0.86],1.4,1.0,2.6)
    W(((-13.5,8.6),(19.8,8.6)),[0.2,0.5,0.8],1.4,1.0,2.6)
    W(((24.0,-8.3),(24.0,0.0)),[0.5],1.4,0.4,2.9,'door')
    # materials/refinement

    for v in (-8.0,0.0,8.0,16.0): s.box(-14.35,-13.85,v-0.45,v+0.45,0.6,7.0,mat='trim')  # false buttresses, yellow brick
    for u in (-32.0,-26.0,-21.0): s.box(u-0.45,u+0.45,-12.35,-11.85,0.6,7.0,mat='trim')
    s.band(-36.0,-14.0,-12.0,20.0,6.6,7.0,mat='trim',off=0.09)  # yellow-brick corbelling band
    s.band(-18.5,-13.5,-14.5,-9.5,8.05,8.4,mat='trim',off=0.09)
    s.band(-18.5,-13.5,-14.5,-9.5,12.05,12.4,mat='trim',off=0.09)
    s.win(((-18.5,-14.5),(-13.5,-14.5)),0.5,0.75,11.7,12.35,'disc')  # oculus under bell-cast
    s.steps(((-18.5,-14.5),(-13.5,-14.5)),0.5,w=2.4,top=0.6,n=4)
    s.brackets(((-36.0,-12.4),(-14.0,-12.4)),6.9,n=12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0 m / total 17.6 m (tower dome) from nomination description + photo proportion; Overture height 4.98467493057251 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
