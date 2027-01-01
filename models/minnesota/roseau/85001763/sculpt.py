#!/usr/bin/env python3
"""Roseau County Courthouse (85001763), 216 Center St., W., Roseau.
Evidence: 1913 two-story rectangular brick courthouse (Lignell and Loebeck) capped by a simple hipped roof, 1/1 double-hung sash, front windows grouped in pairs across five bays separated by simple two-story brick pilasters with Ionic capitals, side single windows in two-story recessed vertical panels, original arched recessed doorway modified by a one-story entrance section added 1968; photo shows 'ROSEAU COUNTY COURTHOUSE' lettering below the eave, entrance canopy, two small roof chimneys/vents and a light-coloured hip roof over dark brick. Nomination photo viewed.
MATCH: Score 90.0 point-in-footprint, area 451.8m2, sole plausible candidate; footprint 25.0x18.0m fits the five-bay front. Front taken as the south long facade (Center St side); orientation flag - nomination photo does not state direction. Anchor = footprint ring vertex-mean, never the NRHP point.
Frame: u at 0deg from east, bounds u -10.0..15.0, v -10.8..7.2 (m about anchor).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001763"; NAME="Roseau County Courthouse"; GERS="db48ac7e-b2bf-4857-9645-399b27e726a8"
ANG=0; EAVE=7.6; TOTAL=9.8; U0,U1,V0,V1=-10.0,15.0,-10.8,7.2
WALL=[0.4, 0.22, 0.17, 1]; ROOF=[0.62, 0.63, 0.62, 1]; ACCENT=[0.78, 0.74, 0.66, 1]; TEXTURE="brick"
ANCHOR=(-95.7655709,48.8459552)
FOOTPRINTS=[
 {'gersId': 'db48ac7e-b2bf-4857-9645-399b27e726a8', 'version': 2, 'outline': [[-95.7657073, 48.84602], [-95.7657069, 48.8458575], [-95.7653663, 48.8458579], [-95.7653668, 48.8460204], [-95.7657073, 48.84602]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000bef3305901f157c087e123624a6c48409474835701f157c0c5c9fd0e456c484079fdeec2fbf057c018c85812456c48406ddc07c5fbf057c0dadf7e654a6c4840bef3305901f157c087e123624a6c4840",-95.7655709,48.8459552)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-10.0,15.0,-10.8,7.2,0,7.6)
    s.roof_hip(-10.0,15.0,-10.8,7.2,7.6,9.8,6.5,over=0.4)

    SF=((15.0,-10.8),(-10.0,-10.8)); NF=((-10.0,7.2),(15.0,7.2))
    for seg in (SF,NF):
        for t in (0.12,0.31,0.5,0.69,0.88):
            s.win(seg,t,1.7,1.3,3.6); s.win(seg,t,1.7,4.7,7.0)  # paired windows, five bays
    s.win(SF,0.5,1.8,0.15,3.1,'door')
    WF=((-10.0,7.2),(-10.0,-10.8)); EF=((15.0,-10.8),(15.0,7.2))
    for seg in (WF,EF):
        for t in (0.22,0.5,0.78):
            s.win(seg,t,1.05,1.3,3.6); s.win(seg,t,1.05,4.7,7.0)

    for u in (-7.6,-2.6,2.4,7.4,12.4):  # two-story pilasters with capitals, front
        s.box(u-0.32,u+0.32,-11.05,-10.75,0,7.6,mat='wall')
        s.box(u-0.48,u+0.48,-11.12,-10.72,7.05,7.45,mat='trim')
    s.box(-3.5,8.5,-11.0,-10.7,7.15,7.55,mat='accent')  # courthouse lettering band
    s.box(0.2,4.8,-12.1,-10.8,3.35,3.6,mat='trim')  # 1968 entrance canopy/section
    for u in (-4.0,9.0): s.chimney(u,-1.8,9.0,10.5,0.55)
    s.band(-10.0,15.0,-10.8,7.2,0,0.55,mat='trim',off=0.08)
    s.steps(((15.0,-10.8),(-10.0,-10.8)),0.5,w=2.6,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 9.8m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
