#!/usr/bin/env python3
"""Cain House (Creel St. and Riverside Dr., St. Marys).
Evidence: 1850 Cain House / Alexander Creel Tavern: large red-brick two-story gable-roofed building, technically L-plan (river end a full bay wider), eight-bay symmetrical front (NE) facade with recessed centre entrance, broad double-hung windows with sandstone lintels/sills, two secondary front entrances, full cornice and empty frieze on river/Creel facades, shallow raking cornices on ends, southeast end near-blind with attic window + service entrance, two-tier porch filling rear angle, twin interior chimneys over raised-seam metal roof. Photo 1 viewed: long 2-story brick front, 7-8 bays, centre door, end chimneys, shallow gable.
MATCH: Top candidate score 90, point-in-footprint, 374 m2 L-plan 25.9x18.9 m, margin 88. Identity verified vs Creel St/Riverside Dr address and L-plan in footprint; rear two-tier porch angle is the footprint notch. No merge.
Frame u at 142.3 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80004037"; NAME='Cain House'; GERS="ff6a698a-0397-47de-8fe9-6d89d50b8960"
ANG=142.3; EAVE=6.4; TOTAL=9.6
WALL=[0.52, 0.27, 0.2, 1]; ROOF=[0.34, 0.33, 0.31, 1]; ACCENT=[0.15, 0.18, 0.21, 1]; TEXTURE="brick"
ANCHOR=(-81.20952919999999, 39.38903042)
FOOTPRINTS=[
 {'gersId': 'ff6a698a-0397-47de-8fe9-6d89d50b8960', 'version': 4, 'outline': [[-81.2095275, 39.388983], [-81.2094021, 39.3889077], [-81.209306, 39.3890033], [-81.209515, 39.3891288], [-81.2095436, 39.3891004], [-81.209572, 39.3891175], [-81.2096188, 39.389071], [-81.2095904, 39.3890539], [-81.2096501, 39.3889944], [-81.2095665, 39.3889442], [-81.2095275, 39.388983]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000350708e6684d54c099d9e731cab14340aecd10d8664d54c0cf543ebac7b14340d236fe44654d54c09ec431dccab143405f419ab1684d54c043f7f6f8ceb1434083458f29694d54c0256eba0aceb14340118aada0694d54c090662c9aceb143401da8f8646a4d54c038691a14cdb143408e63daed694d54c0cd70a884ccb143409ac640e86a4d54c0e0298991cab1434094f59b89694d54c0047c6decc8b14340350708e6684d54c099d9e731cab14340",-81.20952919999999,39.38903042)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.walls(-17.0,5.8,-9.4,4.1,0,6.4)  # main two-story brick block, eight-bay front at v- (NE)
    s.walls(5.8,8.8,-5.4,9.5,0,6.4)  # wider river-end (NW) leg of the L
    s.roof_gable(-17.0,5.8,-9.4,4.1,6.4,9.0,axis='u',over=0.35)  # main gable, raised-seam metal
    s.roof_gable(5.8,8.8,-5.4,9.5,6.4,8.6,axis='v',over=0.3)  # river-end cross gable
    s.box(-3.1,5.6,4.3,9.3,0,0.22,mat='trim'); s.box(-3.1,5.6,4.3,9.3,2.9,3.12,mat='trim'); s.box(-3.1,5.6,4.3,9.3,5.75,5.95,mat='roof')  # rear two-tier OPEN porch in L angle: thin decks/roof only, no solid block
    s.box(8.8,10.35,-0.6,4.7,0,0.2,mat='trim'); s.box(8.8,10.45,-0.7,4.8,3.25,3.45,mat='roof')  # single-story river-side porch deck/roof
    # openings/features

    W(((-17.0,-9.4),(5.8,-9.4)),[0.5],1.7,0,3.1,'door')  # recessed centre entrance
    W(((-17.0,-9.4),(5.8,-9.4)),[0.26,0.38,0.62,0.74],1.15,0.9,3.2); W(((-17.0,-9.4),(5.8,-9.4)),[0.08,0.20,0.32,0.44,0.56,0.68,0.80,0.92],1.15,3.9,6.0)  # front: ONLY four 1st-floor windows between doors; eight 2nd-floor sash
    W(((-17.0,-9.4),(5.8,-9.4)),[0.08,0.92],1.2,0,2.9,'door')  # secondary entrances IN outermost bays (replace outermost windows)
    W(((8.8,-5.4),(8.8,9.5)),[0.12,0.88],1.15,0.9,3.2); W(((8.8,-5.4),(8.8,9.5)),[0.2,0.5,0.8],1.15,3.9,6.0)  # river-end facade windows
    W(((8.8,-5.4),(8.8,9.5)),[0.42,0.58],1.15,0,2.9,'door')  # paired river-side doorways under single-story porch
    W(((-17.0,4.1),(-17.0,-9.4)),[0.5],0.9,6.7,7.9);  # SE attic window IN gable above eave W(((-17.0,4.1),(-17.0,-9.4)),[0.5],1.1,0,2.7,'door')  # near-blind SE end: attic window + service entrance
    W(((5.8,9.5),(-3.3,9.5)),[0.25,0.55,0.85],1.1,3.9,6.0)  # rear upper windows over porch
    s.chimney(-12.0,-2.6,7.6,10.2,w=0.85,mat='wall'); s.chimney(2.0,-2.6,7.6,10.2,w=0.85,mat='wall')  # twin interior chimneys
    # materials/refinement

    s.seg((-17.0,-9.4),(5.8,-9.4),5.95,6.4,mat='trim',off=0.10); s.seg((8.8,-5.4),(8.8,9.5),5.95,6.4,mat='trim',off=0.10)  # full cornice/frieze ONLY Creel front + river end
    for sgn in (-1,1): s.B.roof_quad('trim',(T(-17.12,-9.4 if sgn<0 else 4.1),6.4),(T(-16.92,-9.4 if sgn<0 else 4.1),6.4),(T(-16.92,-2.65),9.0),(T(-17.12,-2.65),9.0))  # shallow raking cornice, SE gable slopes
    for t in (0.26,0.38,0.62,0.74):
        u=-17.0+22.8*t; s.box(u-0.75,u+0.75,-9.58,-9.36,3.22,3.44,mat='trim'); s.box(u-0.75,u+0.75,-9.58,-9.36,0.68,0.9,mat='trim')  # sandstone lintels/sills, 1st floor
    for t in (0.08,0.20,0.32,0.44,0.56,0.68,0.80,0.92):
        u=-17.0+22.8*t; s.box(u-0.75,u+0.75,-9.58,-9.36,6.02,6.24,mat='trim'); s.box(u-0.75,u+0.75,-9.58,-9.36,3.68,3.9,mat='trim')  # sandstone lintels/sills, 2nd floor
    s.band(-17.0,5.8,-9.4,4.1,0.35,0.6,mat='trim',off=0.06)
    for u in (-2.8,0.5,3.8,5.4):
        s.column(u,9.15,0,2.9,r=0.13); s.column(u,9.15,3.12,5.75,r=0.13)  # rear porch posts, both open tiers
    for v in (5.0,7.0,9.15): s.column(-2.95,v,0,2.9,r=0.13); s.column(-2.95,v,3.12,5.75,r=0.13)
    s.rail(((-3.1,9.25),(5.6,9.25)),3.12,4.05,n=12); s.rail(((-3.1,9.25),(-3.1,4.3)),3.12,4.05,n=7)  # upper-tier rails
    for v in (-0.4,2.05,4.5): s.column(10.2,v,0,3.25,r=0.13)  # river porch posts
    s.steps(((-17.0,-9.4),(5.8,-9.4)),0.5,w=2.4,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4 m / total 9.6 m (ridge; chimneys 10.2) from two stories + gable attic in Section 7/photo; Overture height 3.83 m is a low ML estimate, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
