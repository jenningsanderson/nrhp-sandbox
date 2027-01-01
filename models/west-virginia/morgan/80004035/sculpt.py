#!/usr/bin/env python3
"""Suit, Samuel Taylor, Cottage (WV 9, Berkeley Springs).
Evidence: 1885-91 Berkeley Castle, two-story rectangle solid coursed rock-faced stone masonry against hillside, dominating southeast facade 3-story round tower with rectangular windows first/second levels and circular openings third, three relief crosses, continuous crenelated parapet corbeled above square billet, wood cornice/parapet, porch across entrance elevation with square stone posts, smaller corner turret, stone chimneys. Section 7 + Photos viewed (round crenelated tower, rock-faced stone, entrance porch).
MATCH: Top candidate score 110.2, exact name, point-in-footprint, 414.3 m2 incl. tower/porch trace. Accepted, flagged partial trace.
Frame u at 82 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README."""
import math, sys
from pathlib import Path
REF="80004035"; NAME='Suit, Samuel Taylor, Cottage'; GERS="930fc820-04cc-4372-bbef-83c58afc9417"
ANG=82; EAVE=8.6; TOTAL=13.2
WALL=[0.58, 0.52, 0.44, 1]; ROOF=[0.4, 0.38, 0.35, 1]; ACCENT=[0.14, 0.17, 0.2, 1]; TEXTURE="stone"
ANCHOR=(-78.23001176086957, 39.6273425)
FOOTPRINTS=[
 {'gersId': '930fc820-04cc-4372-bbef-83c58afc9417', 'version': 2, 'outline': [[-78.2300686, 39.6274139], [-78.2301394, 39.6273147], [-78.2300321, 39.6272692], [-78.2300415, 39.6272651], [-78.2300576, 39.6272527], [-78.2300602, 39.6272413], [-78.2300549, 39.6272269], [-78.2300428, 39.6272186], [-78.2300173, 39.6272165], [-78.2299999, 39.6272207], [-78.2299892, 39.627231], [-78.2299892, 39.6272455], [-78.2299945, 39.6272547], [-78.2300101, 39.6272665], [-78.2299405, 39.627365], [-78.2299694, 39.6273771], [-78.2299272, 39.627437], [-78.2299423, 39.6274433], [-78.2298999, 39.6275031], [-78.2299821, 39.6275379], [-78.2299674, 39.6275585], [-78.2300208, 39.6275811], [-78.2301236, 39.6274372], [-78.2300686, 39.6274139]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000180000008935a671b98e53c025c742194fd0434059219b9aba8e53c068661cd94bd04340efa18ed8b88e53c0e0e46d5b4ad0434042cefbffb88e53c00a3609394ad043408f0c8343b98e53c0f26904d149d043401ec76a4eb98e53c0ab19637149d0434036f22f38b98e53c0f25597f848d043408aab6f05b98e53c0b138f7b248d04340e9407b9ab88e53c07c8159a148d0434054258051b88e53c0e7ef94c448d04340ba1b9f24b88e53c0c904fc1a49d04340ba1b9f24b88e53c016889e9449d04340a2f0d93ab88e53c09361cbe149d04340fb4f487cb88e53c02db0c7444ad04340a8e15b58b78e53c0d8d30e7f4dd043402b0593d1b78e53c031618fe44dd043407f1d9320b78e53c072a609db4fd04340e49de85fb78e53c013cce20f50d04340a3f611aeb68e53c0be51860552d04340968ad706b88e53c011c0722953d043405b892fc9b78e53c0d5e940d653d04340965929a9b88e53c03a0bd69354d043406b025658ba8e53c09c25b7dc4fd043408935a671b98e53c025c742194fd04340",-78.23001176086957,39.6273425)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.walls(-16,14,-7,7,0,8.6)
    s.box(-16.3,14.3,-7.3,7.3,8.6,8.95,mat='roof')
    s.cyl(15.5,5.5,3.1,0,11.6,mat='wall',seg=18)
    s.cyl(15.5,5.5,3.45,11.6,12.35,mat='wall',seg=18)
    s.cyl(-16.5,6.0,2.0,0,10.2,mat='wall',seg=14)
    s.cyl(-16.5,6.0,2.3,10.2,10.85,mat='wall',seg=14)
    s.box(-10,6,7,10.0,0,0.7,mat='trim')
    s.box(-10.3,6.3,6.8,10.3,3.9,4.25,mat='roof')

        # openings/features

    W(((-16,7),(14,7)),[0.12,0.28,0.44,0.62,0.80],1.05,1.6,4.6)
    W(((-16,7),(14,7)),[0.12,0.28,0.44,0.62,0.80],1.05,5.4,8.1)
    W(((-16,7),(14,7)),[0.5],1.6,0.7,4.2,'arch')
    W(((-16,-7),(14,-7)),[0.18,0.42,0.66,0.86],1.0,2.0,4.8); W(((-16,-7),(14,-7)),[0.18,0.42,0.66,0.86],1.0,5.6,8.1)
    W(((14,-7),(14,7)),[0.3,0.7],1.0,2.0,4.8)
    # tower openings facing +v/+u approx on tangent segments
    W(((12.4,8.55),(18.6,8.55)),[0.5],0.85,2.2,4.6); W(((12.4,8.55),(18.6,8.55)),[0.5],0.85,5.6,8.0)
    W(((12.4,8.55),(18.6,8.55)),[0.5],0.8,9.3,10.5,'disc')

        # materials/refinement

    s.band(-16,14,-7,7,8.25,8.6,mat='trim',off=0.12)
    for u in range(-16,15,2):
        s.box(u-0.45,u+0.45,6.85,7.35,8.95,9.75,mat='wall')
        s.box(u-0.45,u+0.45,-7.35,-6.85,8.95,9.75,mat='wall')
    import math as _m
    for k in range(12):
        a=2*_m.pi*k/12; x=15.5+3.25*_m.cos(a); y=5.5+3.25*_m.sin(a)
        s.box(x-0.42,x+0.42,y-0.42,y+0.42,12.35,13.2,mat='wall')
    for u in range(-9,7,3): s.box(u-0.32,u+0.32,9.55,10.1,0.7,3.9,mat='wall')
    s.chimney(-12,-3,8.6,11.4,w=1.1); s.chimney(8,-3.5,8.6,11.0,w=1.0)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6 m / total 13.2 m tower from two tall stories (17-ft ballroom) + 3-story tower photo; Overture height 5.82 m not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
