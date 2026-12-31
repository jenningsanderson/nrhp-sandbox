#!/usr/bin/env python3
"""Holy Trinity Episcopal Church (507 Churchill St., Fallon).
Evidence: Holy Trinity Episcopal Church (1907), 507 Churchill St, Fallon. Evidence: NPS Text Section 7 + Photos pp.1-4 viewed (church p.1, vicarage p.2, guildhall p.3, garage p.4). Frame Late Gothic Revival church, steeply pitched gable-front roof, main elevation west, one-story projecting entry vestibule with Gothic-arch double door and steep gable, vertical fixed windows flanking, metal grille in main gable, rectangular belfry with Gothic-arch openings on gable peak capped by steep gable with pent pediments, four Gothic-arch stained-glass windows each side, brick chimney south, secondary south entry with hood, hipped apse with clipped corners and small stained windows, Masonite siding, composition shingles, concrete foundation. Vicarage, guildhall, garage are separate buildings, NOT modelled.
MATCH: Chosen c4ffd948 (119 m2, 1.3 m, score 38.7, margin 7.7); rejected 87e2f01b (302 m2, 9.0 m) and bfcef0c7 (148 m2) as vicarage/guildhall-scale neighbours; church nave footprint 15.6x8.4 m converges. Anchor = ring vertex-mean.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="03000413"; NAME="Holy Trinity Episcopal Church"; GERS="c4ffd948-b23f-4aed-b9c5-fff6ff06ab74"
ANG=0; EAVE=4.6; TOTAL=8.4
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.38, 0.35, 0.32, 1]; ACCENT=[0.22, 0.24, 0.26, 1]; TEXTURE="clapboard"
ANCHOR=(-118.77569225, 39.47006165)
FOOTPRINTS=[
 {'gersId': 'c4ffd948-b23f-4aed-b9c5-fff6ff06ab74', 'version': 2, 'outline': [[-118.7757832, 39.4700298], [-118.7756056, 39.4700233], [-118.7756013, 39.4700935], [-118.7757789, 39.4701], [-118.7757832, 39.4700298]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005232946ea6b15dc09d92bdef29bc43400ca6ab85a3b15dc0d3ed36b929bc43400c8fa273a3b15dc0f54718062cbc4340521b8b5ca6b15dc0c0ec9e3c2cbc43405232946ea6b15dc09d92bdef29bc4340",-118.77569225,39.47006165)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-7.8,7.8,-4.2,4.2,0,0.5,mat='trim')
    s.walls(-6.8,6.2,-4.0,4.0,0.5,4.6)
    s.roof_gable(-6.8,6.2,-4.0,4.0,4.6,7.4,axis='u',over=0.45)
    s.walls(-8.6,-6.8,-1.7,1.7,0.5,3.4)  # entry vestibule west
    s.roof_gable(-8.6,-6.8,-1.7,1.7,3.4,5.1,axis='u',over=0.35)
    s.prism([(6.2,-3.2),(7.8,-1.8),(7.8,1.8),(6.2,3.2)],0.5,4.2)  # clipped-corner apse
    s.pyramid(6.9,0,1.15,2.5,4.2,5.5)  # hipped apse roof approx
    W((-8.6,1.7),(-8.6,-1.7),[0.5],1.55,0.55,3.05,'gothic')
    W((-6.8,-4.0),(-6.8,4.0),[0.14,0.86],0.75,1.3,3.6,'gothic')
    W((-6.8,4.0),(6.2,4.0),[0.16,0.38,0.6,0.82],0.85,1.4,3.9,'gothic')
    W((6.2,-4.0),(-6.8,-4.0),[0.18,0.4,0.62,0.84],0.85,1.4,3.9,'gothic')
    W((6.2,-4.0),(-6.8,-4.0),[0.3],1.0,0.55,2.8,'door')
    W((7.8,-1.8),(7.8,1.8),[0.25,0.75],0.6,1.6,3.4,'gothic')
    s.box(-7.35,-6.25,-0.75,0.75,7.15,8.15,mat='wall')  # belfry
    s.roof_gable(-7.35,-6.25,-0.75,0.75,8.15,8.75,axis='u',over=0.22)
    W((-7.35,0.75),(-7.35,-0.75),[0.5],0.7,7.35,8.05,'gothic')
    W((-6.8,-4.0),(-6.8,4.0),[0.5],0.65,5.6,6.3)  # gable grille
    s.chimney(-2.5,-4.25,0.5,6.4,0.75,mat='accent')
    s.steps(((-8.6,1.7),(-8.6,-1.7)),0.5,w=2.0,top=0.5,n=3)
    s.band(-6.8,6.2,-4.0,4.0,4.35,4.6,mat='trim',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6/ridge 7.4, belfry top 8.4 m from Photo 1 proportion; Overture height 5.09 m noted.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
