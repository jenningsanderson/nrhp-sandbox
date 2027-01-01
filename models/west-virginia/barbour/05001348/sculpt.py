#!/usr/bin/env python3
"""Wilmoth, Bernard E., House (303 Dayton Blvd., Belington).
Evidence: Queen Anne/Craftsman house 1913, 2.5-story speckled tan brick, massed plan, corrugated steel cross-gable roof, dormers on all sides with patterned shingles and hipped roofs, dominant front Palladian dormer, circular ridge cresting, brick chimney, veranda on 1.5 sides with brick balustrade/supports and stone caps, protruding east/west bays, cut-stone steps. Photos: tan brick, steep cross gables, front dormer, full veranda with curved corner, bay windows.
MATCH: Point-in-footprint score 90, 161.5 m2 incl. veranda trace; accepted.
Frame u at 88 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="05001348"; NAME='Wilmoth, Bernard E., House'; GERS="a029325c-271e-4474-8eee-7c53ca0655c5"
ANG=88; EAVE=7.0; TOTAL=11.0
WALL=[0.78, 0.68, 0.52, 1]; ROOF=[0.36, 0.36, 0.38, 1]; ACCENT=[0.18, 0.21, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-79.93842988333333, 39.0292117)
FOOTPRINTS=[
 {'gersId': 'a029325c-271e-4474-8eee-7c53ca0655c5', 'version': 3, 'outline': [[-79.9385124, 39.0291581], [-79.9384042, 39.029155], [-79.9384026, 39.0291883], [-79.9383795, 39.0291876], [-79.9383747, 39.0292887], [-79.9385059, 39.0292925], [-79.9385124, 39.0291581]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000fd38509610fc53c0edf4de73bb834340755b7dd00efc53c0e8c1dd59bb834340cf5ec7c90efc53c082f63471bc83434028efe3680efc53c070b9556bbc83434034f9c1540efc53c039526cbbbf83434098e60c7b10fc53c050c24cdbbf834340fd38509610fc53c0edf4de73bb834340",-79.93842988333333,39.0292117)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    # Stage-5: roof simplified to documented cross-gable planes (hip base
    # removed), front Palladian dormer glazed, hipped patterned-shingle
    # dormers all sides, veranda wrapped 1.5 sides with curved corner,
    # brick balustrade/supports with stone caps, protruding side bays,
    # circular ridge cresting.
    s.box(-6.2,8.7,-4.5,8.5,0,0.7,mat='trim')
    s.walls(-4.5,8.7,-4.5,6.9,0.7,7.0)
    s.roof_gable(-4.5,8.7,-4.5,6.9,7.0,10.6,axis='u',over=0.35)
    s.roof_gable(-0.5,4.5,-4.5,6.9,7.0,10.6,axis='v',over=0.35)
    # ridge cresting along both ridges
    for u in [x*0.55 for x in range(-8,16)]: s.cyl(u,1.2,0.09,10.6,10.85,mat='accent',seg=6)
    for v in [x*0.55 for x in range(-8,13)]: s.cyl(2.0,v,0.09,10.6,10.85,mat='accent',seg=6)
    # protruding side bays (above veranda on v+ side)
    for sgn in (-1,1):
        va,vb=(6.9,7.75) if sgn>0 else (-5.35,-4.5)
        h0=4.15 if sgn>0 else 0.7
        s.walls(0.6,3.4,va,vb,h0,6.6); s.box(0.45,3.55,va-0.12,vb+0.12,6.6,6.85,mat='roof')
        vf=vb if sgn>0 else va
        # stage-6: two sash floors with a band, not tall glazed doors
        W(((0.6,vf),(3.4,vf)),[0.3,0.7],0.75,h0+0.55,min(h0+2.5,4.0))
        W(((0.6,vf),(3.4,vf)),[0.3,0.7],0.75,4.55,6.3)
        s.seg((0.6,vf),(3.4,vf),4.15,4.42,mat='trim',off=0.06)
    # veranda: front run + side return (1.5 sides), curved corner
    # Stage-6: veranda roof rebuilt as two clean continuous slabs + a
    # curved corner disc at one height (no intersecting shed shards),
    # with a trim fascia so the plane reads as one roof.
    s.box(-6.2,-4.5,-4.5,6.9,0.7,1.05,mat='trim')
    s.box(-6.2,3.5,6.9,8.5,0.7,1.05,mat='trim')
    s.cyl(-4.5,6.9,1.75,0.7,1.05,mat='trim',seg=16)  # curved corner deck
    s.box(-6.45,-4.35,-4.65,7.05,3.62,3.88,mat='roof')   # front veranda plane
    s.box(-6.45,3.65,6.75,8.75,3.62,3.88,mat='roof')     # side return plane
    s.cyl(-4.5,6.9,1.98,3.62,3.88,mat='roof',seg=16)     # curved corner, same plane
    s.box(-6.5,-6.32,-4.65,7.05,3.42,3.66,mat='trim')    # fascia
    s.box(-6.45,3.65,8.57,8.75,3.42,3.66,mat='trim')
    for v in (-4.0,-1.0,2.0,5.0,6.6):
        s.box(-6.15,-5.65,v-0.25,v+0.25,1.05,3.35,mat='wall')
        s.box(-6.22,-5.58,v-0.32,v+0.32,3.35,3.58,mat='trim')  # stone cap
    for u in (-3.0,0.0,3.0):
        s.box(u-0.25,u+0.25,7.95,8.45,1.05,3.35,mat='wall')
        s.box(u-0.32,u+0.32,7.88,8.52,3.35,3.58,mat='trim')
    # brick balustrade with stone coping
    s.box(-6.2,-5.95,-4.5,6.9,1.05,1.8,mat='wall'); s.box(-6.28,-5.88,-4.5,6.9,1.8,1.95,mat='trim')
    s.box(-6.2,3.5,8.25,8.5,1.05,1.8,mat='wall'); s.box(-6.2,3.5,8.18,8.58,1.8,1.95,mat='trim')
    W(((-6.2,-4.5),(-6.2,6.9)),[0.5],1.4,1.05,3.8,'door')
    W(((-4.5,-4.5),(-4.5,6.9)),[0.2,0.8],1.1,1.4,3.8); W(((-4.5,-4.5),(-4.5,6.9)),[0.2,0.5,0.8],1.0,4.6,6.6)
    W(((8.7,-4.5),(8.7,6.9)),[0.25,0.5,0.75],1.05,1.4,3.8); W(((8.7,-4.5),(8.7,6.9)),[0.25,0.5,0.75],0.95,4.6,6.6)
    W(((-4.5,6.9),(8.7,6.9)),[0.62,0.88],1.05,1.4,3.8); W(((-4.5,6.9),(8.7,6.9)),[0.62,0.88],0.95,4.6,6.6)
    W(((-4.5,-4.5),(8.7,-4.5)),[0.62,0.88],1.05,1.4,3.8); W(((-4.5,-4.5),(8.7,-4.5)),[0.62,0.88],0.95,4.6,6.6)
    # dominant front Palladian dormer, glazed, patterned shingles
    # Stage-6: Palladian dormer rebuilt legible - trim-framed front
    # panel, separated arched centre + side lights, cornice, hipped cap.
    s.walls(-5.35,-4.2,-0.35,2.75,7.0,9.25)
    s.box(-5.62,-5.3,-0.55,2.95,7.05,9.3,mat='trim')        # framed front panel
    s.box(-5.55,-4.05,-0.6,3.0,9.25,9.5,mat='trim')       # dormer cornice
    s.pyramid(-4.8,1.2,0.85,1.85,9.5,10.45)
    for h in (7.55,8.05,8.55):  # patterned-shingle cheeks only
        s.seg((-5.35,-0.35),(-4.2,-0.35),h,h+0.12,mat='accent',off=0.04)
        s.seg((-4.2,2.75),(-5.35,2.75),h,h+0.12,mat='accent',off=0.04)
    W(((-5.66,-0.35),(-5.66,2.75)),[0.5],0.8,7.3,9.1,'arch')
    W(((-5.66,-0.35),(-5.66,2.75)),[0.14,0.86],0.44,7.3,8.75)
    for vv in (0.42,1.98): s.box(-5.7,-5.58,vv-0.07,vv+0.07,7.2,9.15,mat='trim')
    # hipped patterned-shingle dormers, remaining sides
    for args in [(2.0,6.2,'N'),(2.0,-3.8,'S'),(8.0,1.2,'E')]:
        u,v,face=args; s.dormer(u,v,face,7.4,w=1.3,h=1.4,depth=1.3)
    s.pyramid(2.0,6.85,0.85,0.85,9.35,10.0); s.pyramid(2.0,-4.45,0.85,0.85,9.35,10.0)
    s.pyramid(8.65,1.2,0.85,0.85,9.35,10.0)
    # stage-6: explicit dormer glazing, no blank banded triangles
    W(((1.35,6.88),(2.65,6.88)),[0.5],0.7,7.65,8.65); W(((1.35,-4.48),(2.65,-4.48)),[0.5],0.7,7.65,8.65)
    W(((8.68,0.55),(8.68,1.85)),[0.5],0.7,7.65,8.65)
    s.band(-4.5,8.7,-4.5,6.9,6.65,7.0,mat='trim',off=0.08)
    s.chimney(6.8,4.8,8.0,11.4,w=0.85)
    s.steps(((-6.2,-4.5),(-6.2,6.9)),0.5,w=2.2,top=1.05,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0 m / total 11.0 m from nomination description + photo proportion; Overture height 5.464415550231934 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
