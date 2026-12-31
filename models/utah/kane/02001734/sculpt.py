#!/usr/bin/env python3
"""Parry Lodge (89 E. Center St., Kanab).
Evidence: Parry Lodge, 89 E Center, Kanab: motel-restaurant complex, 8 contributing buildings. Modelled main building only: 1892 1.5-story frame house facing south, drop-novelty siding, simple gable roof ridge parallel to street, wood shingles, sandstone/concrete foundation, symmetrical facade, Gothic gable over front door, 2 dormers, full-width porch with square columns and balcony, multi-pane double-hung windows, Federal entrance surround, spindle gable ornament; flanked by 1-story east/west additions (1931 coffee shop west, dining east). Motel units/barn/bungalow/marquee NOT modelled. Text Section 7 + Photos pp.1-12 viewed.
MATCH: Name-similar multipolygon a515700d 'Parry's Lodge' (9.6 m, score 53.4, 1301 m2 total): south polygon (main house+additions, 38.6x16.3 m) modelled; north polygon (later motel block) not modelled. Anchor = south-polygon ring vertex-mean. Identity held (complex/merged).
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF='02001734'; NAME='Parry Lodge'; GERS='a515700d-158d-4b5c-9a46-8af13ea482c8'
ANG=0; EAVE=3.6; TOTAL=7.2
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.4, 0.35, 0.3, 1]; ACCENT=[0.25, 0.3, 0.28, 1]; TEXTURE='clapboard'
ANCHOR=(-112.52678959999999, 37.04849503333333)
FOOTPRINTS=[
 {'gersId': 'a515700d-158d-4b5c-9a46-8af13ea482c8', 'version': 2, 'outline': [[-112.5267401, 37.0485232], [-112.5267401, 37.0485545], [-112.5270318, 37.0485545], [-112.5270318, 37.0484074], [-112.5265969, 37.0484074], [-112.5265969, 37.0485232], [-112.5267401, 37.0485232]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
# Panelised walls: single-quad walls overpaint openings in painter renders and read as blank.
install_panelization(Builder,[True,2.5])
PTS=footprint_from_wkb('0106000000020000000103000000010000000700000079bf1b1cb6215cc0738c1a023686424079bf1b1cb6215cc06dc9aa0837864240ee3c96e3ba215cc06dc9aa0837864240ee3c96e3ba215cc034f1b3363286424033eb7bc3b3215cc034f1b3363286424033eb7bc3b3215cc0738c1a023686424079bf1b1cb6215cc0738c1a023686424001030000000100000005000000b03a72a4b3215cc0c0266bd443864240fc5580efb6215cc01325c6d743864240ae731df4b6215cc0781508f13786424063580fa9b3215cc02517aded37864240b03a72a4b3215cc0c0266bd443864240',-112.52678959999999,37.04849503333333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)

    s.box(-21.8,17.4,-10.0,3.4,0,0.5,mat='trim'); s.box(-4.3,2.3,2.0,6.9,0,0.5,mat='trim')
    s.walls(-7.0,5.0,-9.7,2.0,0.5,4.6)
    s.roof_gable(-7.0,5.0,-9.7,2.0,4.6,7.2,axis='u',over=0.45)
    s.walls(-21.5,-7.0,-9.7,3.1,0.5,3.6)
    s.box(-21.7,-6.8,-9.9,3.3,3.6,3.85,mat='roof')
    s.walls(5.0,17.1,-9.7,3.1,0.5,3.6)
    s.roof_gable(5.0,17.1,-9.7,3.1,3.6,5.2,axis='u',over=0.4)
    s.walls(-4.0,2.0,2.0,6.6,0.5,4.2)
    s.roof_gable(-4.0,2.0,2.0,6.6,4.2,6.0,axis='v',over=0.35)
 
    W((-7.0,-9.7),(5.0,-9.7),[0.2,0.8],1.1,1.0,3.4)
    W((-7.0,-9.7),(5.0,-9.7),[0.5],1.2,0.5,3.3,'door')
    W((-21.5,-9.7),(-7.0,-9.7),[0.25,0.55,0.85],1.6,1.0,3.1)
    W((5.0,-9.7),(17.1,-9.7),[0.2,0.45,0.7,0.9],1.5,1.0,3.1)
    W((-21.5,3.1),(17.1,3.1),[0.12,0.28,0.78,0.92],1.1,1.0,3.0)
    for u in (-4.2,2.2): s.dormer(u,-8.9,'S',4.35,w=1.5,h=1.5,depth=1.7)
    s.roof_hip(-10.0,8.0,-11.4,-9.7,3.45,4.05,0.7,over=0.25)
    for u in (-9.5,-6.0,-2.5,1.0,4.5,7.5): s.column(u,-11.15,0.5,3.45,0.14)
    s.rail(((-9.8,-11.15),(7.8,-11.15)),3.5,4.3,n=20)
    s.box(-1.65,-0.35,-10.25,-9.45,3.45,4.6,mat='wall'); s.pyramid(-1.0,-9.85,1.05,0.85,4.6,5.75)
 
    s.band(-7.0,5.0,-9.7,2.0,4.3,4.62,mat='trim',off=0.09)
    s.chimney(-5.5,-3.8,6.0,7.5,0.7,mat='accent')
    for u in (-6.8,4.8): s.box(u-0.12,u+0.12,-9.85,-9.6,4.6,5.5,mat='trim')
    s.steps(((-7.0,-9.7),(5.0,-9.7)),0.5,w=2.0,top=0.5,n=3)
    s.brackets(((-10.0,-11.3),(8.0,-11.3)),3.4,n=14)

    # stage-5: subdivide merged outline - pilasters + distinct bands for main house vs additions
    for u in (-7.0,5.0): s.box(u-0.22,u+0.22,-9.95,-9.55,0.5,4.6,mat='trim')
    s.band(-21.5,-7.0,-9.7,3.1,3.25,3.62,mat='accent',off=0.09)
    s.band(5.0,17.1,-9.7,3.1,3.25,3.62,mat='trim',off=0.09)
    s.box(-21.5,-7.0,-9.85,-9.6,3.62,3.95,mat='trim')
    # symmetrical main-house south facade: paired sash + shutters, Federal surround, Gothic door gable
    W((-7.0,-9.7),(5.0,-9.7),[0.35,0.65],1.1,1.0,3.4)
    for u in (-4.6,-2.8,0.8,2.6):
        for du in (-0.85,0.85): s.box(u+du-0.2,u+du+0.2,-9.9,-9.68,1.0,3.4,mat='accent')
    for u in (-1.85,-0.15): s.box(u-0.14,u+0.14,-9.92,-9.62,0.5,3.55,mat='trim')
    s.box(-2.0,0.0,-9.92,-9.62,3.35,3.62,mat='trim')
    s.win(((-1.65,-10.25),(-0.35,-10.25)),0.5,0.75,3.75,4.5,'gothic')
    s.win(((-7.0,-9.7),(5.0,-9.7)),0.5,0.7,5.9,6.7,'disc')
    # full-width porch: deck, square columns, entablature, balcony deck + side rails
    s.box(-10.0,8.0,-11.4,-9.7,0.3,0.52,mat='trim'); s.box(-10.0,8.0,-11.45,-11.1,3.12,3.48,mat='trim')
    for u in (-9.5,-6.0,-2.5,1.0,4.5,7.5): s.box(u-0.17,u+0.17,-11.32,-10.98,0.52,3.45,mat='trim')
    s.box(-10.0,8.0,-11.4,-9.7,3.95,4.14,mat='trim')
    s.rail(((-9.85,-11.15),(-9.85,-9.8)),4.14,4.9,n=6); s.rail(((7.85,-11.15),(7.85,-9.8)),4.14,4.9,n=6)
    s.rail(((-9.8,-11.15),(7.8,-11.15)),0.52,1.4,n=24)
    # dormer barge trim; regular addition + rear windows; sign plate on coffee-shop addition
    for u in (-4.2,2.2): s.box(u-0.85,u+0.85,-9.75,-9.55,5.75,6.0,mat='trim')
    W((-21.5,-9.7),(-7.0,-9.7),[0.4,0.7],1.4,1.0,3.1); W((5.0,-9.7),(17.1,-9.7),[0.32,0.58,0.82],1.4,1.0,3.1)
    W((-7.0,2.0),(5.0,2.0),[0.25,0.5,0.75],1.05,1.0,3.4); W((-4.0,6.6),(2.0,6.6),[0.3,0.7],1.05,1.0,3.4)
    s.box(-17.5,-11.0,-9.92,-9.66,2.55,3.3,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main house eave 4.6/ridge 7.2, 1-story additions eave 3.6 m from photos; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
