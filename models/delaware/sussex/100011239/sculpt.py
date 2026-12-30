#!/usr/bin/env python3
"""Isaacs & Sons Cold Storage Building (107 Depot Street, Georgetown).
Evidence: NPS Text/Photos PDFs not digitized (placeholder PNG returned 2026-12-30); substitute DE SHPO nomination PDF (history.delaware.gov, Isaacs-Sons_NR-Nomination_SRB-Draft.pdf) Section 7 + Photos 1-5 viewed. Roughly three-story, eight bay wide and nine bay deep vernacular commercial warehouse; south elevation fronts Depot Street, three stories except stair/elevator well rising to four, running-bond brick, eight primary bays divided by monumental pilasters to stepped coping at parapeted walls, three doors on raised primary floor, brick-infilled former windows, metal multi-light windows, lean-to extensions east and west (west brick/copper shed roof with western entry, east wood-panelled/metal roof), east nine-bay enclosed loading dock with roll-up/sliding doors, north-east 1948 three-story appendix, north-west two-story six-bay section, west north two-story five-bay and west south one-story four-bay lean-to with tripartite windows. Flat/parapet roofs inferred from parapet/coping text and photos (no pitched roof visible).
MATCH: chosen top candidate, point-in-footprint, NRHP polygon overlap 0.99 of footprint; footprint rectangle 39.7x42.2 m in uv frame (u along Depot St south facade at 40.2 deg, v NW). Simplified rectangle swallows lean-tos/dock, so stepped masses are placed inside it; anchor unverified.
Frame u at 40.2 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100011239"; NAME="Isaacs & Sons Cold Storage Building"; GERS="d58e213f-1191-4125-82b8-66a0f6616fd6"
ANG=40.2; EAVE=10.8; TOTAL=13.8
WALL=[0.55, 0.28, 0.2, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.12, 0.13, 0.14, 1]; TEXTURE="brick"
ANCHOR=(-75.38672522, 38.693399240000005)
FOOTPRINTS=[
 {'gersId': 'd58e213f-1191-4125-82b8-66a0f6616fd6', 'version': 2, 'outline': [[-75.3867111, 38.6936075], [-75.3870607, 38.6933761], [-75.3867464, 38.6930868], [-75.3863968, 38.6933183], [-75.3867111, 38.6936075]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000003e0e9dfbfd852c052616c21c858434048043e9ac5d852c0fda94c8cc058434021f6f873c0d852c008a57911b7584340dcd1a4b9bad852c0f21b70a7be58434003e0e9dfbfd852c052616c21c8584340",-75.38672522,38.693399240000005)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat=mat)
    # --- massing (stage 5: NE/NW split moved west: north elevation is
    # 2-bay east + 6-bay west, split at u=6.0, not two equal halves) ---
    s.box(-23.9,16.0,-25.4,17.0,0,1.1,mat='trim')  # parged foundation / raised floor
    s.walls(-19,15.9,-25.25,-4,0,10.8); s.box(-19.2,16.1,-25.45,-3.8,10.8,10.95,mat='roof')  # 1929 south block, parapet
    s.walls(6.0,15.9,-4,16.85,0,9.6); s.box(5.8,16.1,-4.2,17.05,9.6,9.75,mat='roof')  # 1948 NE appendix (2-bay north)
    s.walls(-23.8,6.0,-4,16.85,0,7.2); s.box(-24.0,6.2,-4.2,17.05,7.2,7.35,mat='roof')  # NW two-story section (6-bay north)
    s.walls(-23.8,-19,-25.25,-4,0,3.8); s.roof_shed_u(-23.8,-19,-25.25,-4,3.5,4.2)  # west lean-to
    s.walls(9,13.5,-25.25,-20,10.8,13.8); s.box(8.8,13.7,-25.45,-19.8,13.8,13.95,mat='roof')  # elevator/stair tower
    s.walls(14.8,16.0,-25.2,16.8,0,3.2,mat='trim'); s.roof_shed_u(14.8,16.0,-25.2,16.8,3.2,3.7)  # east dock, pale wood paneling
    # --- openings/features (stage 5 fenestration per Sec.7 infill record) ---
    S=((-19,-25.25),(15.9,-25.25)); E=((15.9,-25.25),(15.9,16.85)); N=((15.9,16.85),(-23.8,16.85)); Wd=((-23.8,16.85),(-23.8,-25.25))
    bays=[-19+34.9*(i+0.5)/8 for i in range(8)]  # south bay centres
    W(S,[0.086,0.487,0.888],1.4,1.1,3.5,'door')  # three south doors, raised floor
    s.box(-15.1,-14.7,-25.42,-25.18,1.1,3.5,mat='trim')  # west door sidelight
    s.box(-16.8,-15.2,-25.42,-25.18,3.5,3.85,mat='trim')  # bifurcated transom
    W(S,[(bays[0]+19)/34.9],1.8,1.5,3.4)  # SW first-story casement (only open south window)
    # Brick-infilled south openings: all 3rd-story bays, 2nd-story west
    # four bays; east 1st/2nd bays originally windowless (blank brick).
    for u in bays:
        s.box(u-0.8,u+0.8,-25.4,-25.16,7.9,10.0,mat='wall')
        s.box(u-0.85,u+0.85,-25.44,-25.16,7.78,7.9,mat='trim')
    for u in bays[:4]:
        s.box(u-0.8,u+0.8,-25.4,-25.16,4.6,6.7,mat='wall')
        s.box(u-0.85,u+0.85,-25.44,-25.16,4.48,4.6,mat='trim')
    for u in bays[1:3]:
        s.box(u-0.8,u+0.8,-25.4,-25.16,1.5,3.4,mat='wall')
    # East dock: nine bays, three south casement bays, six roll-up/sliding doors
    dock=[-25.2+42*(i+0.5)/9 for i in range(9)]
    for v in dock[:3]: W(E,[(v+25.25)/42.1],1.8,1.2,2.7)
    for v in dock[3:]: W(E,[(v+25.25)/42.1],2.8,0.2,2.9)
    # East upper: one 3rd-story window + infill, no 2nd-story/appendix windows,
    # three 4th-story/tower windows
    W(E,[( -21+25.25)/42.1],1.5,8.2,10.2)
    for v in (-16,-11,-6):
        s.box(15.78,16.02,v-0.75,v+0.75,8.2,10.2,mat='wall')
    W(((13.5,-25.25),(13.5,-20)),[0.5],1.2,11.4,13.2)
    W(((9,-25.25),(13.5,-25.25)),[0.3,0.72],1.2,11.4,13.2)
    # North: east 2-bay appendix (window + roll-up, plywood above east bay)
    W(N,[(15.9-13.4)/39.7],1.6,1.4,3.4); W(N,[(15.9-8.4)/39.7],2.6,0.2,2.9,'door')
    for h0,h1 in ((4.4,6.2),(7.4,9.2)):
        s.box(12.6,14.2,16.78,17.02,h0,h1,mat='trim')
    # North: west 6-bay two-story section
    nb=[-23.8+29.8*(i+0.5)/6 for i in range(6)]
    for u in (nb[0],nb[2],nb[4]): W(N,[(15.9-u)/39.7],1.6,1.4,3.4)
    for u in (nb[1],nb[3]): W(N,[(15.9-u)/39.7],2.6,0.2,2.9,'door')
    for u in (nb[0],nb[1],nb[3],nb[4]): W(N,[(15.9-u)/39.7],1.6,4.4,6.2)
    s.box(nb[2]-0.8,nb[2]+0.8,16.78,17.02,4.2,6.4,mat='trim')  # plywood-covered door
    # West: north 5-bay section + south 4-bay lean-to tripartite windows
    W(Wd,[(16.85-12)/42.1],1.6,1.4,3.4); W(Wd,[(16.85-7)/42.1],2.6,0.2,2.9,'door')
    W(Wd,[(16.85-2)/42.1],1.1,0.2,3.2,'door')
    W(Wd,[(16.85-12)/42.1],1.6,4.4,6.2)
    s.box(-24.02,-23.78,1.2,2.8,4.2,6.4,mat='trim')  # plywood barn door, 2nd story
    for v in (-22,-17,-12,-7): W(Wd,[(16.85-v)/42.1],1.6,1.2,3.0)
    # --- materials/refinement ---
    for i in range(9):  # monumental south pilasters to stepped coping
        u=-19+34.9*i/8; s.box(u-0.28,u+0.28,-25.58,-25.08,1.1,11.0,mat='wall')
        s.box(u-0.38,u+0.38,-25.62,-25.08,10.8,11.12,mat='trim')
        s.box(u+0.34,u+0.46,-25.62,-25.5,1.1,10.8,mat='accent')  # scupper leader
    for i in range(5):  # east pilasters, south half
        v=-25.25+21.25*i/4; s.box(15.72,16.22,v-0.28,v+0.28,3.2,11.0,mat='wall')
    for i in range(7):  # north pilasters, west section
        u=-23.8+29.8*i/6; s.box(u-0.28,u+0.28,16.6,17.1,0,7.35,mat='wall')
    s.band(-19,15.9,-25.25,-4,10.55,10.85,mat='trim',off=0.10)  # concrete coping
    for t in (0.086,0.487,0.888):
        s.steps(S,t,w=2.0,top=1.1,n=4)  # concrete entry stairs
        u=-19+34.9*t; s.box(u-1.05,u-0.95,-26.6,-25.4,1.1,2.0,mat='accent')  # entry railing
        s.box(u+0.95,u+1.05,-26.6,-25.4,1.1,2.0,mat='accent')
    for i in range(10):  # dock vertical wood paneling rhythm
        v=-25.2+42*i/9; s.box(15.95,16.12,v-0.09,v+0.09,0.1,3.2,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Parapet 10.8 m (3 warehouse stories over raised first floor, Photo 1 proportion; Overture height 9.64 m), elevator/stair tower 13.8 m (4th story).",photo_credit="DE SHPO nomination substitute (NPS PDFs not digitized), Photos 1-5")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
