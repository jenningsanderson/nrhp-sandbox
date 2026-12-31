#!/usr/bin/env python3
"""St. George's School and Convent (85002192), 12 Orange St., Manchester.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). Two connected-in-description late-19th-c. Romanesque Revival brick buildings: 1898 three-story square-plan school west end, high slate hipped roof copper cap, square chimneys N/S slopes, brownstone/brick dentil bands, raised basement 3/3, two-stage recessed arched window bays 8/2 first/second, 6/1 third, west facade projecting central bay flanked by arched entrances; 1899 three-story T-plan convent 40ft east, slate hipped roof, gabled dormers paired arched windows, central chimney, granite watertable, dentil band, rusticated first story, segmental-arch second/rectangular third windows, south projecting three-bay pavilion with monumental brownstone portal. Photo 1 (school SW, convent right) viewed.
MATCH: Chosen both: 176a769e v3 area719.9 school (23.9x29.2m + west bay) and 21956895 v2 area500.8 convent T-plan east. Rejected 7b162fdd north building 17.4m (alley/north houses). Identity: confident complex: school west footprint 176a769e score31.7 dist8.3 + convent east 21956895 score39.8 dist0.2, 40ft apart per nomination, both contributing; primary GERS = school, convent modelled at +25.6u offset. Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at 8.0deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85002192"; NAME="St. George's School and Convent"; GERS="176a769e-a405-4320-90ca-ca2fd1cad34e"
ANG=8.0; EAVE=12.0; TOTAL=16.4; W=23.9; D=29.2; OX=25.6; OY=-1.2
WALL=[0.55, 0.3, 0.26, 1]; ROOF=[0.42, 0.44, 0.46, 1]; ACCENT=[0.72, 0.62, 0.5, 1]; TEXTURE="brick"
ANCHOR=(-71.459669010,42.997114540)
FOOTPRINTS=[
 {'gersId': '176a769e-a405-4320-90ca-ca2fd1cad34e', 'version': 3, 'outline': [[-71.4595028, 42.9972106], [-71.4595082, 42.9972384], [-71.4595088, 42.9972419], [-71.4597996, 42.9972118], [-71.4597832, 42.997127], [-71.4598175, 42.9971235], [-71.4597993, 42.9970294], [-71.4597643, 42.997033], [-71.4597482, 42.9969499], [-71.4594582, 42.9969799], [-71.4595028, 42.9972106]]},
 {'gersId': '21956895-0283-4f96-be54-3e72cf442876', 'version': 2, 'outline': [[-71.4593948, 42.9970782], [-71.459379, 42.9969925], [-71.4591323, 42.9970168], [-71.4591477, 42.9971], [-71.4591903, 42.9970958], [-71.4592226, 42.9972708], [-71.4594041, 42.9972529], [-71.4594034, 42.9972487], [-71.4595082, 42.9972384], [-71.4595028, 42.9972106], [-71.4593984, 42.9972209], [-71.4593725, 42.9970804], [-71.4593948, 42.9970782]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000e89a6e7e68dd51c0be1cd198a47f45409bcf149568dd51c05e280582a57f4540590e999768dd51c0b759619fa57f4540b02d4d5b6ddd51c0b817e2a2a47f454004d083166ddd51c0b37a87dba17f4540392861a66ddd51c05a492bbea17f4540510e0b5a6ddd51c04413cda89e7f454093173ec76cdd51c0320400c79e7f454046d9b6836cdd51c00f20e80d9c7f454042b85dc367dd51c07aa290099d7f4540e89a6e7e68dd51c0be1cd198a47f4540",-71.459669010,42.997114540)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-10.4,13.5,-17.9,11.3,0,12.0)  # school main square block
    s.walls(-13.2,-10.4,-8.6,1.9,0,12.0)  # projecting west central bay
    s.roof_hip(-13.2,13.5,-17.9,11.3,12.0,16.2,7.0,over=0.45)
    s.walls(OX-3.3,OX+11.6,OY-16.4,OY+12.5,0,11.6)  # convent T stem
    s.walls(OX-5.3,OX+15.0,OY-16.4,OY-7.0,0,11.6)  # convent south pavilion block
    s.roof_hip(OX-5.3,OX+15.0,OY-16.4,OY+12.5,11.6,15.6,6.5,over=0.45)
    # Openings/features
    F=((-13.2,-8.6),(-13.2,1.9)); Sseg=((-10.4,-17.9),(13.5,-17.9)); Nseg=((13.5,11.3),(-10.4,11.3)); Eseg=((13.5,-17.9),(13.5,11.3))
    for t in (0.22,0.5,0.78):
        s.win(F,t,1.3,1.8,5.2,'arch'); s.win(F,t,1.3,5.8,9.2,'arch'); s.win(F,t,1.2,9.7,11.6,'rect')
    for seg in (Sseg,Nseg):
        for t in (0.14,0.3,0.46,0.62,0.78,0.92):
            s.win(seg,t,1.25,1.8,5.2,'arch'); s.win(seg,t,1.25,5.8,9.2,'arch'); s.win(seg,t,1.15,9.7,11.6,'rect')
    for t in (0.16,0.38,0.62,0.84):
        s.win(Eseg,t,1.25,1.8,5.2,'arch'); s.win(Eseg,t,1.25,5.8,9.2,'arch')
    s.win(((-10.4,-17.9),(-10.4,11.3)),0.32,1.8,0.4,3.8,'arch')  # school arched entrance (west recessed bay)
    CF=((OX-5.3,OY-16.4),(OX+15.0,OY-16.4)); CE=((OX+15.0,OY-16.4),(OX+11.6,OY+12.5)); CW=((OX-3.3,OY+12.5),(OX-5.3,OY-16.4))
    s.win(CF,0.5,2.0,0.3,4.2,'arch')  # convent monumental portal
    for t in (0.14,0.3,0.7,0.86):
        s.win(CF,t,1.25,1.8,5.4,'arch'); s.win(CF,t,1.2,6.2,9.0,'arch'); s.win(CF,t,1.15,9.6,11.3,'rect')
    for t in (0.2,0.45,0.7,0.9):
        s.win(CE,t,1.2,1.8,5.4,'arch'); s.win(CE,t,1.15,6.2,9.0,'arch')
        s.win(CW,t,1.2,1.8,5.4,'arch'); s.win(CW,t,1.15,6.2,9.0,'arch')
    # Refinement
    s.band(-13.2,13.5,-17.9,11.3,0,1.5,mat='trim',off=0.1)
    s.band(-13.2,13.5,-17.9,11.3,9.25,9.65,mat='trim',off=0.13)  # dentil band
    s.band(OX-5.3,OX+15.0,OY-16.4,OY+12.5,0,1.4,mat='trim',off=0.1)
    s.band(OX-5.3,OX+15.0,OY-16.4,OY+12.5,5.6,5.95,mat='trim',off=0.12)
    s.chimney(1.5,-13.5,13.5,17.2,w=1.6,mat='wall'); s.chimney(1.5,7.0,13.5,17.2,w=1.6,mat='wall')  # school N/S chimneys
    s.chimney(OX+4.0,OY+4.0,13.0,16.6,w=1.3,mat='wall')  # convent central chimney
    for u in (OX-1.0,OX+4.5,OX+10.0): s.dormer(u,OY-13.8,'S',11.9,w=1.5,h=1.7,depth=1.6)
    s.box(-13.55,-13.15,-4.6,-2.1,4.0,5.1,mat='trim')  # name/date tablet block
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 12.0m/total 16.4m from nomination stories/dimensions + photo proportion; Overture height 10.324997901916504 checked, not copied.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
