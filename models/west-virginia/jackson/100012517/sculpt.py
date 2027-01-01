#!/usr/bin/env python3
"""Hutchinson-Parsons-Fulk Mail Pouch Barn (8881 Parkersburg Road, Sandyville).
Evidence: Mail Pouch barn c.1940, wood-frame gambrel roof, vertical planks, corrugated metal roof, cut-stone foundation, small vented cupola, enclosed east lean-to with standing-seam roof, sliding west doors, red west/lean-to/cupola, identical black Mail Pouch signs with blue borders and yellow/white lettering on north and south sides (lettering not modelled, sign panels modelled). Substitute SHPO nomination form (NPS PDFs not digitized); photo: red gambrel end, centre sliding door with white Z braces, cupola.
MATCH: Point-in-footprint score 90, 198.2 m2 rectangle incl. lean-to; accepted. NPS Text/Photos placeholder, SHPO substitute used and labelled.
Frame u at 65 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100012517"; NAME='Hutchinson-Parsons-Fulk Mail Pouch Barn'; GERS="6d749933-97f5-4a35-8988-71fb7235df77"
ANG=65; EAVE=4.6; TOTAL=8.4
WALL=[0.62, 0.16, 0.13, 1]; ROOF=[0.22, 0.22, 0.24, 1]; ACCENT=[0.08, 0.08, 0.09, 1]; TEXTURE="board-and-batten"
ANCHOR=(-81.6458889, 38.92899075)
FOOTPRINTS=[
 {'gersId': '6d749933-97f5-4a35-8988-71fb7235df77', 'version': 4, 'outline': [[-81.6459939, 38.9289517], [-81.645859, 38.9289033], [-81.6457839, 38.9290298], [-81.6459188, 38.9290782], [-81.6459939, 38.9289517]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, P, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000977accf6576954c02488a9e3e7764340f2b4fcc0556954c0c052a74de676434022b2fe85546954c03501d072ea764340c877cebb566954c09936d208ec764340977accf6576954c02488a9e3e7764340",-81.6458889,38.92899075)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    # Stage 5 (judge fix): Mail Pouch signs get border + abstract lettering
    # bands (pale trim on black field; palette has no blue/yellow), panel
    # height shrunk; white Z-braces on west sliding doors; cupola vent
    # slats; gambrel profile rebuilt as explicit planes meeting cleanly.
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    s.box(-7.7,7.7,-6.4,6.4,0,0.5,mat='trim')
    s.walls(-7.7,4.8,-6.4,6.4,0.5,4.6)
    # gambrel: eave v=+-6.4 h4.6, break v=+-3.2 h7.0, ridge v=0 h8.4
    prof=[(-6.75,4.5),(-3.2,7.0),(0.0,8.4),(3.2,7.0),(6.75,4.5)]
    for i in range(4):
        (v0,h0),(v1,h1)=prof[i],prof[i+1]
        for k in range(6):
            a=-8.05+13.2*k/6; b=-8.05+13.2*(k+1)/6
            s.B.roof_quad('roof',(s.T(a,v0),h0),(s.T(b,v0),h0),
                          (s.T(b,v1),h1),(s.T(a,v1),h1))
    for u in (-7.7,4.8):  # gambrel gable-end walls
        pts=[(u,-6.4,4.6),(u,-3.2,7.0),(u,0.0,8.4),(u,3.2,7.0),(u,6.4,4.6)]
        for i in range(1,4):
            s.B.g.triangle('wall',P(s.T(pts[0][0],pts[0][1]),pts[0][2]),
                           P(s.T(pts[i][0],pts[i][1]),pts[i][2]),
                           P(s.T(pts[i+1][0],pts[i+1][1]),pts[i+1][2]))
    s.walls(4.8,7.7,-6.4,6.4,0.5,3.2); s.roof_shed_u(4.7,7.85,-6.4,6.4,4.1,3.3,over=0.15)
    # vented cupola: slatted band under pyramidal cap
    s.box(-2.2,-0.6,-0.8,0.8,8.2,9.1,mat='wall')
    for h in (8.38,8.62,8.86):
        s.box(-2.28,-0.52,-0.88,0.88,h,h+0.11,mat='accent')
    s.pyramid(-1.4,0,1.0,1.0,9.1,9.8)
    W(((-7.7,-6.4),(-7.7,6.4)),[0.5],3.4,0.5,4.3,'door')
    # white Z-brace framing on the west sliding doors
    for v in (-1.65,0.0,1.65):
        s.box(-7.88,-7.74,v-0.09,v+0.09,0.55,4.25,mat='trim')
    for h in (0.62,2.32,4.02):
        s.box(-7.88,-7.74,-1.74,1.74,h,h+0.18,mat='trim')
    for i in range(7):  # stepped diagonals of the two Z braces
        t=i/6
        s.box(-7.88,-7.74,-1.65+1.65*t-0.11,-1.65+1.65*t+0.11,
              2.45+1.55*t,2.63+1.55*t,mat='trim')
        s.box(-7.88,-7.74,0.0+1.65*t-0.11,0.0+1.65*t+0.11,
              0.75+1.55*t,0.93+1.55*t,mat='trim')
    W(((7.7,-6.4),(7.7,6.4)),[0.5],1.1,0.5,2.8,'door')
    # Mail Pouch signs, both long sides: black field, border, letter bands
    for sgn in (1,-1):
        v=6.55*sgn
        s.seg((-6.4,v),(3.6,v),1.65,3.75,mat='accent',off=0.03)
        for h in (1.65,3.57):
            s.seg((-6.4,v+0.16*sgn),(3.6,v+0.16*sgn),h,h+0.18,mat='trim',off=0.03)
        for u in (-6.31,3.51):
            s.box(u-0.09,u+0.09,min(v,v+0.16*sgn),max(v,v+0.16*sgn),1.65,3.75,mat='trim')
        for r,h in enumerate((3.05,2.48,1.95)):
            n=6 if r<2 else 5
            for i in range(n):
                a=-5.9+i*(9.0/n)
                s.seg((a,v+0.16*sgn),(a+9.0/n-0.55,v+0.16*sgn),h,h+0.34,mat='trim',off=0.03)
    s.box(-7.85,-7.7,-2.0,2.0,4.5,4.75,mat='trim')
    s.band(-7.7,4.8,-6.4,6.4,4.35,4.6,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6 m / total 8.4 m from nomination description + photo proportion; Overture height 4.28826379776001 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
