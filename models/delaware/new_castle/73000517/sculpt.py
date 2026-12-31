#!/usr/bin/env python3
"""Naudain, Arnold S., House (S of Middletown on DE 71, Middletown).
Evidence: NPS Text Sec.7 + Photos p.1 viewed (west front). Quoted: 'five-bay, 2 1/2-story center block'; 'To the south is a two-story wing'; 'belt course appears only on the front, or west, wall'; 'square-paned transom light surmounts the door which marks the center bay'; 'hipped roof ... pierced only by the two chimneys'; 'covered with ashlar-scored stucco ... Flemish bond brickwork of the west wall'. Photo: stuccoed brick, white sash, lower south wing with own chimney.
MATCH: top candidate chosen, score 105.9, dist 0.0 m, area 197.7 m2, Overture name 'Arnold S. Naudain House'; footprint_problem=none. Main 5-bay 2.5-storey stucco/brick block with hipped roof and 2 chimneys, lower 2-storey south wing, small rear protrusion; former east wing and Victorian porch absent per text, not modelled.
Frame u at 97.8 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="73000517"; NAME="Naudain, Arnold S., House"; GERS="4769b48b-9442-41bc-9650-fcead1bbc7a5"
ANG=97.8; EAVE=6.4; TOTAL=9.4
WALL=[0.62, 0.52, 0.42, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="ashlar"
ANCHOR=(-75.70347473333334, 39.420923244444445)
FOOTPRINTS=[
 {'gersId': '4769b48b-9442-41bc-9650-fcead1bbc7a5', 'version': 2, 'outline': [[-75.7034826, 39.4210318], [-75.7035738, 39.4210214], [-75.7035382, 39.4208229], [-75.7034494, 39.4208311], [-75.7034531, 39.420866], [-75.7034102, 39.420866], [-75.7034172, 39.4209222], [-75.7034655, 39.420916], [-75.7034826, 39.4210318]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000008613e2db05ed52c0bbc9b95ee4b54340a354675a07ed52c044f57b07e4b54340261f16c506ed52c035745886ddb5434003d9a15005ed52c0e2d121cbddb5434045b1266005ed52c0c9ffe4efdeb543400f2b37ac04ed52c0c9ffe4efdeb54340695c93c904ed52c0879455c7e0b543405017299405ed52c07b2e5393e0b543408613e2db05ed52c0bbc9b95ee4b54340",-75.70347473333334,39.420923244444445)
T,_th=uv_transform(ANG)
def massing(s):
 s.walls(0,12,-0.7,6.9,0,6.4); s.roof_hip(0,12,-0.7,6.9,6.4,9.2,inset=3.0,over=0.4)
 s.walls(-10.4,0,-0.7,6.9,0,5.5); s.roof_hip(-10.4,0,-0.7,6.9,5.5,7.9,inset=2.8,over=0.35)
 s.walls(-7,-0.9,-4.8,-0.7,0,4.0); s.roof_shed_v(-7,-0.9,-4.8,-0.7,3.6,4.4)
def openings(s):
 F=((0,6.9),(12,6.9))
 for t in (0.12,0.31,0.69,0.88): s.win(F,t,1.05,1.0,3.0); s.win(F,t,1.05,3.9,5.9)
 s.win(F,0.5,1.25,0.3,3.0,'door'); s.win(F,0.5,1.05,3.9,5.9)
 G=((-10.4,6.9),(0,6.9))
 for t in (0.28,0.72): s.win(G,t,1.0,3.6,5.1)
 s.win(G,0.28,1.0,1.0,2.8); s.win(G,0.78,1.15,0.3,2.8,'door')
 for t in (0.3,0.7): s.win(((12,-0.7),(12,6.9)),t,1.0,1.0,3.0); s.win(((12,-0.7),(12,6.9)),t,1.0,3.9,5.9)
 for t in (0.25,0.75): s.win(((12,-0.7),(0,-0.7)),t,1.0,1.0,3.0)
def refine(s):
 s.box(-0.1,12.1,6.82,7.02,3.35,3.6,mat='trim')
 s.band(0,12,-0.7,6.9,6.15,6.4,mat='trim',off=0.11); s.band(-10.4,0,-0.7,6.9,5.3,5.5,mat='trim',off=0.09)
 s.steps(((0,6.9),(12,6.9)),0.5,w=2.0,top=0.4,n=3)
 for u in (1.2,10.8): s.chimney(u,3.1,8.0,9.7,w=0.95)
 s.chimney(-9.4,3.1,6.6,8.3,w=0.85)
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 6.4/hip ridge 9.2 m, chimneys 9.7, from 2.5-storey photo; Overture height 5.19 m below eave, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
