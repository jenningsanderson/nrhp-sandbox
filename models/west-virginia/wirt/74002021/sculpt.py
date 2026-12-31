#!/usr/bin/env python3
"""Beauchamp-Newman House (Court St., Elizabeth).
Evidence: Brick house c.1840, common bond, stone lintels/sills/foundation, simple brick cornice; west plain gable, southern stepped gable, SE corner hipped; doors north/east lower-right, south near centre; c.1900 2-story wood section NW corner. Photo facing south: 2-story brick, 3 bays, white-trimmed sash, centre door, low gable roof.
MATCH: Name-sim 1.00 dist 19.3 m score 45.7, 147 m2 irregular footprint incl. NW wood addition; accepted on name+address convergence over nearer unnamed candidate.
Frame u at 70 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="74002021"; NAME='Beauchamp-Newman House'; GERS="25f68d13-0e4f-4816-b8b2-d422882655a4"
ANG=70; EAVE=5.8; TOTAL=8.4
WALL=[0.5, 0.26, 0.2, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.85, 0.83, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-81.3935787875, 39.0644680625)
FOOTPRINTS=[
 {'gersId': '25f68d13-0e4f-4816-b8b2-d422882655a4', 'version': 2, 'outline': [[-81.3936523, 39.0644633], [-81.3936723, 39.0644304], [-81.3935552, 39.0643921], [-81.3935259, 39.0644142], [-81.3934766, 39.0645183], [-81.3935421, 39.064538], [-81.3935729, 39.0644866], [-81.393633, 39.0645016], [-81.3936523, 39.0644633]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, P, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000b19f6a99315954c068a55a5540884340d5754ded315954c0216f5e413f884340ed4a2602305954c075cf15003e88434041a841872f5954c0f23279b93e884340712f7ab82e5954c02c3fba2242884340594634cb2f5954c0b4acfbc742884340e185634c305954c0df03cf184188434016687748315954c01445a39641884340b19f6a99315954c068a55a5540884340",-81.3935787875,39.0644680625)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-5 fix: explicit stepped southern gable + hipped SE corner, plain
    # west gable, NW c.1900 wood section in siding material, south 3-bay
    # centre-door elevation, stone lintels/sills
    s.walls(-7.2,2.2,-6.4,6.2,0,0.7,mat='trim')  # stone foundation/watertable
    s.walls(-7.2,2.2,-6.4,6.2,0.7,5.8)  # brick main block c.1840
    s.roof_gable(-7.2,2.2,-6.4,6.2,5.8,8.4,axis='u',over=0.28)
    s.roof_hip(-7.2,-4.4,3.4,6.2,5.8,7.7,inset=1.35,over=0.3)  # hipped SE corner over gable slope
    for k in range(5):  # stepped southern gable (u=-7.2 end), steps up both slopes
        vo=6.2-k*1.24; h=5.8+k*0.52
        s.box(-7.5,-7.14,vo-1.24,vo,h,h+0.56,mat='wall')
        s.box(-7.5,-7.14,-vo,-vo+1.24,h,h+0.56,mat='wall')
        s.box(-7.54,-7.1,vo-1.24,vo,h+0.56,h+0.68,mat='trim')
        s.box(-7.54,-7.1,-vo,-vo+1.24,h+0.56,h+0.68,mat='trim')
    s.walls(2.2,8.3,-6.4,-0.3,0,0.7,mat='trim')
    s.walls(2.2,8.3,-6.4,-0.3,0.7,5.4,mat='trim')  # NW c.1900 wood/aluminum-siding section
    for h in (1.9,3.3,4.7): s.band(2.2,8.3,-6.4,-0.3,h,h+0.08,mat='roof',off=0.04)  # siding shadow lines
    s.roof_hip(2.2,8.3,-6.4,-0.3,5.4,7.6,inset=2.2,over=0.28)
    W(((-7.2,-6.4),(2.2,-6.4)),[0.22,0.78],1.05,1.2,3.4)  # south 3-bay elevation
    W(((-7.2,-6.4),(2.2,-6.4)),[0.5],1.1,0.7,3.05,'door')  # centre door
    W(((-7.2,-6.4),(2.2,-6.4)),[0.22,0.5,0.78],1.05,3.9,5.5)
    for u in (-5.13,-2.5,0.13):  # stone lintels + sills, south elevation
        for h1 in (3.4,5.5):
            s.seg((u-0.68,-6.48),(u+0.68,-6.48),h1+0.08,h1+0.3,mat='trim',off=0.05)
            s.seg((u-0.68,-6.48),(u+0.68,-6.48),h1-2.42,h1-2.22,mat='trim',off=0.05)
    W(((-7.2,-6.4),(-7.2,6.2)),[0.22,0.78],1.0,1.2,3.4); W(((-7.2,-6.4),(-7.2,6.2)),[0.22,0.5,0.78],1.0,3.9,5.5)
    W(((-7.2,6.2),(2.2,6.2)),[0.25,0.55],1.0,1.2,3.4); W(((-7.2,6.2),(2.2,6.2)),[0.25,0.55,0.85],1.0,3.9,5.5)
    W(((-7.2,6.2),(2.2,6.2)),[0.88],1.05,0.7,3.0,'door')  # north door, lower right
    for seg,ts in [(((2.2,-6.4),(8.3,-6.4)),[0.3,0.7]),(((8.3,-6.4),(8.3,-0.3)),[0.5])]:
        for t in ts:  # dark sash on light siding section
            s.win(seg,t,1.0,1.2,3.2,'rect',mat='roof'); s.win(seg,t,1.0,3.7,5.1,'rect',mat='roof')
    s.win(((8.3,-6.4),(8.3,-0.3)),0.18,1.0,0.7,2.95,'door',mat='roof')  # east door, lower right
    s.band(-7.2,2.2,-6.4,6.2,5.5,5.8,mat='wall',off=0.1)  # simple brick cornice
    s.band(-7.2,2.2,-6.4,6.2,5.32,5.5,mat='trim',off=0.06)
    s.band(-7.2,2.2,-6.4,6.2,0.55,0.82,mat='trim',off=0.1)  # watertable
    s.chimney(-6.4,0,6.8,8.9,w=1.0); s.chimney(1.4,0,6.8,8.9,w=1.0)
    s.steps(((-7.2,-6.4),(2.2,-6.4)),0.5,w=1.8,top=0.7,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.8 m / total 8.4 m from nomination description + photo proportion; Overture height 4.6273884773254395 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
