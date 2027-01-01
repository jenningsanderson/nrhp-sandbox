#!/usr/bin/env python3
"""Calhoun County High School (101-103 School St., Grantsville).
Evidence: 1920-23 Collegiate Gothic Calhoun County High School (WV SHPO nomination substitute; NPS Text/Photos PDFs not digitized - placeholder): two-story rock-faced ashlar sandstone on English basement, five-part symmetrical 12-bay north facade, twin stone turrets accenting central half-round arched entrance, flat roof with stepped stone parapets and corner crenellations, 6/1 wood sash, nine-bay side elevations with projecting centre three bays and arched side entrances, original one-story rear wing (auditorium, six bays deep/eight wide) with light wells. 1953 gymnasium east is a separate contributing building, not in this footprint, not modelled.
MATCH: Top candidate score 115, point-in-footprint, Overture name exactly 'Calhoun County High School', 819 m2. Identity verified. Footprint merges main block + rear wing + light-well area into a near-solid 41.4x21.5 m plan; rear wing modelled narrower than footprint south strip and light wells not carved - flagged merged.
Frame u at 17.4 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100008819"; NAME='Calhoun County High School'; GERS="afe327fd-8917-4062-b360-1bf56036dc6c"
ANG=17.4; EAVE=10.2; TOTAL=11.6
WALL=[0.62, 0.55, 0.44, 1]; ROOF=[0.34, 0.33, 0.31, 1]; ACCENT=[0.15, 0.18, 0.21, 1]; TEXTURE="ashlar"
ANCHOR=(-81.093475445, 38.91973135)
FOOTPRINTS=[
 {'gersId': 'afe327fd-8917-4062-b360-1bf56036dc6c', 'version': 2, 'outline': [[-81.0932815, 38.9197943], [-81.0932989, 38.9198369], [-81.0933781, 38.9198174], [-81.0933727, 38.9198042], [-81.0934389, 38.9197879], [-81.0934455, 38.919804], [-81.0935488, 38.9197786], [-81.0935426, 38.9197633], [-81.0936121, 38.9197462], [-81.0936164, 38.9197569], [-81.0937089, 38.9197341], [-81.0936876, 38.9196816], [-81.0937034, 38.9196777], [-81.0936694, 38.9195939], [-81.0936519, 38.9195982], [-81.0936338, 38.9195538], [-81.0932105, 38.9196579], [-81.0932347, 38.9197176], [-81.0932203, 38.9197212], [-81.0932529, 38.9198013], [-81.0932815, 38.9197943]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001500000099f4f752f84554c00bc6d2d1bb7543402d10f39bf84554c0b7932d37bd754340686a23e8f94554c058a59993bc754340b6357dd1f94554c09adcde24bc75434026eb26e7fa4554c0d6e0229cbb754340569dd502fb4554c0705d3123bc7543401f251bb4fc4554c0c4471f4ebb7543401af2199afc4554c0d0c7c6cdba754340a2009bbdfd4554c065cf543eba754340a217a4cffd4554c09be21698ba75434006369d53ff4554c00c42d4d8b97543409b8246fafe4554c0d15d6d20b875434089a18b3cff4554c0252eb6ffb7754340b368f0adfe4554c0f10cbf40b575434054ed8964fe4554c0f13ad164b575434037339f18fe4554c0cef45cf0b375434034492c29f74554c007019e59b77543408dd6ac8ef74554c01ec76a4eb9754340b1f44652f74554c00cb89d6cb975434075f002dbf74554c0be288b0cbc75434099f4f752f84554c00bc6d2d1bb754340",-81.093475445,38.91973135)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(-20.7,20.7,-7.8,7.0,0,1.0,mat='trim')  # English basement / water table plinth
    s.walls(-20.6,20.7,-7.7,6.4,1.0,10.2)  # two-story ashlar main block, 12-bay north front at v+
    s.walls(-4.5,4.9,6.4,7.1,1.0,10.2)  # projecting centre entrance section
    s.walls(-20.6,-14.5,6.4,6.9,1.0,10.2); s.walls(14.5,20.7,6.4,6.9,1.0,10.2)  # five-part facade end projections
    s.box(-20.6,20.7,-7.7,7.1,10.05,10.25,mat='roof')  # flat roof
    s.walls(-20.6,20.7,-7.7,7.1,10.2,10.65)  # parapet base; stepped blocks in refinement
    s.walls(-21.1,-20.6,-2.4,2.4,1.0,10.2); s.walls(20.6,21.1,-2.4,2.4,1.0,10.2)  # side projecting centre three-bay sections
    s.walls(-13.5,13.5,-14.6,-9.6,0,5.6)  # rear wing SEPARATED from main block by light wells (gap v -9.6..-7.7)
    s.box(-13.5,13.5,-14.6,-9.6,5.45,5.65,mat='roof'); s.box(-13.5,13.5,-9.6,-7.7,0,0.18,mat='roof')  # wing roof + dark light-well floor
    for u in (-3.4,3.8): s.cyl(u,7.0,1.15,0,11.3,mat='wall',seg=10)  # twin stone turrets flanking entrance
    for u in (-3.4,3.8): s.box(u-1.02,u+1.02,6.0,8.0,11.3,11.55,mat='trim')  # turret caps SIZED to turrets
    # openings/features

    W(((-4.5,7.1),(4.9,7.1)),[0.5],3.2,1.0,5.6,'arch'); W(((-4.5,7.18),(4.9,7.18)),[0.5],2.2,1.0,4.3,'door')  # recessed paired doors in half-round arch + transom
    for u in (-18.7,-15.4,-12.1,-8.8,-5.5,-2.2,2.4,5.7,9.0,12.3,15.6,18.9):  # 12-bay front, windows seated on ACTUAL planes
        plane=6.9 if abs(u)>14.5 else (7.1 if abs(u)<4.9 else 6.4)  # end projection / centre projection / recessed
        if abs(u)>4.9: W(((u-1,plane),(u+1,plane)),[0.5],1.15,2.2,5.0)
        W(((u-1,plane),(u+1,plane)),[0.5],1.15,6.2,9.2)
        s.box(u-0.72,u+0.72,plane-0.06,plane+0.16,5.02,5.22,mat='trim'); s.box(u-0.72,u+0.72,plane-0.06,plane+0.16,2.0,2.2,mat='trim')
        s.box(u-0.72,u+0.72,plane-0.06,plane+0.16,9.22,9.42,mat='trim'); s.box(u-0.72,u+0.72,plane-0.06,plane+0.16,6.0,6.2,mat='trim')  # stone lintels/sills
    W(((-20.6,6.9),(20.7,6.9)),[0.08,0.2,0.32,0.68,0.8,0.92],1.0,0.15,0.9)  # English basement windows
    for sgn in (-1,1):  # NINE-bay side elevations, projecting centre three bays
        xo=sgn*20.65; xp=sgn*21.1
        for i,v in enumerate((-6.3,-4.7,-3.1,-1.55,0.0,1.55,3.1,4.7,6.0)):
            x=xp if 3<=i<=5 else xo
            if i!=4: W(((x,v-0.8),(x,v+0.8)),[0.5],1.15,2.2,5.0)
            W(((x,v-0.8),(x,v+0.8)),[0.5],1.15,6.2,9.2)
        W(((xp,-1.1),(xp,1.1)),[0.5],2.0,1.0,5.2,'arch'); W(((xp,-0.8),(xp,0.8)),[0.5],1.5,1.0,4.2,'door')  # arched side entrance, doors+transom
        for v in (-1.35,1.35): W(((xp,v-0.3),(xp,v+0.3)),[0.5],0.5,1.6,4.2)  # side-entrance sidelights
    W(((-13.5,-14.6),(13.5,-14.6)),[0.08,0.2,0.32,0.44,0.56,0.68,0.8,0.92],1.3,1.6,4.6)  # rear wing EIGHT bays wide
    for seg in [((-13.5,-9.6),(-13.5,-14.6)),((13.5,-14.6),(13.5,-9.6))]:
        W(seg,[0.12,0.28,0.44,0.6,0.76,0.9],1.1,1.6,4.6)  # rear wing SIX bays deep
    W(((13.5,-7.7),(-13.5,-7.7)),[0.1,0.25,0.4,0.6,0.75,0.9],1.15,2.2,5.0); W(((13.5,-7.7),(-13.5,-7.7)),[0.1,0.25,0.4,0.6,0.75,0.9],1.15,6.2,9.2)  # main rear wall windows facing light wells
    for u in (-3.4,3.8): W(((u-1.0,8.05),(u+1.0,8.05)),[0.5],0.65,3.0,8.6)  # turret elongated sash
    # materials/refinement

    s.band(-20.6,20.7,-7.7,7.1,1.0,1.3,mat='trim',off=0.09)  # stone water table
    s.band(-20.6,20.7,-7.7,7.1,9.75,10.05,mat='trim',off=0.08)  # parapet base band
    s.box(-4.5,4.9,6.4,7.1,10.65,11.25,mat='wall'); s.box(-20.6,-14.5,6.4,6.9,10.65,11.0,mat='wall'); s.box(14.5,20.7,6.4,6.9,10.65,11.0,mat='wall')  # STEPPED front parapets (centre highest)
    s.box(-21.1,-20.6,-2.4,2.4,10.65,11.15,mat='wall'); s.box(20.6,21.1,-2.4,2.4,10.65,11.15,mat='wall')  # stepped side-centre parapets
    for u in (-20.2,-4.5,4.9,20.3): s.box(u-0.45,u+0.45,6.55,7.25,11.0,11.5,mat='trim')  # corner crenellations, front
    for x in (-20.85,20.85):
        for v in (-2.4,2.4): s.box(x-0.35,x+0.35,v-0.35,v+0.35,11.15,11.55,mat='trim')  # side-centre crenellations
    s.steps(((-4.5,7.1),(4.9,7.1)),0.5,w=4.2,top=1.0,n=5)  # concrete entrance steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.2 m / total 11.6 m (turret/parapet) from two stories + English basement in SHPO Section 7; Overture height 6.34 m / floors 4 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
