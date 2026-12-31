#!/usr/bin/env python3
"""Giroux Furniture Company Building (06001010), St. Albans, Franklin County, VT.
Evidence: Large two-story brick-veneer wood-frame commercial/warehouse in two halves, c.1896 feed store and 1905 carriage/wagon shop (Section 7).
Evidence: Roughly triangular building at Lake/Catherine/Market, east facade 115ft, shallow gable south half and hipped north half with turbine vents.
Evidence: 1955 one-story glass storefront wraps north/west with flat overhang; corbelled cornice and splayed lintels. Photos placeholder; Text photo log only.
Match: reassigned within candidates: triangular 2cf3dcb7 chosen over rectangular duplicate for documented triangular plan. Chosen 2cf3dcb7-b301-42aa-b2aa-901e615cdcdb score 24.1 dist 15.9m.
Footprint problem: duplicate/complex: triangular footprint merges two halves + storefront; prism massing approximates wedge
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -15.4 deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (independent judge stage 3, mean 2.20 HELD): glazed 1955 storefront wrap with mullions and recessed entries, two turbine vents, corbelled cornice, splayed lintels, diagonal wedge wall."""
import sys
from pathlib import Path
REF="06001010"; NAME='Giroux Furniture Company Building'; GERS="2cf3dcb7-b301-42aa-b2aa-901e615cdcdb"
ANG=-15.4; EAVE=7.2; TOTAL=10.4
WALL=[0.52, 0.25, 0.18, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.13, 0.17, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-73.0857132, 44.81252213333334)
FOOTPRINTS=[
 {'gersId': '2cf3dcb7-b301-42aa-b2aa-901e615cdcdb', 'version': 1, 'outline': [[-73.08553, 44.812601], [-73.0858276, 44.8126596], [-73.0858475, 44.8124928], [-73.0858505, 44.8124684], [-73.0856709, 44.8124587], [-73.0855527, 44.8124523], [-73.08553, 44.812601]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000ec34d252794552c034d93f4f0368464007c60b337e4552c0e663d23a05684640603c83867e4552c0241e9ac3ff674640197618937e4552c04884ebf6fe674640026ecca17b4552c0e3ec8ca5fe674640682508b2794552c0ad07dd6ffe674640ec34d252794552c034d93f4f03684640",-73.0857132,44.81252213333334)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    s.walls(-12.0,8.0,-6.0,12.2,0,7.2)
    s.roof_gable(-12.0,8.0,-6.0,12.2,7.2,9.2,axis='u')
    s.walls(5.0,14.3,-5.9,4.0,0,6.6)
    s.roof_hip(5.0,14.3,-5.9,4.0,6.6,8.8,3.0)
    W(((-12.0,-6.0),(8.0,-6.0)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.15,1.0,3.1,'rect')
    W(((8.0,12.2),(-12.0,12.2)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.15,1.0,3.1,'rect')
    W(((-12.0,12.2),(-12.0,-6.0)),[0.1, 0.3, 0.5, 0.7, 0.9],1.15,1.0,3.1,'rect')
    W(((8.0,-6.0),(8.0,12.2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.15,1.0,3.1,'rect')
    W(((-12.0,-6.0),(8.0,-6.0)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.15,4.3,6.7,'rect')
    W(((8.0,12.2),(-12.0,12.2)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.15,4.3,6.7,'rect')
    W(((-12.0,12.2),(-12.0,-6.0)),[0.1, 0.3, 0.5, 0.7, 0.9],1.15,4.3,6.7,'rect')
    W(((8.0,-6.0),(8.0,12.2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.15,4.3,6.7,'rect')
    W(((5.0,-5.9),(14.3,-5.9)),[0.167, 0.5, 0.833],1.15,1.0,3.0,'rect')
    W(((14.3,4.0),(5.0,4.0)),[0.167, 0.5, 0.833],1.15,1.0,3.0,'rect')
    W(((5.0,4.0),(5.0,-5.9)),[0.167, 0.5, 0.833],1.15,1.0,3.0,'rect')
    W(((14.3,-5.9),(14.3,4.0)),[0.167, 0.5, 0.833],1.15,1.0,3.0,'rect')
    W(((5.0,-5.9),(14.3,-5.9)),[0.167, 0.5, 0.833],1.15,4.2,6.2,'rect')
    W(((14.3,4.0),(5.0,4.0)),[0.167, 0.5, 0.833],1.15,4.2,6.2,'rect')
    W(((5.0,4.0),(5.0,-5.9)),[0.167, 0.5, 0.833],1.15,4.2,6.2,'rect')
    W(((14.3,-5.9),(14.3,4.0)),[0.167, 0.5, 0.833],1.15,4.2,6.2,'rect')
    s.win(((-12.0,-6.0),(8.0,-6.0)),0.5,1.25,0.25,2.85,'door')
    # diagonal wedge wall of the triangular plan (no overlay prism)
    s.seg((8.0,12.2),(14.3,-4.1),0,6.6,mat='wall')
    for t in (0.18,0.42,0.66,0.88):
        s.win(((8.0,12.2),(14.3,-4.1)),t,1.15,4.2,6.2); s.win(((8.0,12.2),(14.3,-4.1)),t,1.15,1.0,3.0)
    # 1955 glass storefront wrap: dark glazing, mullions, recessed entries, overhang
    s.box(-9.0,8.0,-8.8,-6.2,0,3.4,mat='accent'); s.box(-9.3,8.3,-9.1,-6.0,3.4,3.72,mat='roof')
    for u in (-8.6,-5.6,-2.6,0.4,3.4,6.4,7.8): s.box(u-0.11,u+0.11,-8.92,-8.68,0,3.4,mat='trim')
    for u in (-4.1,1.9): s.win(((-9.0,-8.8),(8.0,-8.8)),(u+9)/17,1.5,0.15,3.2,'door')
    s.band(-12.0,8.0,-6.0,12.2,6.6,6.92,mat='wall',off=0.1); s.band(-12.0,8.0,-6.0,12.2,6.92,7.2,mat='trim',off=0.14)  # corbelled cornice
    for u,v in ((-6,3),(3,3)):  # turbine vents
        s.cyl(u,v,0.42,8.7,9.7,mat='trim',seg=10); s.cone(u,v,0.68,9.7,10.4,mat='roof',seg=10)
    for u in (-10,-6.7,-3.3,0,3.3,6.7):  # splayed lintels over upper front windows
        s.box(u-0.78,u+0.78,-6.24,-5.96,6.74,7.0,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m/ridge 9.2m two-story commercial; Overture height null for chosen duplicate.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
