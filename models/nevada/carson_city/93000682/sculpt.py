#!/usr/bin/env python3
"""Olcovich--Meyers House (214 W. King St., Carson City).
Evidence: Olcovich-Meyers House, 214 W King (1874-75, Victorian details c.1886). NPS Text Section 7 + Photos viewed. 1.5-story wood frame T-shape faces S, rear brick addition 1948, intersecting gable roof, stone/scored concrete foundation, elaborately ornamented front porch spiral columns/spooled frieze/brackets/balustrade above, bay windows panels+brackets under roofs, delicate bargeboard front/side gables, segmental-arch double-hung (bay straight lintels), panelled front door textured glass. Carriage house NW separate, NOT modelled.
MATCH: Top score 90, point-in-footprint, margin 60.1. Accepted; footprint 218 m2.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="93000682"; NAME="Olcovich--Meyers House"; GERS="11d56921-1d01-45cb-b01f-811288ac13ae"
ANG=0; EAVE=4.7; TOTAL=7.8
WALL=[0.88, 0.82, 0.7, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.34, 0.28, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-119.76848869999999,39.1641258)
FOOTPRINTS=[
 {'gersId': '11d56921-1d01-45cb-b01f-811288ac13ae', 'version': 2, 'outline': [[-119.7683974, 39.1642005], [-119.7685112, 39.1642012], [-119.7685118, 39.1641373], [-119.7685559, 39.1641375], [-119.7685569, 39.1640396], [-119.768399, 39.1640387], [-119.7683974, 39.1642005]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000036d5496c2df15dc051bea0850495434006a799492ff15dc063fb7f8b04954340c4e51d4c2ff15dc0e1c677730295434076e9150530f15dc00b462575029543405ea7470930f15dc0dd9fe63fff944340ddd1ff722df15dc0a1e35938ff94434036d5496c2df15dc051bea08504954340",-119.76848869999999,39.1641258)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    # Round 1: footprint lock + massing
    s.box(-7.0,7.0,-9.4,9.4,0,0.6,mat='trim')
    s.walls(-6.6,6.6,-9.0,-2.0,0.6,4.7)  # S front bar of T
    s.walls(-3.6,3.6,-2.0,8.8,0.6,4.7)  # rear stem (brick addition E part simplified)
    s.roof_gable(-6.6,6.6,-9.0,-2.0,4.7,7.6,axis='u',over=0.55)
    s.roof_gable(-3.6,3.6,-9.0,8.8,4.7,7.8,axis='v',over=0.55)  # front gable S
    s.walls(-6.6,-3.8,-10.2,-9.0,0.6,4.0,sides='ESW'); s.walls(3.8,6.6,-10.2,-9.0,0.6,4.0,sides='ESW')  # S bays
    s.roof_hip(-6.6,-3.8,-10.2,-9.0,4.0,4.7,0.9,over=0.3); s.roof_hip(3.8,6.6,-10.2,-9.0,4.0,4.7,0.9,over=0.3)
    # Round 2: openings / identity features
    for u in (-2.8,-1.0,1.0,2.8): s.column(u,-10.4,0.6,3.8,0.14)  # spiral porch columns approx
    s.box(-3.6,3.6,-10.8,-9.0,3.8,4.05,mat='trim')
    s.rail(((-3.6,-10.55),(3.6,-10.55)),4.05,4.95,n=14)  # balustrade above porch
    W((-3.6,-9.0),(3.6,-9.0),[0.5],1.25,0.7,3.5,'door'); W((-3.6,-9.0),(3.6,-9.0),[0.16,0.84],1.0,1.3,3.9,'arch')
    W((-6.6,-10.2),(-3.8,-10.2),[0.25,0.5,0.75],0.8,1.25,3.7); W((3.8,-10.2),(6.6,-10.2),[0.25,0.5,0.75],0.8,1.25,3.7)
    W((-6.6,-9.0),(-6.6,-2.0),[0.3,0.7],1.0,1.3,3.9,'arch'); W((6.6,-2.0),(6.6,-9.0),[0.3,0.7],1.0,1.3,3.9,'arch')
    W((-3.6,8.8),(3.6,8.8),[0.3,0.7],1.0,1.3,3.9,'arch')
    s.win(((-3.6,-9.0),(3.6,-9.0)),0.5,0.9,5.2,6.6,'arch')
    s.steps(((-3.6,-10.8),(3.6,-10.8)),0.5,w=2.4,top=0.6,n=3)
    # Round 3: materials / refinement (candidate, pending judge)
    s.band(-6.6,6.6,-9.0,-2.0,4.3,4.7,mat='trim',off=0.12)
    s.brackets(((-3.6,-10.7),(3.6,-10.7)),3.75,n=10)  # spooled frieze approx
    s.brackets(((-3.8,-9.35),(3.8,-9.35)),4.85,n=9)  # bargeboard approx
    s.chimney(0,3,6.8,8.5,0.8,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.7 m / ridge 7.8 m 1.5-story intersecting gables photo proportion; Overture 5.63 m ML between.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
