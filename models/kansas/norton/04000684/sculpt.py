#!/usr/bin/env python3
"""Barbeau House (04000684), 210 E. Washington Ave., Lenora.
Evidence: c.1902 2.5-story frame Queen Anne, lap siding, limestone/concrete foundation, stated 78x46ft overall incl porches, SW turret triangular base to quadrilateral upper with 18ft six-sided cone, fish-scale shingle band at 2nd floor, steep hip roof intersected by dominant gables (south center bay gable with diamond lattice/sunburst, west formal-entry gable porch spindlework), full-length south porch wrapping projecting bay, west+east porches, 3 red brick chimneys, double-hung windows. Photos 1,3,5 viewed (south/north/east).
MATCH: Chosen 3f8bb9c8 210.9m2 19.1x11.4m L-shaped, dist2.5 score37.5 margin24.3, height5.3 (ML, understates). Footprint smaller than stated 23.8x14.0m overall - porches excluded/ML shrink; identity confident.
Frame: u at 0deg, U -6.98..12.12, V -6.09..5.34 from footprint outline; anchor=ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="04000684"; NAME='Barbeau House'; GERS="3f8bb9c8-eeaa-4544-9748-7b904565793a"
ANG=0; EAVE=7.0; TOTAL=12.6
U0=-6.98; U1=12.12; V0=-6.09; V1=5.34; W=U1-U0; D=V1-V0
WALL=[0.8, 0.77, 0.68, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.24, 0.22, 0.2, 1]; TEXTURE="siding"
ANCHOR=(-100.00039546666666,39.61079363333334)
FOOTPRINTS=[{'gersId': '3f8bb9c8-eeaa-4544-9748-7b904565793a', 'version': 4, 'outline': [[-100.0002542, 39.6107385], [-100.0002542, 39.6108419], [-100.0004554, 39.6108419], [-100.0004554, 39.6108005], [-100.0004768, 39.6108005], [-100.0004768, 39.6107385], [-100.0002542, 39.6107385]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000f22b312a040059c03cf4ddad2cce4340f22b312a040059c064c33f1130ce4340d3061676070059c064c33f1130ce4340d3061676070059c0b3f0f5b52ece4340081ad8cf070059c0b3f0f5b52ece4340081ad8cf070059c03cf4ddad2cce4340f22b312a040059c03cf4ddad2cce4340",-100.00039546666666,39.61079363333334)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing
    s.walls(-5.14,U1,V0,V1,0,EAVE)
    s.walls(U0,-5.14,V0,0.76,0,EAVE)
    s.roof_hip(-5.14,U1,V0,V1,EAVE,10.6,inset=4.2,over=0.35)
    s.cyl(U0+1.15,V0+1.15,1.55,0,8.6,mat='wall',seg=6)
    s.cone(U0+1.15,V0+1.15,1.95,8.6,12.6,mat='roof',seg=6)
    # Stage 2 openings
    Sf=((U0,V0),(U1,V0)); Nf=((U1,V1),(-5.14,V1)); Ef=((U1,V0),(U1,V1)); Wf=((U0,0.76),(U0,V0))
    for t in (0.3,0.44,0.62,0.78,0.92):
        s.win(Sf,t,1.0,1.0,3.3); s.win(Sf,t,1.0,4.4,6.5)
    s.win(Sf,0.53,1.15,0.35,2.9,'door')
    for t in (0.18,0.42,0.66,0.88):
        s.win(Nf,t,1.0,1.0,3.3); s.win(Nf,t,1.0,4.4,6.5)
    for t in (0.3,0.62):
        s.win(Ef,t,1.0,1.0,3.3); s.win(Ef,t,1.0,4.4,6.5)
    s.win(Wf,0.5,1.1,0.35,2.9,'door'); s.win(Wf,0.5,0.95,4.4,6.5)
    # Stage 3 refinement
    s.band(-5.14,U1,V0,V1,3.85,4.35,mat='accent',off=0.07)
    # south full-length porch + west porch
    s.box(-4.6,U1-0.4,V0-1.9,V0,0.55,0.75,mat='trim')
    s.roof_shed_v(-4.6,U1-0.4,V0-1.9,V0,3.55,4.05,over=0.18)
    for u in (-4.4,-1.5,1.5,4.5,7.5,10.5): s.column(u,V0-1.72,0.75,3.55,0.09)
    s.rail(((-4.5,V0-1.78),(11.4,V0-1.78)),0.75,1.55,n=18)
    s.box(U0-1.7,U0,V0+0.4,0.6,0.55,0.75,mat='trim')
    s.roof_gable(U0-1.7,U0,V0+0.4,0.6,3.7,4.9,axis='u',over=0.18)
    for v in (V0+0.6,0.4): s.column(U0-1.52,v,0.75,3.7,0.09)
    # south center gable bay + west gable
    s.dormer(2.6,V0+0.9,'S',6.4,w=3.4,h=2.2,depth=2.6)
    s.dormer(-5.9,-2.6,'W',6.4,w=3.0,h=2.0,depth=2.4)
    s.box(1.1,4.1,V0-0.55,V0,0.7,6.6,mat='wall')
    s.win(((1.1,V0-0.55),(4.1,V0-0.55)),0.32,0.95,4.4,6.4); s.win(((1.1,V0-0.55),(4.1,V0-0.55)),0.68,0.95,4.4,6.4)
    for u,v,h in ((-3.5,0.5,11.3),(3.2,0.2,10.9),(9.6,0.4,11.2)): s.chimney(u,v,8.6,h,0.85)
    s.column(U0+1.15,V0+1.15,12.5,13.4,0.045,mat='trim')
    s.steps(Sf,0.53,w=2.0,top=0.6,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 12.6m from nomination dimensions/photo proportion; Overture height 5.312401294708252 not relied on.",photo_credit="NRHP nomination text/photos")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
