#!/usr/bin/env python3
"""Eaton, Moses, Jr., House (86003106), NH 137, Harrisville.
Evidence read/seen: NPS Text (Harrisville survey IP-3) + Photos p.1 viewed. c.1790 1.5-story five-bay white clapboard plank cape, pair of narrow windows either side of sidelighted center entry (four-pane sidelights, dark green trim, red door), large center chimney, two dormers added 1916, granite foundation, faces south on Rt137 NE corner Harrisville/Sargent Camp Rds; small one-story shed connects rear to large vertical-board barn to north (barn c.1840, moved c.1916). Photo: steep roof, two wide shed dormers, gable-end windows.
MATCH assumptive identity_held: nearest candidate 9f6136fd dist21.1m score18.9, no name; L footprint 139m2 = southern house block 14.1x8.7m + north-west barn wing 4.2m wide, converging with documented house+shed+barn-to-north complex and corner location. Next candidate 35.9m smaller. Anchor=footprint ring vertex-mean.
Frame: u at -10.8deg (east-ish), v north-ish. No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="86003106"; NAME="Eaton, Moses, Jr., House"; GERS="9f6136fd-4bde-4034-8ea6-46d88c920094"
ANG=-10.8; EAVE=2.7; TOTAL=6.3
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.28, 0.27, 0.26, 1]; ACCENT=[0.48, 0.22, 0.16, 1]; TEXTURE="clapboard"
ANCHOR=(-72.01945163333333,42.93513106666666)
FOOTPRINTS=[
 {'gersId': '9f6136fd-4bde-4034-8ea6-46d88c920094', 'version': 4, 'outline': [[-72.019461, 42.9351854], [-72.0195116, 42.9351925], [-72.0195419, 42.935077], [-72.0193723, 42.9350532], [-72.019352, 42.9351308], [-72.019471, 42.9351475], [-72.019461, 42.9351854]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000000aa359d93e0152c02d59ba27b477454021f994ad3f0152c0747b4963b4774540b559ab2c400152c0f31e679ab0774540b1bc50653d0152c09402c1d2af7745402ec72b103d0152c0bdbdb55db27745401b0e4b033f0152c0d4b7cce9b27745400aa359d93e0152c02d59ba27b4774540",-72.01945163333333,42.93513106666666)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # MASSING
    s.walls(-6.11,7.98,-7.25,1.49,0,2.7)
    s.roof_gable(-6.11,7.98,-7.25,1.49,2.7,6.3,axis='u',over=0.3)
    s.walls(-6.11,-1.89,1.49,5.76,0,3.0)
    s.roof_gable(-6.11,-1.89,1.49,5.76,3.0,5.2,axis='v',over=0.25)
    # OPENINGS: narrow window pairs flanking sidelighted centre entry (u=0.94)
    F=((7.98,-7.25),(-6.11,-7.25))
    for u in (-2.4,-1.1,3.0,4.3): s.win(F,(7.98-u)/14.09,0.75,1.0,2.3)
    for u in (0.09,1.79): s.win(F,(7.98-u)/14.09,0.35,0.6,2.2)  # sidelights
    s.win(F,0.5,1.15,0.15,2.35,'door')  # red door (brick-red accent)
    # Stage-5: two WIDE SHED dormers (not narrow gabled), regular paired windows
    for cu in (-2.6,4.5):
        s.walls(cu-1.7,cu+1.7,-7.3,-4.6,2.9,4.55,sides="EWS")
        s.roof_shed_v(cu-1.7,cu+1.7,-7.3,-4.6,4.55,5.05,over=0.12)
        seg=((cu-1.7,-7.3),(cu+1.7,-7.3))
        for t in (0.28,0.72): s.win(seg,t,0.8,3.15,4.35)
    for seg in (((-6.11,1.49),(-6.11,-7.25)),((7.98,-7.25),(7.98,1.49))):
        s.win(seg,0.5,0.85,1.0,2.3)
        for t in (0.4,0.6): s.win(seg,t,0.75,3.7,4.9)
    for t in (0.3,0.55,0.8): s.win(((-1.89,1.49),(7.98,1.49)),t,0.85,1.0,2.3)
    s.win(((-6.11,5.76),(-6.11,1.49)),0.5,0.85,1.2,2.4)
    s.win(((-1.89,5.76),(-6.11,5.76)),0.5,1.8,0.1,2.5,'door')
    s.win(((-1.89,1.49),(-1.89,5.76)),0.5,0.85,1.2,2.4)
    # REFINEMENT: brick chimney (accent now brick-red), granite base not green
    s.chimney(0.94,-2.88,5.4,7.3,w=1.1,mat='accent')
    s.band(-6.11,7.98,-7.25,1.49,0,0.45,mat='roof',off=0.07)
    s.band(-6.11,7.98,-7.25,1.49,2.45,2.7,mat='trim',off=0.06)
    s.steps(F,0.5,w=1.9,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.7m/total 6.3m from 1.5-story cape form and photo proportion (steep roof, low eave).",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
