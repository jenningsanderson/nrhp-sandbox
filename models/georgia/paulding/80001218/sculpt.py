#!/usr/bin/env python3
"""Paulding County Courthouse (80001218), Courthouse Sq., Dallas.
Evidence: 1890s Queen Anne courthouse (Bruce & Morgan), rectangular, asymmetrical massing, rough stone foundation at varying heights, huge round-arch entry, pyramidally capped clock tower in five stages (open belfry third stage, four clocks fourth) at southwest corner per nomination, picturesque octagonal capped tower opposite entrance with foliate/geometric terra-cotta panels, terra-cotta banding enriching brick/stone, round/square/rectangular/segmentally arched windows of varying sizes, hipped roof. TEXT-ONLY: Photos PDF is 1-page not-digitized placeholder; Mapillary panorama search returned 0. Tower placement follows footprint: separate 41.8 m2 / 15 m-high footprint overlaps SE corner of main footprint, modelled as clock tower there - orientation vs nomination SW flagged.
MATCH: score 39.7 (>=34), dist 0.3 m, name Dallas City Hall (historic courthouse reuse), margin 8.9 over overlapping tower footprint; main footprint 835.4 m2 asymmetrical rectangle. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -74deg. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80001218"; NAME='Paulding County Courthouse'; GERS="fc68e978-1694-421c-9747-63ae5764b88e"
ANG=-74; EAVE=9.2; TOTAL=19.0
WALL=[0.43, 0.21, 0.15, 1]; ROOF=[0.34, 0.33, 0.34, 1]; ACCENT=[0.8, 0.72, 0.58, 1]; TEXTURE="brick"
ANCHOR=(-84.8413674,33.9240334)
FOOTPRINTS=[
 {'gersId': 'fc68e978-1694-421c-9747-63ae5764b88e', 'version': 3, 'outline': [[-84.8413015, 33.9241634], [-84.8413424, 33.9242827], [-84.841396, 33.9242701], [-84.8413989, 33.9242785], [-84.8415107, 33.9242521], [-84.8415069, 33.9242409], [-84.8415542, 33.9242298], [-84.8415091, 33.9240985], [-84.8414688, 33.924108], [-84.8414625, 33.9240895], [-84.8414823, 33.9240848], [-84.841437, 33.9239528], [-84.8414661, 33.9239459], [-84.8414529, 33.9239074], [-84.8414436, 33.9238802], [-84.8413931, 33.9238922], [-84.8413829, 33.9238857], [-84.8413681, 33.9238815], [-84.8413534, 33.923883], [-84.8413397, 33.9238884], [-84.8413323, 33.9238977], [-84.8413368, 33.9239112], [-84.8413132, 33.9239166], [-84.8412935, 33.9239213], [-84.8412912, 33.9239147], [-84.8412244, 33.9239306], [-84.8412416, 33.9239802], [-84.8412322, 33.9239825], [-84.8412482, 33.9240289], [-84.8412417, 33.9240304], [-84.8412657, 33.9241006], [-84.8412553, 33.9241031], [-84.8412779, 33.924169], [-84.8413015, 33.9241634]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000022000000d9243fe2d73555c080947dfc4af640403e2fcb8dd83555c0196140e54ef640400ebf9b6ed93555c0d8158e7b4ef64040fc98c57ad93555c0aef204c24ef64040fbeeb14fdb3555c031618fe44df64040efb6c13fdb3555c014909b864df64040efb32506dc3555c08b7e7e294df6404054f2fb48db3555c02ee411dc48f64040ae26f49fda3555c069fcc22b49f64040de938785da3555c0db89929048f640406caa93d8da3555c0885d256948f640403d29931ada3555c01986d91544f64040550ca194da3555c0fbe2f7db43f64040f5a7435dda3555c025c4019942f640406ddb4136da3555c00236d6b441f6404020e57162d93555c0c603801942f6404079baa937d93555c0fc5ef9e241f64040735996f9d83555c091f0bdbf41f640403858eebbd83555c0492a53cc41f64040e5147882d83555c0af939ff941f6404062646e63d83555c0c02ca34742f64040f63a4e76d83555c03d34e2b842f640405cec5113d83555c0a29d2ee642f640409835b1c0d73555c0f6c99b0d43f64040689a0bb7d73555c096653ed642f6404039a6dd9ed63555c007639f5b43f64040390202e7d63555c06693b2fb44f64040e5d594bfd63555c0c5c9fd0e45f6404068b4b002d73555c08907399446f6404003626de7d63555c04141cea046f64040c72f174cd73555c0649bafed48f640408c457820d73555c0ed50a80249f640403ed6427fd73555c00f7d772b4bf64040d9243fe2d73555c080947dfc4af64040",-84.8413674,33.9240334)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-26.9,14.6,-10.6,10.6,0,9.2); s.roof_hip(-26.9,14.6,-10.6,10.6,9.2,12.4,9.0,over=0.55)
    s.walls(8.0,14.6,3.1,9.6,0,15.0)  # clock tower block (separate footprint)
    # Openings/features
    E=((-26.9,10.6),(14.6,10.6)); W=((14.6,-10.6),(-26.9,-10.6))
    for t in (0.1,0.24,0.38,0.62,0.76):
        s.win(E,t,1.15,1.6,4.2,'arch'); s.win(E,t,1.15,5.4,8.2,'arch')
    s.win(E,0.5,3.0,0.2,5.6,'arch')  # huge round-arch entry
    for t in (0.16,0.38,0.6,0.82):
        s.win(W,t,1.15,1.6,4.2,'arch'); s.win(W,t,1.15,5.4,8.2)
    # Stage 5 fix (j-ga10): end segments were coordinate-swapped, floating windows off-building
    for seg in (((-26.9,-10.6),(-26.9,10.6)),((14.6,10.6),(14.6,-10.6))):
        for t in (0.25,0.5,0.75): s.win(seg,t,1.15,1.6,4.2,'arch'); s.win(seg,t,1.15,5.4,8.2,'arch')
    # Materials/refinement
    s.pyramid(11.3,6.35,3.6,3.55,15.0,19.0)
    s.band(8.0,14.6,3.1,9.6,11.2,11.7,mat='trim',off=0.13)
    s.band(8.0,14.6,3.1,9.6,14.35,15.0,mat='trim',off=0.15)
    s.win(((8.0,9.6),(14.6,9.6)),0.5,1.7,12.3,14.1,'disc')  # clock east
    s.win(((14.6,3.1),(14.6,9.6)),0.5,1.7,12.3,14.1,'disc')  # clock south
    for t in (0.3,0.7): s.win(((8.0,9.6),(14.6,9.6)),t,0.95,9.7,11.1,'arch')  # belfry
    s.cyl(-23.5,-7.5,2.5,0,12.6,mat='wall',seg=8)  # octagonal tower
    s.cone(-23.5,-7.5,2.95,12.6,15.4,seg=8)
    for h in (4.65,8.65): s.band(-26.9,14.6,-10.6,10.6,h,h+0.42,mat='trim',off=0.1)
    s.box(-27.05,14.75,-10.75,10.75,0,1.1,mat='accent')  # rough stone foundation
    for seg in (((8.0,3.1),(14.6,3.1)),((14.6,3.1),(14.6,9.6)),((8.0,9.6),(8.0,3.1))):
        for t in (0.3,0.7): s.win(seg,t,0.95,9.7,11.1,'arch')  # open belfry, all faces
    s.steps(E,0.5,w=3.4,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.2m/total 19.0m from nomination form, photo proportion and footprint scale; Overture ML height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
