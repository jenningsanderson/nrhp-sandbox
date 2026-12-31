#!/usr/bin/env python3
"""Laurel (74000603). Evidence: NPS Text Sec.7 + Photos p.1 viewed. Frank Lloyd Wright 1956-61, ellipse with pentangular wings (one at end, one on side), one level, fieldstone + Honduras mahogany, solid stone clerestory wall to road, wide glass to woods/creek, central hearth, cantilevered roof overhangs, terraces. MATCH REASSIGNED: top candidate 50f61fe9 (score 37.6, 2.4 m from NRHP point, 225 m2 stepped rectangle north) rejected as neighbouring house; chosen 7f176924 named Laurel in Overture, centroid 39.77355/-75.51678 matching published Laurel coordinates, 377.6 m2 rectangle = OSM simplified bounding outline of ellipse+wings. Ellipse modelled inside that outline; footprint_problem flagged. Anchor unverified.
Frame u at 44 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean (closing vertex included), never the NRHP point. Bespoke, no generator."""
import math, sys
from pathlib import Path
REF="74000603"; NAME="Laurel"; GERS="7f176924-4ac0-4204-831b-f3bc6788594c"
ANG=44; EAVE=3.85; TOTAL=4.6
WALL=[0.37, 0.31, 0.26, 1]; ROOF=[0.3, 0.26, 0.22, 1]; ACCENT=[0.22, 0.32, 0.36, 1]; TEXTURE="ashlar"
ANCHOR=(-75.5168089, 39.77354032)
FOOTPRINTS=[
 {'gersId': '7f176924-4ac0-4204-831b-f3bc6788594c', 'version': 1, 'outline': [[-75.5169431, 39.7735183], [-75.5168197, 39.7734193], [-75.5166105, 39.7735739], [-75.5167281, 39.7736718], [-75.5169431, 39.7735183]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000002519839815e152c0c3adcca502e343406d5bef9213e152c030cc5367ffe243404b917c2510e152c004c5347804e34340269bbc1212e152c0326b73ad07e343402519839815e152c0c3adcca502e34340",-75.5168089,39.77354032)
T,_th=uv_transform(ANG)

import math as _m
def _ellipse(cu,cv,ru,rv,n=28):
    return [(cu+ru*_m.cos(2*_m.pi*i/n),cv+rv*_m.sin(2*_m.pi*i/n)) for i in range(n)]
def _arc(ru,rv,a0,a1,n=14,cu=-1.0,cv=0.0):
    return [(cu+ru*_m.cos(_m.radians(a0+(a1-a0)*i/n)),cv+rv*_m.sin(_m.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
def _band(ru,rv,a0,a1,n=18):
    # continuous curved band (clerestory / glass) just outside the ellipse wall
    return _arc(ru,rv,a0,a1,n)+_arc(ru-0.32,rv-0.32,a1,a0,n)
def _seg(ru,rv,kind):
    # ellipse roof segment between chord angles 55/105 deg (stage 5: stepped levels, no uniform disc)
    if kind=='west': return _arc(ru,rv,105,255,16)
    if kind=='east': return _arc(ru,rv,-55,55,14)
    return _arc(ru,rv,105,55,8)+_arc(ru,rv,-55,-105,8)
def massing(s):
    s.prism(_ellipse(-1.0,0,10.6,6.3),0,3.2,mat='wall')
    s.prism([(6.5,-3.2),(12.2,-1.6),(12.4,2.6),(8.0,4.6),(5.8,1.0)],0,2.8,mat='wall')  # pentangular end wing
    s.prism([(-9.5,-6.6),(-3.0,-7.4),(0.5,-4.2),(-3.5,-2.0),(-9.0,-2.8)],0,2.6,mat='wall')  # side wing
def openings(s):
    # Stage 5: continuous bands, not fragmented triangles -- solid stone road wall (v+) pierced only by a
    # clerestory band under the roof; wide open glass to the woods (v-). Mahogany piers (brown) divide both.
    s.prism(_band(10.68,6.38,18,162),2.38,3.08,mat='accent')   # clerestory, road side
    s.prism(_band(10.68,6.38,198,342),0.35,2.88,mat='accent')  # wide glass, woods side
    for a in range(30,151,24):
        u=-1.0+10.62*_m.cos(_m.radians(a)); v=6.32*_m.sin(_m.radians(a))
        s.box(u-0.15,u+0.15,v-0.15,v+0.15,0.2,3.18,mat='roof')  # mahogany pier, clerestory side
    for a in range(210,331,24):
        u=-1.0+10.62*_m.cos(_m.radians(a)); v=6.32*_m.sin(_m.radians(a))
        s.box(u-0.15,u+0.15,v-0.15,v+0.15,0.2,3.0,mat='roof')   # mahogany pier, glass side
    # Recessed stone entrance (Photo p.1) on the road-facing end-wing wall: dark door set between
    # protruding fieldstone cheeks under a wide flat canopy, not on the wing end.
    s.win((((8.0,4.6),(12.4,2.6))),0.5,1.7,0.05,2.55,"door")
    s.box(8.35,9.05,4.55,5.35,0,2.75,mat='wall'); s.box(11.15,11.85,3.15,3.95,0,2.75,mat='wall')  # stone cheeks
    s.prism([(7.9,5.9),(12.6,3.6),(13.0,4.5),(8.4,6.8)],2.72,2.92,mat='roof',cap='roof')  # entrance canopy slab
    s.win((((12.2,-1.6),(12.4,2.6))),0.5,2.0,0.9,2.4)  # end-wing glass to woods
def refine(s):
    # Stage 5: break the uniform elliptical disc into stepped roof levels (Text: rooms vary in height,
    # roof levels developed from terrace levels). West cap low, raised central monitor, east cap between;
    # pentangular wing roofs lower still and projecting clear of the ellipse, with pale fascia edges.
    s.prism(_seg(10.9,6.6,'west'),3.18,3.42,mat='roof',cap='roof')
    s.prism(_seg(10.45,6.15,'mid'),3.18,3.52,mat='accent')            # clerestory riser of raised centre
    s.prism(_seg(10.9,6.6,'mid'),3.52,3.82,mat='roof',cap='roof')     # highest central roof
    s.prism(_seg(10.9,6.6,'east'),3.30,3.56,mat='roof',cap='roof')
    for _k,_h in [('west',3.42),('east',3.56),('mid',3.82)]: s.prism(_seg(10.96,6.66,_k),_h,_h+0.06,mat='trim')  # fascia outlining each stepped level
    s.prism([(6.2,-3.8),(12.7,-1.9),(12.9,3.0),(8.0,5.2),(5.4,1.0)],2.80,3.02,mat='roof',cap='roof')   # pentangular end wing
    for _k,_h in [('west',3.42),('east',3.56),('mid',3.82)]: s.prism(_seg(10.96,6.66,_k),_h,_h+0.06,mat='trim')  # fascia outlining each stepped level
    s.prism([(6.2,-3.8),(12.7,-1.9),(12.9,3.0),(8.0,5.2),(5.4,1.0)],3.02,3.09,mat='trim')  # fascia edge only, no pale cap
    s.prism([(-10.0,-7.1),(-2.8,-7.9),(1.0,-4.4),(-3.5,-1.5),(-9.5,-2.4)],2.56,2.78,mat='roof',cap='roof')  # pentangular side wing
    s.prism([(-10.0,-7.1),(-2.8,-7.9),(1.0,-4.4),(-3.5,-1.5),(-9.5,-2.4)],2.78,2.85,mat='trim')
    s.box(-2.3,0.3,-1.15,1.15,3.2,4.6,mat='wall')  # central hearth mass, dominant feature (Text)
    s.box(-2.45,0.45,-1.3,1.3,4.42,4.6,mat='trim')
    # Terraces at varied levels on the sloping woods side (Text).
    s.box(-9.0,0.0,-7.7,-6.8,0,0.22,mat='trim'); s.box(0.0,6.0,-6.9,-6.0,0,0.40,mat='trim'); s.box(6.0,10.5,-5.2,-4.4,0,0.58,mat='trim')
    s.box(7.6,12.8,4.2,6.9,0,0.16,mat='trim')  # entrance forecourt pad (Photo p.1)
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Single level: stone walls to 3.2 m, stepped cantilever roof levels 3.42/3.56/3.82 m (wings 2.85/3.09), hearth chimney 4.6 m (Text one level + Photo); no Overture height on chosen footprint.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
