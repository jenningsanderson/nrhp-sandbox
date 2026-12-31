#!/usr/bin/env python3
"""Cochran Grange (W of Middletown on DE 4, Middletown).
Evidence: NPS Text Sec.7 + Photos p.1 viewed. Quoted: 'five-bay, two-story structure, with a main block ... a two-story wing to the left of the main block'; 'brickwork ... flemish bond on the facade'; 'two-story porch with its provincial square paneled Doric pillars'; 'surmounted by a square, flat-roofed cupola'; 'roof ... nearly flat ... originally tin'; ceilings 'eleven feet high' main, wing 'eight feet'. Photo: dark brick, white trim/shutters, cupola, screened wing porch.
MATCH: top candidate chosen, score 47.5, dist 17.5 m, area 480.1 m2, Overture name 'Cochran Grange'; footprint_problem=merged. Main 5-bay 2-storey brick block with near-flat hip roof and square cupola, lower 2-storey wing, rear south extension filling merged footprint (porches/additions inferred), 2-storey front porch.
Frame u at 26.6 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="73000514"; NAME="Cochran Grange"; GERS="da4ba9ec-fa45-4a81-a3f4-ed9813a532db"
ANG=26.6; EAVE=7.2; TOTAL=11.0
WALL=[0.48, 0.29, 0.23, 1]; ROOF=[0.32, 0.32, 0.34, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-75.73607533846153, 39.44342356923077)
FOOTPRINTS=[
 {'gersId': 'da4ba9ec-fa45-4a81-a3f4-ed9813a532db', 'version': 2, 'outline': [[-75.7361757, 39.4435228], [-75.7363293, 39.4434639], [-75.7362353, 39.4433175], [-75.7360834, 39.4433757], [-75.7360979, 39.4433983], [-75.7360094, 39.4434322], [-75.7359098, 39.4432771], [-75.7358524, 39.4432991], [-75.7359535, 39.4434565], [-75.7359821, 39.4434456], [-75.7360297, 39.4435196], [-75.7361452, 39.4434753], [-75.7361757, 39.4435228]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d00000009e7ae801def52c0e283e85ac5b843408aa5ed0420ef52c072bad16cc3b843404aeaa97a1eef52c04b1fbaa0beb8434039888cfd1bef52c0a9abf188c0b84340e0c95d3a1cef52c00ecd8646c1b843401ca32bc71aef52c0257fe662c2b8434094f36a2519ef52c06ac8d34dbdb84340b82baa3418ef52c0516c6006beb843401c78b5dc19ef52c06d59be2ec3b84340407caa541aef52c00dc74ed3c2b843409f98501c1bef52c048911040c5b84340dfc6c1001def52c0ba0a73ccc3b8434009e7ae801def52c0e283e85ac5b84340",-75.73607533846153,39.44342356923077)
T,_th=uv_transform(ANG)
def massing(s):
 # Nearly flat documented roof: shallow hip rise only.
 s.walls(-17,-3,1,13.5,0,7.2); s.roof_hip(-17,-3,1,13.5,7.2,7.95,inset=4.2,over=0.45)
 s.walls(-3,8.2,-1.5,7.8,0,5.9); s.roof_hip(-3,8.2,-1.5,7.8,5.9,6.5,inset=3.2,over=0.4)
 # Inferred merged rear range kept short and one-storey, subordinate.
 s.walls(5.3,9.6,-13.0,-1.5,0,3.3); s.roof_gable(5.3,9.6,-13.0,-1.5,3.3,4.4,axis='v',over=0.3)
 # Documented square, flat-roofed cupola: flat slab cap with cornice, no pyramid.
 s.walls(-11.6,-8.4,5.6,8.8,7.7,10.65)
 s.band(-11.6,-8.4,5.6,8.8,10.35,10.65,mat='trim',off=0.16)
 s.box(-11.95,-8.05,5.25,9.15,10.65,11.0,mat='roof')
def openings(s):
 F=((-17,13.5),(-3,13.5))
 for t in (0.12,0.31,0.69,0.88): s.win(F,t,1.1,1.0,3.2); s.win(F,t,1.1,4.3,6.5)
 s.win(F,0.5,1.3,0.3,3.2,'door'); s.win(F,0.5,1.1,4.3,6.5)
 for t in (0.2,0.5,0.8): s.win(((-3,7.8),(8.2,7.8)),t,1.05,1.0,2.9); s.win(((-3,7.8),(8.2,7.8)),t,1.05,3.8,5.4)
 for t in (0.3,0.7): s.win(((5.3,-13.0),(9.6,-13.0)),t,1.0,1.0,2.7); s.win(((9.6,-13.0),(9.6,-1.5)),t,1.0,1.0,2.7)
 for t in (0.3,0.7):
  s.win(((-11.6,8.8),(-8.4,8.8)),t,0.75,8.3,10.1); s.win(((-8.4,5.6),(-11.6,5.6)),t,0.75,8.3,10.1)
 s.win(((-17,1),(-17,13.5)),0.5,1.1,4.3,6.5)
def refine(s):
 s.band(-17,-3,1,13.5,6.9,7.2,mat='trim',off=0.14); s.band(-3,8.2,-1.5,7.8,5.65,5.9,mat='trim',off=0.11)
 s.box(-16.6,-3.4,13.5,15.1,3.55,3.75,mat='roof'); s.box(-16.6,-3.4,13.5,15.1,7.0,7.2,mat='roof')
 # Documented square paneled Doric pillars (square, not round columns).
 for u in (-16,-12.8,-9.6,-6.4,-3.8): s.box(u-0.18,u+0.18,14.62,14.98,0.3,7.0,mat='trim')
 s.box(-2.6,7.6,7.8,9.2,3.25,3.45,mat='roof')
 for u in (-2,1.5,5,7.2): s.column(u,9.0,0.3,3.25,0.13)
 # Screened wing porch (photo): pale screen wall with dark screened openings.
 s.seg((-2.6,9.2),(7.6,9.2),0.3,3.25,mat='accent',off=0.02)
 for t in (0.2,0.5,0.8): s.win(((-2.6,9.2),(7.6,9.2)),t,1.6,0.9,2.9,mat='roof')
 s.steps(((-17,13.5),(-3,13.5)),0.5,w=2.2,top=0.4,n=3)
 for u,v,h0,h1 in ((-15.5,3,7.2,8.6),(-4.5,11,7.2,8.6),(6.5,5,5.8,7.3)): s.chimney(u,v,h0,h1,w=0.85)
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 7.2 m (two 11 ft ceilings + structure), flat cupola top 11.0 m, from text/photo; Overture height 5.98 m below eave, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
