#!/usr/bin/env python3
"""U.S. Courthouse, Post Office and Customs House (76000144), Newport, Orleans County, VT.
Evidence: 1904 federal building, SW corner Main/Second: basement granite ashlar, first story banded rusticated Rutland marble, upper three stories red Flemish-bond brick, white marble keystones/sills, slate hipped roof, bracketed dentil cornice.
Evidence: All facades five bays; principal north facade centre bays recessed with quoining, black marble roundels, double-height third-story courtroom windows, bulls-eye dormers over centre bays, entrance marquee.
Evidence: 1930 one-story cream-brick addition obscures west first story. Photos north/east/west show marble base, brick upper, tall centre windows, hip roof.
Match: Chosen 2484e438 name United States Courthouse, Post Office and Customs House area502 26x19.5m; rejected top-scored 69c41ded (35.7, 4.3m from erroneous point, 252m2 house-scale) and other point neighbours.
Footprint problem: reassigned: NRHP point falls near unnamed houses 69c41ded etc.; chosen named footprint 2484e438 at Main/2nd SW corner matches nomination and published coordinates
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 26 deg.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix
(after independent stage-3 judge, HELD): plan shrunk to documented
75'4\"x57'4\" (23.0x17.5 m), true bull's-eye dormers on the roof slope,
recessed quoin-framed centre panels with black roundels and herring-bone
aprons, fourth-storey balconies, rusticated marble banding."""
import sys
from pathlib import Path
REF="76000144"; NAME='U.S. Courthouse, Post Office and Customs House'; GERS="2484e438-3aca-471d-b4d6-202a3bff0584"
ANG=26; EAVE=15.5; TOTAL=18.8
WALL=[0.58, 0.32, 0.24]; ROOF=[0.36, 0.38, 0.42]; ACCENT=[0.16, 0.2, 0.25]; TEXTURE="brick"
ANCHOR=(-72.2102941, 44.9351831)
FOOTPRINTS=[
 {'gersId': '2484e438-3aca-471d-b4d6-202a3bff0584', 'version': 2, 'outline': [[-72.210199, 44.9353119], [-72.2104956, 44.935211], [-72.2103892, 44.9350543], [-72.2100926, 44.9351552], [-72.210199, 44.9353119]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b9a981e6730d52c0a207e34cb8774640ec7c89c2780d52c003ee79feb47746409f5b4304770d52c0f93dfbdbaf7746406c883b28720d52c09857642ab3774640b9a981e6730d52c0a207e34cb8774640",-72.2102941,44.9351831)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # documented plan 23.0 x 17.5 m (75'4" x 57'4"), centred in the footprint
    s.walls(-11.5,11.5,-8.75,8.75,0,15.5); s.roof_hip(-11.5,11.5,-8.75,8.75,15.5,18.8,inset=6.2)
    s.box(-11.65,11.65,-8.9,8.9,0,4.3,mat="trim")  # banded rusticated marble first story
    for h in (1.05,2.15,3.25):  # rustication grooves
        s.band(-11.65,11.65,-8.9,8.9,h,h+0.14,mat="accent",off=0.04)
    s.band(-11.65,11.65,-8.9,8.9,0,0.85,mat="accent",off=0.05)  # granite-ashlar basement
    s.walls(-14.5,-11.5,-5.5,5.5,0,4.0,mat="trim"); s.box(-14.7,-11.3,-5.7,5.7,4.0,4.35,mat="roof")  # 1930 addition
    for u in (-8.8,-4.4,0,4.4,8.8):
        W(((-11.5,8.75),(11.5,8.75)),((u+11.5)/23,),1.5,1.1,3.6)
        W(((-11.5,8.75),(11.5,8.75)),((u+11.5)/23,),1.4,5.2,7.6)
        if abs(u)<=4.4:  # double-height courtroom windows, oculus light at head
            W(((-11.5,8.75),(11.5,8.75)),((u+11.5)/23,),1.7,8.4,13.6)
            s.win(((-11.5,8.75),(11.5,8.75)),(u+11.5)/23,0.62,12.75,13.37,"disc")
        else:  # outer bays: third-storey sash, fourth-storey French doors
            W(((-11.5,8.75),(11.5,8.75)),((u+11.5)/23,),1.3,8.6,11.2)
            W(((-11.5,8.75),(11.5,8.75)),((u+11.5)/23,),1.3,12.0,14.6)
            s.box(u-0.95,u+0.95,8.75,9.55,11.82,12.02,mat="trim")  # balcony slab
            s.rail(((u-0.95,9.5),(u+0.95,9.5)),12.02,12.85,n=6)
        W(((-11.5,-8.75),(11.5,-8.75)),((u+11.5)/23,),1.4,1.1,3.6)
        W(((-11.5,-8.75),(11.5,-8.75)),((u+11.5)/23,),1.3,5.2,7.6)
        W(((-11.5,-8.75),(11.5,-8.75)),((u+11.5)/23,),1.3,8.8,11.4)
        W(((-11.5,-8.75),(11.5,-8.75)),((u+11.5)/23,),1.3,12.2,14.7)
    for v in (-6.2,-3.1,0,3.1,6.2):
        for h0 in (5.2,8.8,12.2):
            W(((11.5,-8.75),(11.5,8.75)),((v+8.75)/17.5,),1.3,h0,h0+2.4)
            W(((-11.5,-8.75),(-11.5,8.75)),((v+8.75)/17.5,),1.3,h0,h0+2.4)
    s.win(((-11.5,8.75),(11.5,8.75)),0.5,1.9,0.25,3.7,"door")
    s.box(-2.4,2.4,8.75,10.6,3.9,4.25,mat="accent")  # entrance marquee
    for u in (-2.1,2.1): s.column(u,10.3,0,3.9,r=0.13)
    # recessed centre-bay panel, principal facade: quoin strips framing the
    # three centre bays, herring-bone aprons, black-marble roundels
    for u in (-6.7,6.7):
        for i in range(9):
            h=4.9+i*1.12; s.box(u-0.32,u+0.32,8.72,8.92,h,h+0.62,mat="trim")
    s.box(-6.7,6.7,8.72,8.9,14.75,15.05,mat="trim")
    for u in (-4.4,0,4.4):
        s.box(u-0.95,u+0.95,8.72,8.9,7.68,8.18,mat="accent")  # herring-bone apron
        s.win(((-11.5,8.75),(11.5,8.75)),(u+11.5)/23,0.8,7.95,8.75,"disc",mat="accent")  # roundel
    # true bull's-eye dormers on the north roof slope over the centre bays:
    # small housings breaking the slope, round window in the dormer face
    for u in (-4.4,0,4.4):
        s.box(u-0.78,u+0.78,6.55,7.75,15.75,16.95,mat="trim")
        s.pyramid(u,7.15,0.92,0.78,16.95,17.45)
        s.win(((u-0.78,7.75),(u+0.78,7.75)),0.5,0.95,15.95,16.9,"disc")
    s.brackets(((-11.5,8.75),(11.5,8.75)),15.0,n=14); s.brackets(((-11.5,-8.75),(11.5,-8.75)),15.0,n=14)
    s.band(-11.5,11.5,-8.75,8.75,4.3,4.75,mat="trim",off=0.12)
    s.band(-11.5,11.5,-8.75,8.75,11.55,11.9,mat="trim",off=0.09)
    s.steps(((-11.5,8.75),(11.5,8.75)),0.5,w=3.0,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 15.5m/ridge 18.8m from 4 stories + basement, tallest building in Newport; Overture height 6.2m rejected as under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
