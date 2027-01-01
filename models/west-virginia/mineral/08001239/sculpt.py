#!/usr/bin/env python3
"""Davis, Henry Glassaway, House (15-17 Jones St., Piedmont).
Evidence: TEXT-ONLY (nomination Photos PDF not digitized): Second Empire duplex 1871, three-bay four-story symmetrical painted brick, stone foundation, rectangular plan with rear wing, mansard dual-pitched hip roof, twelve gabled pedimented dormers, molded cornices, central cupola 16x8 ft with brackets/dentils, dual entry porches with pilasters, projecting side bays with paired 2/2 sash each story, central recessed bay, second-story bay windows over porches, six third-story windows front, four front dormers, side/rear 4/4 sash, interior chimneys, three-story rear wing with porches.
MATCH: Point-in-footprint score 90, 384.8 m2 rectangle incl. rear wing zone; accepted, text-only labelled, no photo review claimed.
Frame u at 66 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="08001239"; NAME='Davis, Henry Glassaway, House'; GERS="d7644e64-9707-4fe9-bd45-e5b4d70a3170"
ANG=66; EAVE=11.6; TOTAL=19.65
WALL=[0.68, 0.60, 0.53, 1]; ROOF=[0.32, 0.32, 0.34, 1]; ACCENT=[0.2, 0.22, 0.25, 1]; TEXTURE="brick"  # painted-brick colour ASSUMED (text-only)
ANCHOR=(-79.049321475, 39.48215975)
FOOTPRINTS=[
 {'gersId': 'd7644e64-9707-4fe9-bd45-e5b4d70a3170', 'version': 4, 'outline': [[-79.0494619, 39.4820739], [-79.0493114, 39.4820217], [-79.049181, 39.4822456], [-79.0493316, 39.4822978], [-79.0494619, 39.4820739]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000079b93e622ac353c0aa60f998b4bd43407a9400eb27c353c02dbb16e3b2bd43406aa510c825c353c0e8514c39babd4340332aba3f28c353c064f72eefbbbd434079b93e622ac353c0aa60f998b4bd4340",-79.049321475,39.48215975)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    # Stage-5 (text-only): projecting side bays with paired sash each
    # story, recessed centre bay, bay windows over dual porches, six
    # third-story front windows, twelve dormers, 16x8 ft bracketed
    # cupola, dual chimneys each side, rear-wing porches. Painted-brick
    # colour labelled assumed; removed brackets not modelled.
    s.box(-14.6,13.6,-7.1,7.1,0,0.8,mat='trim')
    s.walls(-13.6,8.5,-7.1,7.1,0.8,11.6)
    for v0,v1 in ((-7.1,-2.6),(2.6,7.1)):  # projecting side bays
        s.walls(-14.6,-13.6,v0,v1,0.8,11.6)
    s.roof_hip(-14.6,8.5,-7.1,7.1,11.6,13.8,inset=1.4,over=0.45)
    s.roof_hip(-13.2,7.1,-5.7,5.7,13.8,14.9,inset=3.2,over=0.1)
    s.walls(8.5,13.6,-4.5,4.5,0.8,9.2); s.roof_gable(8.5,13.6,-4.5,4.5,9.2,11.6,axis='u',over=0.35)
    # cupola 16x8 ft, windows, dentil/bracket cornice, pyramid cap
    # Stage-6 (text-only): cupola raised clear of the mansard so the
    # documented 16x8 ft bracketed/dentilled feature actually reads;
    # trim contrast is a materials read, colour remains ASSUMED.
    s.box(-4.1,-1.0,-2.75,2.75,14.35,14.85,mat='trim')       # cupola base plinth
    s.box(-3.77,-1.33,-2.44,2.44,14.85,17.65,mat='wall')
    for uu in (-3.77,-1.33):
        for vv in (-2.44,2.44): s.box(uu-0.16,uu+0.16,vv-0.16,vv+0.16,14.85,17.65,mat='trim')
    s.band(-3.77,-1.33,-2.44,2.44,17.3,17.65,mat='trim',off=0.16)
    s.brackets(((-3.9,-2.44),(-3.9,2.44)),17.3,n=9); s.brackets(((-1.2,2.44),(-1.2,-2.44)),17.3,n=9)
    s.brackets(((-3.77,-2.58),(-1.33,-2.58)),17.3,n=5); s.brackets(((-1.33,2.58),(-3.77,2.58)),17.3,n=5)
    s.pyramid(-2.55,0,1.62,2.85,17.65,19.15)
    s.cyl(-2.55,0,0.07,19.15,19.65,mat='accent',seg=6)
    W(((-3.77,-2.44),(-3.77,2.44)),[0.25,0.5,0.75],0.75,15.5,17.15,'arch')
    W(((-1.33,2.44),(-1.33,-2.44)),[0.25,0.5,0.75],0.75,15.5,17.15,'arch')
    W(((-3.77,2.44),(-1.33,2.44)),[0.5],0.75,15.5,17.15,'arch'); W(((-1.33,-2.44),(-3.77,-2.44)),[0.5],0.75,15.5,17.15,'arch')
    # dual entry porches in recessed centre bay + bay windows above
    for vc in (-1.3,1.3):
        s.box(-15.5,-13.6,vc-1.35,vc+1.35,0.8,1.2,mat='trim')
        s.box(-15.6,-13.5,vc-1.5,vc+1.5,4.3,4.65,mat='trim')
        for vv in (vc-1.2,vc+1.2): s.column(-15.3,vv,1.2,4.3,r=0.13)
        for dv in (-1.05,1.05): s.box(-13.72,-13.58,vc+dv-0.13,vc+dv+0.13,0.8,4.3,mat='trim')
        s.box(-14.55,-13.6,vc-1.1,vc+1.1,4.65,5.35,mat='wall')  # panelled bay base
        s.walls(-14.55,-13.6,vc-1.1,vc+1.1,5.35,8.2)
        s.box(-14.7,-13.5,vc-1.25,vc+1.25,8.2,8.5,mat='trim')
        W(((-14.55,vc-1.1),(-14.55,vc+1.1)),[0.28,0.72],0.65,5.6,8.0)
        W(((-14.55,vc+1.1),(-13.6,vc+1.1)),[0.5],0.55,5.6,8.0); W(((-13.6,vc-1.1),(-14.55,vc-1.1)),[0.5],0.55,5.6,8.0)
    stories=[(1.7,4.5),(5.4,8.2),(8.9,11.2)]
    for h0,h1 in stories:  # paired sash on projecting bays, each story
        W(((-14.6,-7.1),(-14.6,-2.6)),[0.32,0.68],0.85,h0,h1)
        W(((-14.6,2.6),(-14.6,7.1)),[0.32,0.68],0.85,h0,h1)
        W(((8.5,7.1),(-13.6,7.1)),[0.25,0.55,0.85],0.9,h0,h1)
        W(((-13.6,-7.1),(8.5,-7.1)),[0.25,0.55,0.85],0.9,h0,h1)
    W(((-13.6,-2.6),(-13.6,2.6)),[0.25,0.75],1.15,0.8,4.2,'door')  # dual doors
    W(((-13.6,-2.6),(-13.6,2.6)),[0.25,0.75],0.85,8.9,11.2)  # centre pair, 3rd story (six total)
    W(((13.6,-4.5),(13.6,4.5)),[0.3,0.7],0.9,1.7,4.5); W(((13.6,-4.5),(13.6,4.5)),[0.3,0.7],0.9,5.4,8.2)
    W(((8.5,4.5),(13.6,4.5)),[0.3,0.7],0.9,5.4,8.2); W(((13.6,-4.5),(8.5,-4.5)),[0.3,0.7],0.9,5.4,8.2)
    # rear-wing full-width porches on three elevations
    s.box(13.6,15.0,-4.5,4.5,0.8,1.15,mat='trim'); s.roof_shed_u(13.5,15.1,-4.6,4.6,3.9,3.55,over=0.1)
    for v in (-4.2,-1.4,1.4,4.2): s.column(14.8,v,1.15,3.6,r=0.1)
    for sgn in (-1,1):
        va,vb=(4.5,5.9) if sgn>0 else (-5.9,-4.5)
        s.box(8.5,13.6,va,vb,0.8,1.15,mat='trim')
        s.roof_shed_v(8.4,13.7,va,vb,3.9 if sgn<0 else 3.55,3.55 if sgn<0 else 3.9,over=0.1)
        for u in (9.0,11.0,13.0): s.column(u,sgn*5.7,1.15,3.6,r=0.1)
    for v in (-4.85,-1.6,1.6,4.85): s.dormer(-13.7,v,'W',11.9,w=1.15,h=1.5,depth=1.1)
    for u in (-9.0,-3.0,3.0): s.dormer(u,6.2,'N',11.9,w=1.15,h=1.5,depth=1.1); s.dormer(u,-6.2,'S',11.9,w=1.15,h=1.5,depth=1.1)
    for v in (-3.0,3.0): s.dormer(7.6,v,'E',11.9,w=1.15,h=1.5,depth=1.1)  # rear pair = 12 total
    s.band(-14.6,8.5,-7.1,7.1,11.25,11.6,mat='trim',off=0.1)  # molded cornice, lower mansard
    s.band(-13.2,7.1,-5.7,5.7,13.55,13.85,mat='trim',off=0.08)  # upper cornice
    s.band(-13.6,8.5,-7.1,7.1,4.95,5.25,mat='trim',off=0.07)
    for u in (-6.0,0.0):  # dual interior chimneys between dormers, each side
        s.chimney(u,5.8,12.2,15.4,w=0.9); s.chimney(u,-5.8,12.2,15.4,w=0.9)
    s.cyl(-6.0,5.8,0.55,15.4,15.95,mat='accent',seg=10)  # rounded chimney hood (one)
    # Stage-6 features/materials read from text only: bracketed molded
    # cornice under the mansard, story belt courses, stone foundation.
    s.brackets(((-14.65,-7.1),(-14.65,7.1)),11.25,n=16)
    s.brackets(((8.5,7.18),(-13.6,7.18)),11.25,n=20); s.brackets(((-13.6,-7.18),(8.5,-7.18)),11.25,n=20)
    s.band(-14.6,8.5,-7.1,7.1,8.35,8.65,mat='trim',off=0.07)
    s.band(-14.6,8.5,-7.1,7.1,0.8,1.25,mat='trim',off=0.09)
    for vv in (-7.1,7.1):  # window lintel strips, side elevations
        for h in (4.55,8.25,11.25): s.seg((-13.6,vv),(8.5,vv),h,h+0.14,mat='trim',off=0.06)
    s.steps(((-15.5,-2.65),(-15.5,0.05)),0.5,w=1.8,top=1.2,n=4)
    s.steps(((-15.5,0.05),(-15.5,2.65)),0.5,w=1.8,top=1.2,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.6 m / total 15.8 m from nomination description + photo proportion; Overture height 5.661504745483398 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
