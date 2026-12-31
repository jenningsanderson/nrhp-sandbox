#!/usr/bin/env python3
"""White Hall. Evidence: NPS Text Sec.7 + Photos ph01,03,05,07,09,11 viewed (facade ph03, side ph09, rear oblique ph11; outbuildings ph21-25 NOT modelled). Frame gable-roofed two-story symmetrical five-bay main block c.1860, roughly 40x20 ft, weatherboard painted white, six-over-six sash larger than rear wing, double-leaf door with transom/sidelights, shed porch with bracketed cornice and four square columns sheltering three center bays, low-pitched corrugated-metal gable, brick interior end chimneys, box cornice/frieze scroll brackets. Two-and-one-half-story rear wing (c.1830 original 16x20 ft + one-bay addition + half-story) creates T; three-over-six sash at half-story. MATCH: top candidate, exact name White Hall, score 56.5 dist 8.5m area 186.7; footprint in u(7deg)/v frame reads exactly as main block u-7.2..7.6 v-4.6..2.8, center porch protrusion v-7.4..-4.6, rear wing u-3.8..1.9 v2.8..13.4 (wider/deeper than text dims, footprint-rooted). Anchor unverified.
Frame u at 7 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="90001072"; NAME="White Hall"; GERS="027e1e1f-d460-48b7-9ca0-02aca7b71961"
ANG=7; EAVE=6.2; TOTAL=9.0
WALL=[0.93, 0.91, 0.85, 1]; ROOF=[0.45, 0.47, 0.48, 1]; ACCENT=[0.12, 0.16, 0.14, 1]; TEXTURE="weatherboard"
ANCHOR=(-75.72125254166666, 39.57343240833333)
FOOTPRINTS=[
 {'gersId': '027e1e1f-d460-48b7-9ca0-02aca7b71961', 'version': 2, 'outline': [[-75.7212524, 39.5735548], [-75.7213149, 39.5735447], [-75.721298, 39.5734349], [-75.7213374, 39.5734321], [-75.7213267, 39.5733805], [-75.7212846, 39.5733874], [-75.7212792, 39.5733626], [-75.721188, 39.5733708], [-75.7211907, 39.5733957], [-75.7211585, 39.5733998], [-75.7211692, 39.5734659], [-75.7212309, 39.5734597], [-75.7212524, 39.5735548]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d000000568ad3ff28ee52c05e3b623e6ac943408567f8052aee52c0a6a5a8e969c94340e52a16bf29ee52c049f1965066c943406d9857642aee52c001fd193966c94340d38e76372aee52c002d53f8864c94340f106e28629ee52c0207821c264c943403ed23b7029ee52c0f1df17f263c943402191b6f127ee52c09d3de13664c943407aab09fd27ee52c06195c10765c94340e02efb7527ee52c03744262a65c943407b38dca227ee52c084efa25467c943405617a6a528ee52c07889a02067c94340568ad3ff28ee52c05e3b623e6ac94340",-75.72125254166666,39.57343240833333)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-7.2,7.6,-4.8,3.0,0,0.35,mat='trim'); s.box(-4.0,2.1,2.6,13.6,0,0.35,mat='trim')
    s.walls(-7.0,7.5,-4.6,2.8,0,6.2)  # five-bay main block, facade south v=-4.6
    s.roof_gable(-7.0,7.5,-4.6,2.8,6.2,7.9,axis="u",over=0.45)  # low-pitched metal gable
    s.walls(-3.8,1.9,2.8,13.2,0,6.6)  # 2.5-story rear wing
    s.roof_gable(-3.8,1.9,2.8,13.2,6.6,8.4,axis="v",over=0.4)
    s.box(-3.2,4.7,-7.4,-4.6,0,0.35,mat='trim')  # porch deck, footprint protrusion
def openings(s):
    for u in (-5.6,-2.8,2.9,5.7):  # facade windows flanking center door, both floors
        s.win(((u-0.6,-4.6),(u+0.6,-4.6)),0.5,0.95,1.0,2.9); s.win(((u-0.6,-4.6),(u+0.6,-4.6)),0.5,0.95,3.9,5.7)
    s.win(((-0.6,-4.6),(1.5,-4.6)),0.5,1.5,0.35,2.75,"door")  # double-leaf, transom+sidelights
    s.win((( -0.6,-4.6),(1.5,-4.6)),0.5,0.95,3.9,5.7)
    for u0 in (-7.0,7.5):  # gable ends: two windows/floor (ph09/11)
        for v in (-2.6,0.6):
            s.win(((u0,v-0.6),(u0,v+0.6)),0.5,0.85,1.0,2.8); s.win(((u0,v-0.6),(u0,v+0.6)),0.5,0.85,3.9,5.6)
    for v in (5.2,8.4,11.4):  # rear wing sides, 6/6 below, 3/6 half-story
        for u0 in (-3.8,1.9):
            s.win(((u0,v-0.55),(u0,v+0.55)),0.5,0.8,1.0,2.7); s.win(((u0,v-0.55),(u0,v+0.55)),0.5,0.8,3.6,5.2); s.win(((u0,v-0.45),(u0,v+0.45)),0.5,0.65,5.7,6.5)
    for u in (-2.4,0.2):  # rear wing north endwall
        s.win(((u-0.55,13.2),(u+0.55,13.2)),0.5,0.8,1.0,2.7); s.win(((u-0.55,13.2),(u+0.55,13.2)),0.5,0.8,3.8,5.4)
    s.win(((-3.8,3.6),(-3.8,4.8)),0.5,0.9,0.35,2.4,"door")  # hyphen west door
def refine(s):
    s.shed_v_step=20; s.roof_shed_v(-3.2,4.7,-7.4,-4.6,3.15,3.75,over=0.25)  # shed porch roof
    for u in (-2.9,-0.4,2.2,4.4): s.column(u,-7.05,0.35,3.15,0.11)  # four square columns (round approx)
    s.band(-7.0,7.5,-4.6,2.8,5.95,6.25,mat='trim',off=0.1)  # box cornice/frieze
    s.brackets(((-7.0,-4.6),(7.5,-4.6)),5.95,n=14)  # scroll brackets, facade
    s.chimney(-6.6,-0.9,6.2,9.0,0.85,mat='wall'); s.chimney(7.1,-0.9,6.2,9.0,0.85,mat='wall')  # main end chimneys
    s.chimney(-0.95,12.7,6.6,9.0,0.8,mat='wall')  # rear wing north chimney
    s.steps(((-0.6,-7.4),(1.5,-7.4)),0.5,w=2.2,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 6.2/ridge 7.9m low-pitched per ph03; rear wing eave 6.6/ridge 8.4, chimneys 9.0. Overture height 4.70m below eave, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
