#!/usr/bin/env python3
"""Zeeland Hall (1936 WPA Colonial Revival), 211 S Main Ave, Zeeland. Section 7 +
Text-PDF photos viewed: one-story modified rectangle 58ft E/W sides x 98ft N/S
elevations, poured concrete yellow stucco, front-gable asphalt roof facing Main
west, wooden bell tower rounded arches four sides pyramidal roof on centre front
entry, central section higher wood-frame medium-pitch gable, N/S wings half-hip
roofs; symmetrical facade recessed double doors fanlight sunburst above, bullet
windows flanking 4/4 sash above entry, 4-light windows flanking entry, ZEELAND
HALL 1936 lettering (board only); N/S elevations thirteen 4-light windows each,
bullet window W covered, door E; 1946 E addition concrete block clipped gable,
jail cells barred windows, fire-truck overhead door east.
Match: certain: point-in-footprint 645m2, main block 30.1x19.4m vs nomination 98x58ft + E 1946 addition, front W Main Ave. Chosen 93fc2f5b-3aa5-4186-8e50-1637ee3995c9 v2 score 90.0 0.0m 645.4m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0 deg from east.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate
(no stage-4; judge HELD). Stage-5 fix: yellow-stucco wall factor, full thirteen 4-light windows each N/S at regular spacing, enlarged bell tower (rounded arches 4 sides, cornice, pyramidal roof), larger fanlight + lettering board, symmetric bullet windows kept."""
import sys
from pathlib import Path
REF="16000368"; NAME='Zeeland Hall'; GERS="93fc2f5b-3aa5-4186-8e50-1637ee3995c9"
ANG=0; EAVE=6.8; TOTAL=12.6
WALL=[0.86, 0.78, 0.58, 1]; ROOF=[0.42, 0.4, 0.37, 1]; ACCENT=[0.34, 0.32, 0.3, 1]; TEXTURE="stucco"
ANCHOR=(-99.82997505,45.9715123125)
FOOTPRINTS=[
 {"gersId": "93fc2f5b-3aa5-4186-8e50-1637ee3995c9", "version": 2, "outline": [[-99.8297901, 45.9714939], [-99.8297898, 45.9715531], [-99.8299069, 45.9715535], [-99.8299067, 45.9715879], [-99.8302954, 45.971589], [-99.8302964, 45.971414], [-99.8299078, 45.9714128], [-99.8299073, 45.9714943], [-99.8297901, 45.9714939]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000da82ef471bf558c0ba6180e959fc46407b63ad461bf558c0e9691bda5bfc4640628ed4311df558c03c6876dd5bfc4640cdcefd301df558c03cd807fe5cfc46403b41518f23f558c0a11342075dfc464023ff829323f558c03370404b57fc464080ec9a351df558c039752f4157fc46408c0d82331df558c00e60dbec59fc4640da82ef471bf558c0ba6180e959fc4640",-99.82997505,45.9715123125)
T,_th=uv_transform(ANG)
def make():
    s=UVSculptor(PTS,T,_th)
    if ANG:
        def _box(u0,u1,v0,v1,h0,h1,mat="trim"):
            s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
        s.box=_box
    return s
def massing(s):
    s.walls(-24.9,5.3,-6.2,3.8,0,6.8)                   # central hall section
    s.roof_gable(-24.9,5.3,-6.2,3.8,6.8,9.4,axis="u",over=0.5)
    s.walls(-24.9,5.3,3.8,8.5,0,4.6)                    # N wing half-hip
    s.roof_hip(-24.9,5.3,3.8,8.5,4.6,6.2,3.0,over=0.4)
    s.walls(-24.9,5.2,-11.0,-6.2,0,4.6)                 # S wing half-hip
    s.roof_hip(-24.9,5.2,-11.0,-6.2,4.6,6.2,3.0,over=0.4)
    s.walls(5.3,14.3,-2.0,4.5,0,4.8)                    # 1946 E addition
    s.roof_hip(5.3,14.3,-2.0,4.5,4.8,7.0,2.4,over=0.4)  # clipped gable approx.
    s.walls(-26.3,-24.9,-2.6,0.2,0,5.2)                 # recessed W entry block
    s.box(-26.5,-24.7,-2.8,0.4,5.2,5.55,mat="trim")

def identity(s):
    s.win(((-26.3,-2.6),(-26.3,0.2)),0.5,1.9,0.2,3.2,"door") # double entry doors
    s.win(((-24.9,-6.2),(-24.9,3.8)),0.62,2.2,3.5,5.5,"disc") # sunburst fanlight, enlarged
    s.win(((-24.9,-6.2),(-24.9,3.8)),0.62,1.5,5.5,7.6)       # sash above entry
    for v in (-4.6,2.2):
        s.win(((-24.9,-6.2),(-24.9,3.8)),(v+6.2)/10.0,0.8,5.5,7.2,"arch") # bullet windows
    for v in (-8.6,6.2):                                # wing front windows
        s.win(((-24.9,-11.0),(-24.9,8.5)),(v+11.0)/19.5,1.3,1.8,3.9)
    for _i in range(13):                                # thirteen 4-light windows each N/S
        u=-23.0+2.2*_i
        s.win(((-24.9,8.5),(5.3,8.5)),(u+24.9)/30.2,0.95,1.9,4.0)
        s.win(((5.2,-11.0),(-24.9,-11.0)),(5.2-u)/30.1,0.95,1.9,4.0)
    s.win(((14.3,-2.0),(14.3,4.5)),0.5,3.4,0.2,3.6,"door")   # overhead engine door E
    for u in (8,11.5):                                  # addition jail barred windows N
        s.win(((5.3,4.5),(14.3,4.5)),(u-5.3)/9.0,1.0,2.0,3.8)
    s.win(((5.3,4.5),(14.3,4.5)),0.5,1.1,0.2,2.8,"door")

def finish(s):
    s.walls(-26.3,-23.7,-2.5,0.1,7.4,10.6)              # wooden bell tower, enlarged
    for seg,t in [(((-26.3,-2.5),(-26.3,0.1)),0.5),(((-23.7,0.1),(-23.7,-2.5)),0.5),
                  (((-26.3,0.1),(-23.7,0.1)),0.5),(((-23.7,-2.5),(-26.3,-2.5)),0.5)]:
        s.win(seg,t,1.45,8.1,10.25,"arch")              # rounded arch openings, 4 sides
    s.box(-26.5,-23.5,-2.7,0.3,10.6,10.9,mat="trim")     # tower cornice
    s.pyramid(-25.0,-1.2,1.55,1.55,10.9,12.6,mat="roof")
    s.column(-25.0,-1.2,12.6,13.4,r=0.05,mat="accent")
    s.box(-25.08,-24.82,-4.2,1.8,7.75,8.5,mat="trim")    # ZEELAND HALL 1936 board (no text)
    s.chimney(2.0,0.0,8.2,10.2,0.7,mat="wall")
    s.steps(((-26.3,-2.6),(-26.3,0.2)),0.5,w=2.8,top=0.3,n=2)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One story central eave 6.8m/gable 9.4m/bell tower 11.8m from Text-PDF photos; Overture height 6.21m. Photos PDF not digitized.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
