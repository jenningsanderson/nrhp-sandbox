#!/usr/bin/env python3
"""Great Northern Passenger Depot Rugby (1907 Tudor Revival), 201 W Dewey St.
Section 7 + Photos #1-2 viewed: rectangular 32x141ft E-W, concrete foundation,
stretcher brick, limestone sill course encircles, limestone gable copings;
1.5-story passenger terminal between two identical Tudoresque stepped gables
(east end + three-quarter west), transverse gable/dormer clerestory band midway,
overlapping Tudor gables N/S facades, grouped 6/1 sash + clerestory gable ends;
one-story baggage/freight west low-pitched hipped roof, express extreme west;
deep overhung roof soffit, wood surrounds, Rugby sign (board only), brick
platform extends both directions (not modelled).
Match: certain: nearest footprint 7.2m, class train_station, plan 47x14.8m vs nomination 141x32ft + platform, E-W along BN ROW; oversize platform edge noted. Chosen 399b4b79-ce12-48a5-8456-fa4a4eb0ffa1 v2 score 32.8 7.2m 626.6m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 2 deg from east.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate
(no stage-4; judge HELD). Stage-5 fix: brick colour + wall factor, true stepped Tudoresque gables with limestone copings at both passenger ends, transverse clerestory gable with S+N bands, grouped paired 6/1 sash, sill course/soffit, larger sign board."""
import sys
from pathlib import Path
REF="91001466"; NAME='Great Northern Passenger Depot'; GERS="399b4b79-ce12-48a5-8456-fa4a4eb0ffa1"
ANG=2; EAVE=5.4; TOTAL=10.4
WALL=[0.53, 0.33, 0.25, 1]; ROOF=[0.36, 0.33, 0.3, 1]; ACCENT=[0.78, 0.72, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-99.997661575,48.369701025)
FOOTPRINTS=[
 {"gersId": "399b4b79-ce12-48a5-8456-fa4a4eb0ffa1", "version": 2, "outline": [[-99.9979793, 48.3697548], [-99.9979735, 48.3696341], [-99.9973439, 48.3696472], [-99.9973496, 48.369768], [-99.9979793, 48.3697548]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000070e591e4deff58c0ffc41220542f484094313eccdeff58c0427e912b502f48405e57827bd4ff58c06c877599502f484070ab6a93d4ff58c0bd8dcd8e542f484070e591e4deff58c0ffc41220542f4840",-99.997661575,48.369701025)
T,_th=uv_transform(ANG)
def make():
    s=UVSculptor(PTS,T,_th)
    if ANG:
        def _box(u0,u1,v0,v1,h0,h1,mat="trim"):
            s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
        s.box=_box
    return s
def massing(s):
    s.walls(-7.0,21.5,-4.9,4.9,0,5.4)                   # passenger terminal E 2/3
    s.roof_gable(-7.0,21.5,-4.9,4.9,5.4,8.6,axis="u",over=0.85) # deep overhang roof
    s.walls(-21.5,-7.0,-4.9,4.9,0,4.8)                  # baggage/freight W 1/3
    s.roof_hip(-21.5,-7.0,-4.9,4.9,4.8,7.6,3.2,over=0.85)
    for _x in (20.65,-7.85):                            # identical Tudoresque stepped gables
        for _w,_h in ((5.3,6.6),(4.3,7.6),(3.1,8.6),(1.9,9.5),(0.9,10.2)):
            s.box(_x-0.85,_x+0.85,-_w,_w,0,_h,mat="wall")
            s.box(_x-0.95,_x+0.95,-_w-0.12,_w+0.12,_h,_h+0.22,mat="trim")  # limestone coping
    s.walls(3.0,9.0,-5.6,5.6,5.4,7.0,sides="NS")        # transverse clerestory gable walls
    s.roof_gable(3.0,9.0,-5.6,5.6,7.0,8.7,axis="v",over=0.4)

def identity(s):
    for u in (-4.6,-3.4,0.4,1.6,10.4,11.6,15.4,16.6):  # S grouped 6/1 sash, pairs
        s.win(((21.5,-4.9),(-21.5,-4.9)),(21.5-u)/43.0,0.95,1.5,4.3)
    for u in (-2,6,14):                                 # S doors
        s.win(((21.5,-4.9),(-21.5,-4.9)),(21.5-u)/43.0,1.2,0.2,3.2,"door")
    for u in (-18,-13,-4,4,12,18):                      # N trackside windows
        s.win(((-21.5,4.9),(21.5,4.9)),(u+21.5)/43.0,1.6,1.5,4.3)
    s.win(((-21.5,4.9),(21.5,4.9)),0.12,3.0,0.2,3.6,"door")  # baggage door N
    s.win(((21.5,-5.3),(21.5,5.3)),0.5,2.6,5.8,7.4)     # E gable clerestory band
    s.win(((21.5,-5.3),(21.5,5.3)),0.5,1.4,0.2,3.2,"door")
    s.win(((-21.5,4.9),(-21.5,-4.9)),0.5,2.2,1.6,4.0)   # W express end window
    for _seg in (((3.0,-5.6),(9.0,-5.6)),((9.0,5.6),(3.0,5.6))):  # clerestory bands S+N
        for _t in (0.22,0.5,0.78):
            s.win(_seg,_t,1.5,5.7,6.85)
    s.win(((21.5,-5.3),(21.5,5.3)),0.5,3.4,6.9,8.1)     # E gable clerestory band, widened
    s.win(((-7.0,5.3),(-7.0,-5.3)),0.5,3.4,6.9,8.1)     # W gable clerestory band

def finish(s):
    s.band(-21.5,21.5,-4.9,4.9,1.25,1.55,mat="trim",off=0.08) # limestone sill course
    s.box(10.0,15.5,-5.3,-4.95,4.5,5.2,mat="trim")      # Rugby sign board (no lettering)
    s.band(-21.5,21.5,-4.9,4.9,5.05,5.4,mat="trim",off=0.1)  # deep soffit/frieze line
    s.chimney(-2.0,0.0,7.6,9.8,0.8,mat="wall")
    s.band(-21.5,21.5,-4.9,4.9,0,0.7,mat="accent",off=0.05)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Passenger section 1.5 story eave 5.4m/Tudor gables 9.8m, baggage hip 7.6m from 1990 photos; Overture height 6.11m.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
