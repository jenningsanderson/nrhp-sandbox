#!/usr/bin/env python3
"""Wood, George H., House (432 North Main St., Cedar City).
Evidence: George H. Wood House 1889, 432 N Main, Cedar City: 2-story light salmon-orange brick, regular saltbox roof, half-finished (intended mirror double; filled masonry door openings north wall, front west doors far north), 4 rooms 2 per floor double-depth, 4 bays each elevation, segmental-arch first-floor/flat-arch second bays, 2/2 sash (lower front/rear 6/4 picture windows), wood sills/lintels, transom door bays, 2 brick chimneys south wall, moulded cornice slight returns N/S, metal tie-bars at 2nd floor, small 1-story gabled NE addition same brick; milkhouse/summerhouse east separate. Text Section 7 + Photos pp.1-4 viewed.
MATCH: Top candidate 94635740 (3.8 m, score 36.2, 828 m2) is merged lot/complex outline: south 34x20 m rectangle + north 9x14.8 m protrusion. House modelled on north protrusion (front west to Main, south-wall chimneys); south rectangle/milkhouse not modelled. Identity held (merged footprint).
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF='78002662'; NAME='Wood, George H., House'; GERS='94635740-c86a-4435-b257-150ec53d5da5'
ANG=0; EAVE=6.4; TOTAL=9.6
WALL=[0.8, 0.58, 0.44, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.17, 0.2, 0.23, 1]; TEXTURE='brick'
ANCHOR=(-113.06151269, 37.68495181)
FOOTPRINTS=[
 {'gersId': '94635740-c86a-4435-b257-150ec53d5da5', 'version': 1, 'outline': [[-113.061712, 37.6849467], [-113.0617099, 37.6847612], [-113.0613247, 37.684764], [-113.0613268, 37.6849494], [-113.0614572, 37.6849485], [-113.061458, 37.6850181], [-113.0614587, 37.6850822], [-113.0615606, 37.6850815], [-113.0615599, 37.6850187], [-113.0615591, 37.6849478], [-113.061712, 37.6849467]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
# Panelised walls: single-quad walls overpaint openings in painter renders and read as blank.
install_panelization(Builder,[True,1.6])
PTS=footprint_from_wkb('0103000000010000000b0000005471e316f3435cc066005e55acd74240b995140ef3435cc0ecc84741a6d74240f83b6fbeec435cc034bdc458a6d7424093173ec7ec435cc01935046cacd74240a4062eeaee435cc0dd787764acd74240f70489edee435cc0835550acaed7424080a378f0ee435cc02e0906c6b0d7424038eede9bf0435cc01dcc26c0b0d74240af4fef98f0435cc000d358b1aed742405b519495f0435cc0cc3b985eacd742405471e316f3435cc066005e55acd74240',-113.06151269,37.68495181)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)

    s.box(-4.5,5.1,-0.7,14.7,0,0.55,mat='trim')
    s.walls(-4.2,4.8,-0.4,14.4,0.55,6.4)
    s.roof_gable(-4.2,4.8,-0.4,14.4,6.4,9.6,axis='v',over=0.45)
    s.roof_shed_u(-4.2,4.8,-0.4,7.0,4.2,8.6,over=0.35)
    s.walls(4.8,8.6,10.5,14.4,0.55,3.4)
    s.roof_gable(4.8,8.6,10.5,14.4,3.4,4.8,axis='u',over=0.3)
 
    W((-4.2,-0.4),(-4.2,14.4),[0.18,0.42,0.66],1.15,1.0,3.5,'arch')
    W((-4.2,-0.4),(-4.2,14.4),[0.9],1.15,0.55,3.4,'door')
    W((-4.2,-0.4),(-4.2,14.4),[0.18,0.42,0.66,0.9],1.05,4.0,5.9)
    W((4.8,-0.4),(4.8,14.4),[0.12,0.38,0.62,0.88],1.15,1.0,3.5,'arch')
    W((-4.2,-0.4),(4.8,-0.4),[0.3,0.7],1.1,1.0,3.5,'arch')
    W((-4.2,-0.4),(4.8,-0.4),[0.3,0.7],1.0,4.0,5.9)
    W((-4.2,14.4),(4.8,14.4),[0.35,0.65],0.95,4.0,5.9)
    for u in (-2.5,0.3,3.0): s.box(u-0.55,u+0.55,14.38,14.55,0.8,3.3,mat='wall')
 
    s.band(-4.2,4.8,-0.4,14.4,6.05,6.42,mat='trim',off=0.09)
    s.chimney(-1.5,-0.2,7.8,10.0,0.8,mat='wall'); s.chimney(2.2,-0.2,7.8,10.0,0.8,mat='wall')
    for v in (2.5,7.0,11.5): s.box(-4.38,-4.18,v-0.1,v+0.1,3.75,4.05,mat='roof')
    s.steps(((-4.2,-0.4),(-4.2,14.4)),0.9,w=1.7,top=0.55,n=3)

    # stage-5: regular 4 bays x 2 floors on every elevation; picture windows lower front/rear
    W((4.8,-0.4),(4.8,14.4),[0.12,0.38,0.62,0.88],1.05,4.0,5.9)
    W((-4.2,-0.4),(4.8,-0.4),[0.12,0.88],1.05,4.0,5.9); W((-4.2,14.4),(4.8,14.4),[0.12,0.88],0.95,4.0,5.9)
    W((-4.2,-0.4),(-4.2,14.4),[0.3,0.54],1.55,1.0,3.5,'arch')
    W((-4.2,-0.4),(4.8,-0.4),[0.5],1.55,1.0,3.5,'arch')
    # metal tie-bars at 2nd floor both long sides; cornice returns; transom door surround
    for v in (1.4,5.2,9.0,12.8):
        s.box(-4.42,-4.16,v-0.11,v+0.11,3.72,4.02,mat='roof'); s.box(4.66,4.92,v-0.11,v+0.11,3.72,4.02,mat='roof')
    for v in (-0.4,14.4): s.box(-4.55,-3.6,v-0.16,v+0.16,6.02,6.45,mat='trim')
    for dv in (-0.78,0.78): s.box(-4.42,-4.16,12.92+dv-0.12,12.92+dv+0.12,0.55,3.75,mat='trim')
    # filled north door outlines; NE addition sash/door in matching brick
    for u in (-2.5,0.3,3.0):
        s.box(u-0.68,u+0.68,14.4,14.58,3.3,3.55,mat='trim'); s.box(u-0.68,u+0.68,14.4,14.58,0.62,0.85,mat='trim')
    W((8.6,10.5),(8.6,14.4),[0.35,0.72],0.95,1.0,3.0); W((4.8,14.4),(8.6,14.4),[0.5],0.95,1.0,3.0)
    s.band(-4.2,4.8,-0.4,14.4,0.55,0.95,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4/saltbox ridge 9.6 m from photos (2 story, tall proportion); no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
