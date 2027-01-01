#!/usr/bin/env python3
"""Page Coal and Coke Company Store (WV 161, Pageton).
Evidence: 1914 A.B. Mahood two-story brick company store on tall stone foundation, broad concrete platform front and east side with end steps, center door flanked by display windows (altered), five bays double-hung windows facade and west second story, eight bays east side, tall brick cornice with concrete parapet inscribed with company name, bold concrete entablature front and side corners, two-story rear brick wing, delivery entrance west/rear. Section 7 + Photos viewed (parapet store, platform).
MATCH: Top candidate score 34.9, dist 5.1 m, 510.2 m2; size/plan converge, footprint includes platform/rear wing. Accepted, flagged partial/merged.
Frame u at -47 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README."""
import math, sys
from pathlib import Path
REF="92000325"; NAME='Page Coal and Coke Company Store'; GERS="fd53caae-8363-43a5-a070-97da1dd0681d"
ANG=-47; EAVE=9.0; TOTAL=10.0
WALL=[0.56, 0.33, 0.25, 1]; ROOF=[0.34, 0.33, 0.32, 1]; ACCENT=[0.15, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-81.46459519999999, 37.349394249999996)
FOOTPRINTS=[
 {'gersId': 'fd53caae-8363-43a5-a070-97da1dd0681d', 'version': 4, 'outline': [[-81.4647202, 37.3494554], [-81.4647859, 37.3494246], [-81.4646486, 37.3492394], [-81.4645292, 37.3492953], [-81.4645487, 37.3493216], [-81.4645088, 37.3493403], [-81.4645292, 37.3493678], [-81.4645053, 37.349379], [-81.464469, 37.3493299], [-81.4644431, 37.3493421], [-81.4645799, 37.3495266], [-81.4646516, 37.3494931], [-81.4646708, 37.349519], [-81.4647425, 37.3494854], [-81.4647202, 37.3494554]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f0000009932cbf9bd5d54c08e345df4baac424015095c0dbf5d54c07db5fef1b9ac424076487bcdbc5d54c0c2bc6ce0b3ac42405f82aed8ba5d54c0c11259b5b5ac42408e79782abb5d54c0a9e4f791b6ac4240122d1e83ba5d54c061d6d52eb7ac42405f82aed8ba5d54c043a38515b8ac424065147074ba5d54c060747973b8ac42405f402fdcb95d54c0ea0198d7b6ac424095568d6fb95d54c0d84eef3db7ac4240413855adbb5d54c0810aa249bdac42402e8210dabc5d54c0bd569d30bcac4240fe59982abd5d54c0522ae109bdac4240eca35357be5d54c0f9b605f0bbac42409932cbf9bd5d54c08e345df4baac4240",-81.46459519999999,37.349394249999996)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(-12.5,12.5,-8.5,8.5,0,1.1,mat='trim')
    s.walls(-11,11,-7.5,7.5,1.1,9.0); s.box(-11.2,11.2,-7.7,7.7,9.0,9.25,mat='roof')
    s.walls(-16,-11,-4,4,1.1,8.2); s.box(-16.2,-10.8,-4.2,4.2,8.2,8.45,mat='roof')
    s.box(11,14.5,-8.5,8.5,0,1.1,mat='trim')

        # openings/features

    W(((11,-7.5),(11,7.5)),[0.14,0.32,0.5,0.68,0.86],1.15,5.6,8.3)
    W(((11,-7.5),(11,7.5)),[0.18,0.82],2.8,1.6,4.6); W(((11,-7.5),(11,7.5)),[0.5],1.7,1.1,4.6,'door')
    W(((-11,7.5),(11,7.5)),[i/9 for i in range(1,9)],1.1,5.6,8.3)  # eight east bays
    # stage-5: east ground floor is not documented as eight bays; alternate
    # sash + one secondary entrance only, no invented full rhythm
    W(((-11,7.5),(11,7.5)),[2/9,4/9,6/9,8/9],1.1,1.8,4.6)
    W(((-11,7.5),(11,7.5)),[5/9],1.25,1.1,4.4,'door')
    W(((-11,-7.5),(11,-7.5)),[0.15,0.32,0.5,0.68,0.85],1.1,5.6,8.3)  # five west bays
    W(((-11,-7.5),(11,-7.5)),[0.42,0.68,0.88],1.1,1.8,4.6)
    # delivery entrance in the west facade + concrete surface to the rear
    W(((-11,-7.5),(11,-7.5)),[0.16],2.1,1.1,4.5,'door')
    s.box(-9.5,-4.5,-10.6,-7.5,0,1.1,mat='trim')
    # two-story rear wing on the rear elevation, service entrance in its end
    W(((-16,-4),(-16,4)),[0.72],1.0,2.0,4.6); W(((-16,-4),(-16,4)),[0.3,0.7],1.0,5.4,7.8)
    W(((-16,-4),(-16,4)),[0.3],1.5,1.1,4.3,'door')
    W(((-16,4),(-11,4)),[0.5],1.0,5.4,7.8); W(((-16,-4),(-11,-4)),[0.5],1.0,5.4,7.8)

        # materials/refinement

    s.band(-11,11,-7.5,7.5,8.5,9.0,mat='trim',off=0.1)
    s.band(-11,11,-7.5,7.5,4.95,5.35,mat='trim',off=0.09)
    s.box(10.95,11.22,-4.5,4.5,9.0,10.0,mat='trim')  # parapet name panel; inscription lettering not modelled
    # concrete parapet continues around three sides over tall brick cornice
    s.box(-11.2,11.2,7.35,7.7,9.0,9.65,mat='trim'); s.box(-11.2,11.2,-7.7,-7.35,9.0,9.65,mat='trim')
    s.band(-11,11,-7.5,7.5,8.15,8.5,mat='wall',off=0.08)
    # tall stone foundation distinguished from the concrete platform (stage 5)
    s.band(-11,11,-7.5,7.5,0,1.1,mat='accent',off=0.09)
    s.band(-16,-11,-4,4,0,1.1,mat='accent',off=0.09)
    for h in (0.35,0.7): s.band(-11,11,-7.5,7.5,h,h+0.09,mat='trim',off=0.11)
    for v in (-7.5,7.5): s.box(10.6,11.25,v-0.4,v+0.4,4.9,5.45,mat='trim')
    s.steps(((11,-8.5),(14.5,-8.5)),0.5,w=2.4,top=1.1,n=4)
    s.steps(((14.5,8.5),(11,8.5)),0.5,w=2.4,top=1.1,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.0 m / total 10.0 m parapet from two stories on tall foundation + photo; Overture height 6.45 m not used as total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
