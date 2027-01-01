#!/usr/bin/env python3
"""Golden Rule, The (122 Crim Avenue, Belington).
Evidence: Italianate mercantile building 1902, three stories, eight bays deep three wide, brick seven-course common bond, parapets concealing flat roof, corbeled/bracketed ochre brick cornice east/north, stepped south parapet, painted signs north/south (lettering not modelled), recessed centre entrance with demi-lune transom, paired arched windows east/west/north with golden soldier-course arches, segmental arches elsewhere, 1-story frame south addition c.1970. Photos in Text PDF: 3-bay brick facade, paired arched upper windows, arched entrance, painted side sign.
MATCH: Point-in-footprint score 90, 862.2 m2 merged trace incl. south addition and adjoining mass (flagged); main block + addition modelled as distinct volumes. Photos PDF placeholder; photos viewed in Text PDF.
Frame u at 160 deg from east, v 90 deg CCW; anchor = pole of inaccessibility inside main block
(stage-5 deviation: ring vertex-mean fell OUTSIDE the merged polygon),
never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100003667"; NAME='Golden Rule, The'; GERS="50414702-b6bb-4d2e-8ec4-4afc1d836336"
ANG=160; EAVE=11.8; TOTAL=12.6
WALL=[0.55, 0.3, 0.22, 1]; ROOF=[0.36, 0.35, 0.34, 1]; ACCENT=[0.16, 0.19, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-79.936799437, 39.023582962)  # pole of inaccessibility, inside main block (stage-5 re-anchor; vertex-mean fell outside merged polygon)
FOOTPRINTS=[
 {'gersId': '50414702-b6bb-4d2e-8ec4-4afc1d836336', 'version': 2, 'outline': [[-79.9367978, 39.0235106], [-79.9365963, 39.0234539], [-79.9365368, 39.0235836], [-79.936961, 39.0237074], [-79.9370262, 39.0235732], [-79.93684, 39.023518], [-79.9368784, 39.0234539], [-79.93708, 39.0235061], [-79.9371241, 39.0234226], [-79.9368938, 39.0233585], [-79.9367978, 39.0235106]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000be7dc27ef4fb53c0ff0d3565028343407f839b31f1fb53c059bb92890083434008e00b38f0fb53c0695c93c9048343402828452bf7fb53c02bd615d808834340b11fbd3cf8fb53c0f2875572048343406b65c22ff5fb53c0056f48a3028343400b15d2d0f5fb53c059bb928900834340156f641ef9fb53c0d560753f02834340c8725cd7f9fb53c0607e0283ff824340d0b46911f6fb53c0b4ca4c69fd824340be7dc27ef4fb53c0ff0d356502834340",-79.936799437,39.023582962)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    # Stage 6 (re-judge fix): painted signs as documented -- dark faded
    # panel with pale lettering bars, thin and clear of the window rhythm
    # (north single line between floors; south larger sign + Mail Pouch).
    # Stage 5 (judge fix, main-block-only remodel): adjoining mass dropped;
    # documented 3-wide x 8-deep main block + 1-storey frame south addition
    # with hyphen only. Anchor re-set to pole of inaccessibility inside the
    # main block (see README deviation note); coords are rel. that anchor.
    # East facade u=-10.8, north wall v=-8.0 (8 bays, painted sign), south
    # wall v=7.9 (no windows, stepped parapet, painted sign), rear u=18.2.
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    s.box(-10.8,18.2,-8.0,7.9,0,0.7,mat='trim')
    s.walls(-10.8,18.2,-8.0,7.9,0.7,11.8)
    s.band(-10.8,18.2,-8.0,7.9,11.8,12.45,mat='wall',off=0.14)
    s.band(-10.8,18.2,-8.0,7.9,12.45,12.6,mat='trim',off=0.2)  # coping
    s.box(-10.0,17.4,-7.2,7.1,11.82,12.02,mat='roof')  # concealed flat roof, below parapet
    # ochre corbeled/bracketed cornice (pale trim in palette), east+north
    s.seg((-10.95,-8.0),(-10.95,7.9),11.15,11.8,mat='trim',off=0.05)
    s.seg((-10.8,-8.15),(18.2,-8.15),11.15,11.8,mat='trim',off=0.05)
    s.brackets(((-11.0,-8.0),(-11.0,7.9)),11.15,n=8)
    s.brackets(((-10.8,-8.2),(18.2,-8.2)),11.15,n=16)
    # stepped south parapet
    for i,(a,b,h) in enumerate(((-10.8,-1.0,12.75),(-1.0,8.5,13.05),(8.5,18.2,12.75))):
        s.box(a,b,7.75,8.05,12.45,h,mat='wall')
        s.box(a,b,7.72,8.08,h,h+0.14,mat='trim')
    # east facade: 3 paired bays, centre recessed entrance, demi-lune
    W(((-10.8,-8.0),(-10.8,7.9)),[0.14,0.26,0.74,0.86],0.95,1.4,4.6,'arch')
    for h0,h1 in ((5.6,8.2),(9.0,11.4)):
        W(((-10.8,-8.0),(-10.8,7.9)),[0.14,0.26,0.44,0.56,0.74,0.86],0.85,h0,h1,'arch')
    W(((-10.8,-8.0),(-10.8,7.9)),[0.5],1.9,0.7,4.2,'door')
    W(((-10.8,-8.0),(-10.8,7.9)),[0.5],1.9,4.3,5.15,'disc')  # demi-lune transom
    # north long wall: eight bays, paired arched windows upper floors
    bays=[(i+0.5)/8 for i in range(8)]
    W(((-10.8,-8.0),(18.2,-8.0)),bays,1.15,1.4,4.6,'arch')
    for h0,h1 in ((5.6,8.2),(9.0,11.4)):
        W(((-10.8,-8.0),(18.2,-8.0)),[t+d for t in bays for d in (-0.019,0.019)],0.78,h0,h1,'arch')
    W(((-10.8,-8.0),(18.2,-8.0)),[0.8125],1.9,0.7,4.4,'arch')  # loading door
    # west rear: paired arched windows + loading door
    for h0,h1 in ((5.6,8.2),(9.0,11.4)):
        W(((18.2,-8.0),(18.2,7.9)),[0.14,0.26,0.44,0.56,0.74,0.86],0.85,h0,h1,'arch')
    W(((18.2,-8.0),(18.2,7.9)),[0.5],1.9,0.7,4.4,'arch')
    # painted signs (nomination Photos 5 & 10): faded dark panel, pale
    # lettering; lettering itself not modelled, abstract bars only.
    # Panels are segmented (<=1.8 m) so they sort correctly against the
    # panelized brick wall instead of reading as one slab.
    def sign(u0,u1,v,h0,h1,mat):
        n=max(1,int(abs(u1-u0)/1.8))
        for i in range(n):
            a=u0+(u1-u0)*i/n; b=u0+(u1-u0)*(i+1)/n
            s.seg((a,v),(b,v),h0,h1,mat=mat,off=0.02)
    # North: single line "Golden Rule Co." in the band between 2nd/3rd
    # floors, clear of the paired arched windows above and below.
    sign(-6.0,14.0,-8.06,8.38,8.94,'accent')
    for i in range(11):
        s.seg((-5.2+i*1.75,-8.14),(-4.35+i*1.75,-8.14),8.52,8.8,mat='trim',off=0.02)
    # South: larger sign, first-to-second floor, about twice as wide as
    # tall, on the windowless south wall; three rows of pale lettering.
    sign(0.0,12.0,7.96,5.9,9.1,'accent')
    for r,h in enumerate((8.35,7.35,6.35)):
        for i in range(6):
            s.seg((0.7+i*1.9,8.04),(1.85+i*1.9,8.04),h,h+0.4,mat='trim',off=0.02)
    # South third-storey faded "Mail Pouch" sign.
    sign(2.0,10.0,7.96,10.25,10.95,'accent')
    for i in range(5):
        s.seg((2.6+i*1.5,8.04),(3.45+i*1.5,8.04),10.42,10.78,mat='trim',off=0.02)
    s.band(-10.8,18.2,-8.0,7.9,4.95,5.3,mat='trim',off=0.07)
    # 1-storey frame south addition (T-111, front gable, garage door east)
    s.box(2.0,18.0,9.6,20.0,0,0.5,mat='trim')
    s.walls(2.0,18.0,9.6,20.0,0.5,3.9,mat='trim')
    s.roof_gable(2.0,18.0,9.6,20.0,3.9,6.1,axis='u',over=0.3,gable='trim')
    W(((2.0,9.6),(2.0,20.0)),[0.5],3.4,0.5,3.5)  # garage door, east gable
    W(((2.0,20.0),(18.0,20.0)),[0.25,0.55,0.85],1.1,1.3,3.2)
    # shed-roof hyphen connecting addition to south wall
    s.walls(7.0,11.0,7.9,9.6,0.5,3.1,mat='trim')
    s.roof_shed_v(7.0,11.0,7.85,9.65,3.55,3.15,over=0.1)
    W(((7.0,9.6),(11.0,9.6)),[0.5],1.0,0.5,2.9,'door')
    s.steps(((-10.8,-8.0),(-10.8,7.9)),0.5,w=2.6,top=0.7,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.8 m / total 12.6 m from nomination description + photo proportion; Overture height 6.719130039215088 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
