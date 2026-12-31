#!/usr/bin/env python3
"""Cedar City Railroad Depot (220 N. Main St., Cedar City).
Evidence: Cedar City Railroad Depot 1923, 220/241 N Main: long rectangular 1-story brick, gable roof, stone foundation, 13 bays wide x 3 deep, identical E/W facades, 2-bay gable pavilion projecting each side slightly off-center (5 bays south, 6 north), 2 round-arch pavilion windows, arched doors with large transoms, large rectangular windows divided transom + paired double-hung, large L-shaped covered waiting/bus shelter south end (2 arched bays S/E, low hip roof, massive brick piers, square columns, wood arches), small north porch same elements. Text Section 7 + Photos pp.1-4 viewed. Extant (Depot Grill, closed 2020).
MATCH: REASSIGNED: top candidates are named neighbours (Cedar City Library in the Park 163 m, Best Western 32 m merged). Chosen c1c9db35 (46.7 m, 545 m2, 45 m long diagonal strip) by size/shape convergence: 13-bay depot + pavilion + south waiting shelter along rail alignment. Identity held.
Frame u at 60 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF='84002184'; NAME='Cedar City Railroad Depot'; GERS='c1c9db35-45d3-4132-9a65-bf17f8de45b7'
ANG=60; EAVE=4.6; TOTAL=7.4
WALL=[0.62, 0.4, 0.34, 1]; ROOF=[0.48, 0.44, 0.4, 1]; ACCENT=[0.17, 0.2, 0.23, 1]; TEXTURE='brick'
ANCHOR=(-113.06233668333333, 37.6818557)
FOOTPRINTS=[
 {'gersId': 'c1c9db35-45d3-4132-9a65-bf17f8de45b7', 'version': 2, 'outline': [[-113.0623126, 37.6819753], [-113.0625391, 37.681654], [-113.0624259, 37.6815945], [-113.0621682, 37.6819456], [-113.0622772, 37.681998], [-113.0622971, 37.6819668], [-113.0623126, 37.6819753]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
# Panelised walls: single-quad walls overpaint openings in painter renders and read as blank.
install_panelization(Builder,[True,2.5])
PTS=footprint_from_wkb('010300000001000000070000003dc8fcedfc435cc0031775f74ad74240294effa300445cc00398327040d7424018bb33c9fe435cc01651137d3ed742407a765490fa435cc057d350fe49d7424055528259fc435cc0fdf7e0b54bd74240aec8f9acfc435cc0987a27b04ad742403dc8fcedfc435cc0031775f74ad74240',-113.06233668333333,37.6818557)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)

    s.box(-29.2,16.5,-8.2,5.1,0,0.5,mat='trim')
    s.walls(-19.0,16.2,-7.9,4.8,0.5,4.6)
    s.roof_gable(-19.0,16.2,-7.9,4.8,4.6,7.4,axis='u',over=0.5)
    s.walls(-3.5,2.5,-9.3,6.2,0.5,4.9)
    s.roof_gable(-3.5,2.5,-9.3,6.2,4.9,7.6,axis='v',over=0.45)
 
    W((-3.5,6.2),(2.5,6.2),[0.32,0.68],1.25,1.1,3.9,'arch')
    W((-3.5,-9.3),(2.5,-9.3),[0.32,0.68],1.25,1.1,3.9,'arch')
    W((16.2,-7.9),(16.2,4.8),[0.5],1.4,0.5,3.6,'arch')
    s.roof_hip(-28.9,-19.0,-7.9,4.8,4.0,5.0,3.2,over=0.4)
    for u in (-28.2,-24.5,-20.5):
        for v in (-7.2,4.1): s.box(u-0.45,u+0.45,v-0.45,v+0.45,0.5,4.0,mat='wall')
    for v in (-4.0,0.5): s.box(-28.65,-27.75,v-0.4,v+0.4,0.5,4.0,mat='wall')
    s.roof_hip(16.2,19.2,-5.0,2.0,3.9,4.8,1.2,over=0.35)
    for v in (-4.4,1.4): s.box(18.4,19.1,v-0.4,v+0.4,0.5,3.9,mat='wall')
 
    s.band(-19.0,16.2,-7.9,4.8,4.25,4.62,mat='trim',off=0.09)
    s.band(-19.0,16.2,-7.9,4.8,0.5,0.95,mat='trim',off=0.08)
    s.chimney(-8.0,-1.5,6.4,8.0,0.65,mat='wall')
    for u in (-26.5,-22.5):
        s.win(((u,-7.9),(u,4.8)),0.5,2.6,1.2,3.7,'arch')
    s.steps(((-19.0,4.8),(16.2,4.8)),0.5,w=2.2,top=0.5,n=3)

    # stage-5: identical 13-bay long facades - paired sash + transoms, pavilion off-centre
    for v in (4.8,-7.9):
        for u in (-17.6,-14.9,-12.2,-9.5,-6.8,4.6,7.3,10.0,12.7,15.0):
            W((u-1.35,v),(u+1.35,v),[0.5],1.65,1.05,3.65)
            W((u-1.35,v),(u+1.35,v),[0.5],1.65,3.72,4.12)
        for u in (-16.25,-13.55,-10.85,-8.15,-5.45,3.55,6.15,8.85,11.55,14.1):
            s.box(u-0.16,u+0.16,v-0.14,v+0.14,0.5,4.6,mat='trim')
    W((-3.5,6.2),(2.5,6.2),[0.5],1.35,0.5,3.7,'arch'); W((-3.5,-9.3),(2.5,-9.3),[0.5],1.35,0.5,3.7,'arch')
    s.win(((-3.5,6.2),(2.5,6.2)),0.5,0.85,5.6,6.5,'disc'); s.win(((-3.5,-9.3),(2.5,-9.3)),0.5,0.85,5.6,6.5,'disc')
    for u in (-3.5,2.5):
        s.box(u-0.22,u+0.22,4.55,6.35,0.5,4.9,mat='trim'); s.box(u-0.22,u+0.22,-9.45,-7.65,0.5,4.9,mat='trim')
    # south waiting/bus shelter: square columns, wood arches, entablature, deck
    s.box(-28.9,-19.0,-7.9,4.8,0.28,0.52,mat='trim'); s.box(-29.05,-28.7,-7.9,4.8,3.62,3.98,mat='trim')
    for v in (-6.0,-2.5,1.0,3.6): s.box(-28.95,-28.6,v-0.17,v+0.17,0.52,3.95,mat='trim')
    W((-28.9,-7.9),(-28.9,4.8),[0.22,0.5,0.78],2.4,1.0,3.6,'arch')
    W((-28.9,4.8),(-19.0,4.8),[0.3,0.7],2.4,1.0,3.6,'arch')
    # small north porch, same elements
    s.box(16.2,19.2,-5.0,2.0,0.28,0.52,mat='trim')
    for v in (-4.4,-1.5,1.4): s.box(18.55,18.9,v-0.17,v+0.17,0.52,3.9,mat='trim')
    W((19.2,-5.0),(19.2,2.0),[0.3,0.7],1.9,1.0,3.55,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6/ridge 7.4 m from photos (1 story, tall windows, gable pavilion); no Overture height for chosen candidate.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
