#!/usr/bin/env python3
"""Malad Second Ward Tabernacle (79000803), 20 S. 100 W. St., Malad City, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche1-5).
1914-15 Malad Second Ward tabernacle/stake house, massive red brick, one tall story on elevated basement, double-pitched end-gabled roof, rectangular plan elaborated on street (east, per photo caption 'view from east') side by outset parapeted square corner tower containing main entrance (NE corner in footprint) and parapeted gable with white stone trim and molded belt course following gable angle, large tripartite round-headed green stained-glass window with stepped voussoir/keystone white stone trim, blind arches and fanlights with same motif, gabled overdoors on volute brackets, battlemented tower with shallow buttresses, crosses in gable/tower blind arch (modelled as trim slabs, no lettering). Photo 1 viewed.
MATCH: Point-in-footprint, corrected score 90.0, dist 0.0 m, area 1067.9 m2; footprint is main block plus NE tower/entry wing and SW rear wing (later LDS complex additions within same Overture outline, modelled lower/plain and flagged). Margin over next candidate (0.0).
Anchor = footprint ring vertex-mean, never NRHP point. Frame ANG=0: u=east, v=north (m).
No procedural generator; explicit dimensions from evidence above.
STAGE-5 (2026-12-30): Stage-5 fix: historic tabernacle rebuilt at its own scale inset in the merged LDS-complex outline -- steep east gable (eave 8.2 m, ridge 15.4 m) instead of the shallow 35 m-deep block, narrow battlemented NE corner tower (6.2 m wide, to 15.6 m) with buttresses, blind arch/cross, gabled overdoor and steps inside the outline; SW and NE later additions demoted to low plain blocks with sparse openings. Tripartite round-headed window (documented round heads retained), gable belt course following the roof angle, side windows irregular. Merged-footprint flag stands.STAGE-6 (2026-12-30): merged-outline additions demoted further so they no
longer obscure the east front or dominate the iso -- NE addition reduced to a
low terrace plinth clear of the tripartite window, SW addition lowered,
shrunk and set back from the tabernacle south wall; tripartite round-headed
window enlarged; tower top rebuilt as a solid parapet band with merlons over
a filled flat roof (no hollow parapet box); gabled overdoor rebuilt as a
pediment on volute brackets (no dark diamond slab); entry stair widened with
cheek walls to the elevated basement.
"""
import math, sys
from pathlib import Path
REF="79000803"; NAME="Malad Second Ward Tabernacle"; GERS="568e258a-11b9-4a66-a479-b60998ac2a29"
ANG=0.0; EAVE=8.2; TOTAL=15.4
WALL=[0.55, 0.3, 0.25, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="brick"
ANCHOR=(-112.248852163, 42.185106613)
FOOTPRINTS=[
 {'gersId': "568e258a-11b9-4a66-a479-b60998ac2a29", 'version': 1, 'outline': [[-112.2486148, 42.1852677], [-112.2489722, 42.1852676], [-112.248972, 42.1850902], [-112.2491111, 42.1850901], [-112.249111, 42.1849489], [-112.2487107, 42.184949], [-112.2487108, 42.1851197], [-112.2486147, 42.1851197], [-112.2486148, 42.1852677]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000004dd30c4ee90f5cc0a8401cdab61745403e271829ef0f5cc0148145d9b6174540a9674128ef0f5cc0b1e72109b117454084e4ae6ff10f5cc01c284b08b1174540ba84436ff10f5cc03177d267ac17454094aa48e0ea0f5cc0c636a968ac1745405e0ab4e0ea0f5cc034ac9800b21745408373a14de90f5cc034ac9800b21745404dd30c4ee90f5cc0a8401cdab6174540",-112.248852163,42.185106613)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-21.36,19.59,-17.43,17.81
SEG_S=((U0,V0),(U1,V0)); SEG_N=((U1,V1),(U0,V1)); SEG_E=((U1,V0),(U1,V1)); SEG_W=((U0,V1),(U0,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Merged LDS-complex outline: historic tabernacle at its own scale inset
    # (east gable front x=11.7, steep roof), later additions demoted low/plain.
    s.walls(-9.9,11.7,-2.0,V1,0,EAVE)
    s.roof_gable(-9.9,11.7,-2.0,V1,EAVE,15.4,axis="u",over=0.45)
    # STAGE-6 demotion: additions no longer obscure the east front / iso.
    # SW addition lowered, shrunk and set back south of the tabernacle wall;
    # NE addition reduced to a low terrace plinth clear of the great window.
    s.walls(-20.8,2.0,-16.9,-6.5,0,3.6,mat="wall")
    s.box(-21.0,2.2,-17.1,-6.3,3.6,3.9,mat="roof")
    for t in (0.25,0.55,0.85):
        s.win(((-20.8,-16.9),(2.0,-16.9)),t,1.2,1.1,3.1)
    s.box(12.2,19.1,1.9,10.8,0,1.05,mat="accent")            # NE terrace plinth
    s.box(12.0,19.3,1.7,11.0,1.05,1.25,mat="trim")
    # Narrow battlemented corner tower at NE, inside the outline
    s.walls(11.7,17.9,11.0,V1,0,14.6)
    for v in (11.3,17.5): s.box(17.5,18.25,v-0.45,v+0.45,0,14.6,mat="wall")  # buttresses
    # Solid parapet band + filled flat roof + merlons (no hollow box)
    s.box(11.55,18.05,10.85,17.95,14.6,15.0,mat="roof")      # filled tower roof
    for u0,u1,v0,v1 in ((11.55,18.05,17.45,17.95),(11.55,18.05,10.85,11.35),
                        (17.55,18.05,10.85,17.95),(11.55,12.05,10.85,17.95)):
        s.box(u0,u1,v0,v1,14.6,15.25,mat="wall")             # parapet band
        s.box(u0-0.06,u1+0.06,v0-0.06,v1+0.06,15.25,15.42,mat="trim")
    for u in (12.3,14.0,15.7,17.4):
        s.box(u-0.35,u+0.35,17.45,17.95,15.42,15.95,mat="wall")
        s.box(u-0.35,u+0.35,10.85,11.35,15.42,15.95,mat="wall")
    for v in (12.4,14.4,16.4):
        s.box(17.55,18.05,v-0.35,v+0.35,15.42,15.95,mat="wall")
        s.box(11.55,12.05,v-0.35,v+0.35,15.42,15.95,mat="wall")
    s.win(((17.9,11.0),(17.9,V1)),0.5,2.3,1.9,5.2,"door")
    s.win(((17.9,11.0),(17.9,V1)),0.5,1.7,9.3,12.9,"arch")   # blind arch + cross below
    s.box(17.92,18.08,14.25,14.55,10.3,12.2,mat="trim")
    s.box(17.92,18.08,13.95,14.85,11.55,11.85,mat="trim")
    for t in (0.32,0.68):
        s.win(((17.9,11.0),(17.9,V1)),t,0.75,6.1,7.9)
    # Gabled overdoor: pediment roof on volute brackets over the tower door
    s.roof_gable(17.85,19.3,12.55,16.25,5.5,6.9,axis="u",over=0.12)
    s.box(17.85,19.3,12.55,16.25,5.28,5.5,mat="trim")        # overdoor entablature
    for v in (12.9,15.9):
        s.box(17.9,18.85,v-0.16,v+0.16,4.55,5.28,mat="trim") # volute brackets
        s.cyl(18.7,v,0.22,4.35,4.62,mat="trim",seg=8)
    s.steps(((17.9,11.0),(17.9,V1)),0.5,w=3.4,top=1.9,n=7)   # elevated-basement stair
    for v in (12.55,16.25):                                  # stair cheek walls
        s.box(17.9,19.55,v-0.18,v+0.18,0,1.55,mat="wall")
    # Tripartite round-headed stained-glass window on the east gable front
    seg=((11.7,-2.0),(11.7,11.0))
    s.win(seg,0.5,2.7,2.7,9.4,"arch")
    s.win(seg,0.22,1.55,2.7,8.2,"arch"); s.win(seg,0.78,1.55,2.7,8.2,"arch")
    for t in (0.3,0.7): s.win(seg,t,1.1,0.55,1.75)            # basement windows
    s.box(11.55,11.88,3.9,4.2,10.6,12.9,mat="trim")          # gable cross
    s.box(11.55,11.88,3.55,4.55,12.0,12.3,mat="trim")
    # Belt course following the gable angle (stepped trim on east face)
    for i in range(9):
        v=-1.6+i*1.15; h=EAVE+0.25+i*0.82
        s.box(11.55,11.9,v,v+1.2,h,h+0.32,mat="trim")
        v2=17.4-i*1.15
        s.box(11.55,11.9,v2-1.2,v2,h,h+0.32,mat="trim")
    # Tall round-headed side windows, irregular (no invented grid)
    for t in (0.22,0.5,0.78):
        s.win(((-9.9,V1),(11.7,V1)),t,1.35,3.2,7.5,"arch")
    for t in (0.3,0.68):
        s.win(((11.7,-2.0),(-9.9,-2.0)),t,1.35,3.2,7.5,"arch")
    s.band(-9.9,11.7,-2.0,V1,0,1.9,mat="accent",off=0.09)
    s.band(11.7,17.9,11.0,V1,8.35,8.7,mat="trim",off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 14.0m from nomination form, story count and photo proportion; Overture height not available.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
