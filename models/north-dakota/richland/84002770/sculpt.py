#!/usr/bin/env python3
"""Red River Valley University, N. 6th St., Wahpeton.
Evidence: Red River Valley University / Old Main, N 6th St, Wahpeton. Section 7 + Photos 1-3: 3.5-story red brick on battered quarry-faced sandstone basement, H-plan cross-gable roofs, five-story square bell tower centred on south facade with pyramidal hipped roof and main entry, rear hip apsidal projection, west circular stair tower conical roof, east octagonal tower, arched windows. Footprint named Old Main point-in, H-plan outline matches.
Match: certain: point-in, Overture name Old Main, score 90. GERS ae7014ba-30d7-447a-b6dd-eb8d75edb1af v1, score 90.0, 0.0m from NRHP point, 706.2m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-96.6081573, 46.27405437272727), never the NRHP point. Frame u at 0deg from east, v 90deg CCW.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4; separate judge follows). Sculptor pass only, no self-judging."""
import math, sys
from pathlib import Path
REF='84002770'; NAME='Red River Valley University'; GERS='ae7014ba-30d7-447a-b6dd-eb8d75edb1af'
ANG=0; EAVE=13.5; TOTAL=24.0
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.2, 0.26, 0.34, 1]; TEXTURE='brick'
ANCHOR=(-96.6081573,46.27405437272727)
FOOTPRINTS=[
 {"gersId": 'ae7014ba-30d7-447a-b6dd-eb8d75edb1af', "version": 1, "outline": [[-96.6083836, 46.2741557], [-96.6083843, 46.2740787], [-96.6084054, 46.2740788], [-96.6084057, 46.2740391], [-96.6083846, 46.2740391], [-96.6083851, 46.2739748], [-96.6082431, 46.2739742], [-96.6082433, 46.2739532], [-96.6081373, 46.2739528], [-96.6081371, 46.2739738], [-96.607996, 46.2739733], [-96.6079958, 46.2740004], [-96.6079212, 46.2740001], [-96.607921, 46.2740236], [-96.6078869, 46.2740235], [-96.6078865, 46.2740668], [-96.6079952, 46.2740672], [-96.6079945, 46.2741541], [-96.6081356, 46.2741547], [-96.6081354, 46.2741784], [-96.6082414, 46.2741788], [-96.6082416, 46.2741551], [-96.6083836, 46.2741557]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000170000000e5bc4c1ef2658c089c1b2881723474097f9b3c4ef2658c0dd83c602152347406ded331df02658c072439d0315234740cd0c761ef02658c0a32996b613234740f618f6c5ef2658c0a32996b613234740ebf70ec8ef2658c0cdf6329b1123474021a17774ed2658c050792a9611234740b6604e75ed2658c0395101e61023474093beb5b8eb2658c0e652a6e210234740fefedeb7eb2658c0fd7acf921123474053060e68e92658c015bd9d8e11234740be463767e92658c0a38bf27112234740e322522ee82658c0e54c6e6f122347404e637b2de82658c0852a903413234740adca749ee72658c0f06ab93313234740844bc79ce72658c0ae75f39e142347400008b364e92658c001744ea2142347407769c361e92658c03bc8467b17234740226294b1eb2658c0b8454f80172347408da2bdb0eb2658c082a21e4718234740b044566ded2658c0d6a0794a1823474045042d6eed2658c00c44aa83172347400e5bc4c1ef2658c089c1b28817234740',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)
def row(s,seg,ts,w,h0,h1,kind="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,kind)
def massing(s):
    s.walls(-17.5,12.5,-9,11,0,13.5)
    s.roof_gable(-17.5,12.5,-9,11,13.5,17.0,axis="u",over=0.35)
    s.walls(-17.5,-6,-11,13.8,0,14.2)
    s.roof_gable(-17.5,-6,-11,13.8,14.2,17.8,axis="v",over=0.35)
    s.walls(1.5,12.5,-11,11,0,14.2)
    s.roof_gable(1.5,12.5,-11,11,14.2,17.8,axis="v",over=0.35)
    s.walls(-6.5,1.5,-12.5,-9,0,19)
    s.pyramid(-2.5,-10.75,4.6,2.4,19,24)
    s.cyl(-18.3,0,2.0,0,15.5,mat="wall",seg=12)
    s.cone(-18.3,0,2.4,15.5,19.5,mat="roof",seg=12)
    s.cyl(17,0,2.6,0,12.5,mat="wall",seg=8)
    s.cone(17,0,3.0,12.5,16.0,mat="roof",seg=8)

def identity(s):
    for seg in [((-17.5,-11),(-6,-11)),((1.5,-11),(12.5,-11))]:
        row(s,seg,[0.22,0.5,0.78],1.5,2.0,5.2,"arch")
        row(s,seg,[0.22,0.5,0.78],1.5,6.2,9.4,"arch")
        row(s,seg,[0.22,0.5,0.78],1.4,10.4,13.2,"arch")
    s.win(((-6.5,-12.5),(1.5,-12.5)),0.5,2.4,0.4,4.6,"arch")
    row(s,((-6.5,-12.5),(1.5,-12.5)),[0.25,0.5,0.75],1.3,7.0,10.5,"arch")
    row(s,((-6.5,-12.5),(1.5,-12.5)),[0.25,0.5,0.75],1.3,13.5,17.5,"arch")
    for seg in [((12.5,11),(-17.5,11)),((12.5,-9),(12.5,11))]:
        row(s,seg,[0.2,0.4,0.6,0.8],1.5,6.2,9.4,"arch")
        row(s,seg,[0.2,0.4,0.6,0.8],1.5,2.0,5.2,"arch")

def finish(s):
    s.band(-17.5,12.5,-11,11,13.1,13.55,mat="trim",off=0.12)
    s.band(-6.5,1.5,-12.5,-9,18.55,19.05,mat="trim",off=0.12)
    s.box(-3.1,-1.9,-13.0,-12.4,20.5,22.5,mat="trim")
    s.steps(((-6.5,-12.5),(1.5,-12.5)),0.5,w=3.2,top=0.6,n=3)
    s.chimney(-12,8,16.5,19.5,0.9,mat="wall")
    s.chimney(7,8,16.5,19.5,0.9,mat="wall")

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 13.5m 3.5 stories, cross-gable ridge 17m, bell tower 24m from Photos.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
