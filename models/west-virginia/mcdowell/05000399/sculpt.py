#!/usr/bin/env python3
"""Ashland Company Store (WV 17, Ashland).
Evidence: c.1907 two-story brick company store/office, L-shaped two wings on brick/stone foundation, painted forest-green and very light green two-tone, low hipped roof green asphalt/rolled roofing with wide beaded-fir overhang, south short facade 5 doors + display windows under 6 2/2 sash, west long wing 8 bays 2/2 sash with display windows flanking store entry, concrete/stone sills and lintels, one-story north extension; separate wooden gym not modelled. Section 7 + Photos viewed (pale painted brick, low hip roof, ranked sash).
MATCH: Top candidate score 115.0, exact name, point-in-footprint, 366.9 m2. Accepted; L footprint includes both wings, gym separate/excluded.
Frame u at 79 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README."""
import math, sys
from pathlib import Path
REF="05000399"; NAME='Ashland Company Store'; GERS="2af3bf49-3a91-4be8-9c62-60e646454fd9"
ANG=79; EAVE=7.2; TOTAL=9.0
WALL=[0.72, 0.78, 0.66, 1]; ROOF=[0.18, 0.32, 0.24, 1]; ACCENT=[0.15, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-81.35369906666666, 37.40912263333333)
FOOTPRINTS=[
 {'gersId': '2af3bf49-3a91-4be8-9c62-60e646454fd9', 'version': 1, 'outline': [[-81.3537106, 37.4093002], [-81.3538525, 37.4090417], [-81.3536752, 37.4089803], [-81.3536316, 37.4090597], [-81.3537114, 37.4090874], [-81.3536131, 37.4092665], [-81.3537106, 37.4093002]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000e8cfc831a35654c0859feef263b44240e7c6f484a55654c0a2197a7a5bb44240005a4e9da25654c0a99a6a7759b4424042356fe6a15654c048ce78115cb442403bce2335a35654c0531ad6f95cb44240fbfbd698a15654c0986c3cd862b44240e8cfc831a35654c0859feef263b44240",-81.35369906666666,37.40912263333333)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat=mat)

    s.walls(-14,2,-6,6,0,7.2)
    s.roof_hip(-14,2,-6,6,7.2,9.0,inset=5.0,over=0.85)
    s.walls(2,14,-6,2,0,7.2)
    s.roof_hip(2,14,-6,2,7.2,8.8,inset=3.4,over=0.85)
    s.walls(14,17.5,-6,0,0,3.6)
    s.roof_hip(14,17.5,-6,0,3.6,4.7,inset=1.6,over=0.6)

        # openings/features

    # stage-5 fix: documented bay counts (judge: 7->8 west, 4->6 south)
    west=(( -14,6),(2,6)); south=((2,-6),(2,2))
    W(west,[(i+0.5)/8 for i in range(8)],0.95,4.3,6.55)  # 8 ranked upper bays
    # west ground floor, bay by bay: 2 sash, sealed, display, store entry,
    # display, sealed, single entry to second floor
    W(west,[0.0625,0.1875],0.95,1.1,3.3)
    W(west,[0.3125,0.8125],1.1,1.1,3.3,mat='trim')  # cinderblock-sealed windows
    W(west,[0.4375,0.6875],1.6,0.7,3.3)  # display windows flanking store entry
    W(west,[0.5625],1.3,0,3.2,'door'); W(west,[0.9375],1.0,0,3.2,'door')
    W(south,[(i+0.5)/6 for i in range(6)],0.8,4.3,6.55)  # 6 upper 2/2 sash
    # south ground floor asymmetrical: 5 doors + 2 sash + 2 display windows
    W(south,[0.055,0.275,0.495,0.715,0.935],0.75,0,3.0,'door')
    W(south,[0.385,0.825],0.7,1.1,3.0); W(south,[0.165,0.605],0.85,0.7,3.1)
    # rear inside the Ell: 7 ranked upper bays, 3 ground windows bricked up;
    # short east leg: one entry + two ranked bays
    W(((-14,-6),(2,-6)),[(i+0.5)/7 for i in range(7)],0.95,4.3,6.55)
    W(((-14,-6),(2,-6)),[1.5/7,3.5/7,5.5/7],0.95,1.1,3.3)
    W(((-14,-6),(2,-6)),[0.5/7,2.5/7,4.5/7,6.5/7],0.95,1.1,3.3,mat='trim')
    W(((2,2),(14,2)),[0.3,0.7],0.95,1.1,3.3); W(((2,2),(14,2)),[0.3,0.7],0.95,4.3,6.55)
    W(((2,2),(14,2)),[0.5],1.05,0,3.1,'door')
    W(((-14,-6),(-14,6)),[0.3,0.7],0.95,1.2,3.4); W(((-14,-6),(-14,6)),[0.3,0.7],0.95,4.3,6.55)
    # one-story north extension: 1 bay front, 2 northern face, rear door
    W(((14,0),(17.5,0)),[0.5],0.95,1.1,3.0)
    W(((17.5,-6),(17.5,0)),[0.28,0.72],0.95,1.1,3.0)
    W(((14,-6),(17.5,-6)),[0.5],1.0,0,2.9,'door')
    # assertive concrete/stone sills + lintels on both principal facades
    for i in range(8):
        u=-14+16*(i+0.5)/8
        s.seg((u-0.68,6),(u+0.68,6),4.08,4.3,'trim',off=0.1)
        s.seg((u-0.68,6),(u+0.68,6),6.55,6.8,'trim',off=0.1)
    for i in range(6):
        v=-6+8*(i+0.5)/6
        s.seg((2,v-0.58),(2,v+0.58),4.08,4.3,'trim',off=0.1)
        s.seg((2,v-0.58),(2,v+0.58),6.55,6.8,'trim',off=0.1)
    # former entry portico on pilasters (scars/oral history in nomination)
    for u in (-6.1,-3.9): s.box(u-0.18,u+0.18,6.0,6.55,0,3.35,mat='trim')
    s.box(-6.5,-3.5,6.0,6.85,3.35,3.6,mat='roof')

        # materials/refinement

    s.band(-14,2,-6,6,3.65,3.95,mat='trim',off=0.08)
    s.band(2,14,-6,2,3.65,3.95,mat='trim',off=0.08)
    s.band(-14,2,-6,6,6.9,7.2,mat='trim',off=0.09)
    for u in range(-13,3,2): s.box(u-0.1,u+0.1,5.95,6.35,6.55,7.15,mat='trim')
    # brick/stone foundation distinguished; undocumented chimney removed (stage 5)
    s.band(-14,2,-6,6,0,0.85,mat='accent',off=0.07)
    s.band(2,14,-6,2,0,0.85,mat='accent',off=0.07)
    s.band(14,17.5,-6,0,0,0.7,mat='accent',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2 m / total 9.0 m from two stories (10-ft ceilings) + low hip photo proportion; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
