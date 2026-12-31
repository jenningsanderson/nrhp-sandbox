#!/usr/bin/env python3
"""Carpenter-Lippincott House (5620 Kennett Pike, Centreville).
Evidence: Text: 'three-story, stuccoed stone structure...c.1840. Consisting of two, well-defined rectangular blocks, the main block is surmounted by a square cupola on its low-hipped roof with projecting eaves'; third-floor windows 2/3 second-floor size, paired brackets; second floor louvered shutters; 'Surrounding the first floor is an enclosed porch with cast iron lattice work'; 1-story frame garage behind (second contributing building, not in footprint - not modelled). Photos: main block+wing facing south, enclosed glazed porch, cupola; principal facade doorway with cast-iron lattice.
MATCH: Top candidate: exact name, score 62.9, dist 2.1 m, area 367.0 m2. Two offset rectangles in 27-deg frame: NE main block, SW wing; SE enclosed porch strip.
Frame ANG=27 deg: u along footprint long axis/facade, v across; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001388"; NAME='Carpenter-Lippincott House'; GERS="e7da367f-4c1d-425a-9829-950de836ca7f"
ANG=27; EAVE=9.6; TOTAL=13.2
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.28, 0.29, 0.31, 1]; ACCENT=[0.12, 0.14, 0.16, 1]; TEXTURE="stucco"
ANCHOR=(-75.616729475, 39.8181837625)
FOOTPRINTS=[
 {'gersId': 'e7da367f-4c1d-425a-9829-950de836ca7f', 'version': 1, 'outline': [[-75.6168849, 39.8180979], [-75.6167388, 39.8181486], [-75.6167052, 39.8181041], [-75.6165442, 39.818168], [-75.6166167, 39.8182751], [-75.6166944, 39.8182421], [-75.6167147, 39.8182619], [-75.6169369, 39.8181724], [-75.6168849, 39.8180979]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000005cb9cd0a7be752c090b6966eb7e84340270b04a678e752c05422e417b9e843407b51161978e752c09c1c99a2b7e8434077e2cd7575e752c01e51a1bab9e84340b72ae4a576e752c0c9d00c3dbde8434016e8c9eb77e752c0edda3928bce8434099ddee4078e752c00b0852cebce84340854ce8e47be752c0b33e8adfb9e843405cb9cd0a7be752c090b6966eb7e84340",-75.616729475,39.8181837625)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-2.0,13.0,-6.2,4.5,0,9.6)  # main block NE
    s.roof_hip(-2.0,13.0,-6.2,4.5,9.6,11.2,inset=3.2,over=0.55)  # low hip, projecting eaves
    s.walls(-16.2,-2.0,-2.8,6.8,0,8.6)  # SW wing block
    s.roof_hip(-16.2,-2.0,-2.8,6.8,8.6,10.0,inset=2.8,over=0.5)
    s.walls(-16.2,13.0,-8.7,-6.0,0,3.3,sides="SEW")  # enclosed porch, SE front (main)
    s.walls(-16.2,-2.0,-5.4,-2.8,0,3.3,sides="SEW")  # enclosed porch, wing front
    s.box(-16.4,13.2,-8.9,-5.8,3.3,3.55,mat='roof'); s.box(-16.4,-1.8,-5.6,-2.6,3.3,3.55,mat='roof')
def openings(s):
    for t in (0.18,0.42,0.66,0.88):
        s.win(((-2,-6.2),(13,-6.2)),t,1.15,4.3,7.0); s.win(((-2,-6.2),(13,-6.2)),t,0.95,7.7,9.25)
        s.win(((-16.2,-8.7),(13,-8.7)),t,1.9,0.55,3.05)  # glazed enclosed porch
    for t in (0.25,0.55,0.85):
        s.win(((-16.2,-2.8),(-2,-2.8)),t,1.1,4.1,6.6); s.win(((-16.2,-2.8),(-2,-2.8)),t,0.9,7.2,8.35)
        s.win(((13,4.5),(-2,4.5)),t,1.05,4.3,7.0); s.win(((13,4.5),(-2,4.5)),t,0.9,7.7,9.25)
    s.win(((13,-6.2),(13,4.5)),0.5,1.2,0.4,3.1,"door"); s.win(((13,-6.2),(13,4.5)),0.35,1.1,4.3,7.0); s.win(((13,-6.2),(13,4.5)),0.65,0.95,7.7,9.25)
    s.win(((-16.2,6.8),(-16.2,-2.8)),0.5,1.05,4.1,6.6)
def refine(s):
    s.walls(3.4,7.6,-2.9,1.3,10.7,12.5)  # square cupola
    s.pyramid(5.5,-0.8,2.45,2.45,12.5,13.2)
    for t in (0.25,0.5,0.75):
        s.win(((3.4,-2.9),(7.6,-2.9)),t,0.75,11.0,12.25); s.win(((7.6,1.3),(3.4,1.3)),t,0.75,11.0,12.25)
    s.brackets(((-2,-6.5),(13,-6.5)),9.6,n=14); s.brackets(((-16.2,-3.1),(-2,-3.1)),8.6,n=12)  # paired eave brackets approx
    s.band(-2,13,-6.2,4.5,9.3,9.6,mat='trim',off=0.1); s.band(-16.2,-2,-2.8,6.8,8.3,8.6,mat='trim',off=0.1)
    s.band(-2,13,-6.2,4.5,3.55,3.8,mat='trim',off=0.07)
    s.chimney(11.5,2.5,10.2,11.6,0.9); s.chimney(-14.5,4.5,9.2,10.5,0.9)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Three-story main block: eave 9.6 m, low-hip ridge 11.2 m, square cupola to 13.2 m; wing eave 8.6 m. No Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
