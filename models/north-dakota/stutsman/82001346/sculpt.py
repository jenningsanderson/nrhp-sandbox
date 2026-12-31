#!/usr/bin/env python3
"""St. James Catholic Church, 622 1st Ave., S., Jamestown.
Evidence: St. James Catholic Church (1914), 622 First Ave S, Jamestown. Section 7: Gothic Revival, dark pressed Hebron brick, Indiana limestone quoins/arches/coping/buttress caps, rectangular plan crossed by transept, five-sided apse, twin square towers flanking east entry with 3-step buttresses, double first-story windows, single loft, double louvered belfry, mini-steeples, octagonal spires with gold crosses, 125ft spires, 55x145ft, 32ft granite stair, triple entry, five-panel stained glass + Virgin niche, rood spire at crossing. Footprint named Basilica of St. James, E-W long; adjacent N-S footprint south is school, excluded.
Match: assumptive nearest 6.4m (score 33.6<34); Overture name Basilica of St. James + 145ft length converge. GERS e9646666-beca-4252-a8d9-5f734a4adbee v1, score 33.6, 6.4m from NRHP point, 667.4m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-98.7088609125, 46.90279815), never the NRHP point. Frame u at 0deg from east, v 90deg CCW.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4; separate judge follows). Sculptor pass only, no self-judging."""
import math, sys
from pathlib import Path
REF='82001346'; NAME='St. James Catholic Church'; GERS='e9646666-beca-4252-a8d9-5f734a4adbee'
ANG=0; EAVE=12.0; TOTAL=38.0
WALL=[0.4, 0.28, 0.24, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.2, 0.26, 0.34, 1]; TEXTURE='brick'
ANCHOR=(-98.7088609125,46.90279815)
FOOTPRINTS=[
 {"gersId": 'e9646666-beca-4252-a8d9-5f734a4adbee', "version": 1, "outline": [[-98.7090382, 46.902756], [-98.7090364, 46.902702], [-98.7088683, 46.9027047], [-98.708749, 46.9027066], [-98.7087495, 46.902721], [-98.7085195, 46.9027247], [-98.7085245, 46.902871], [-98.7087545, 46.9028673], [-98.7087549, 46.9028786], [-98.7088743, 46.9028767], [-98.7088738, 46.9028642], [-98.7089516, 46.9028629], [-98.7089506, 46.9028327], [-98.7090193, 46.9028316], [-98.7090557, 46.9028024], [-98.7090545, 46.902768], [-98.7090382, 46.902756]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000110000005727c2e160ad58c0462234828d7347401c6b35da60ad58c0530438bd8b734740f46a25195ead58c00639ded38b734740a704c4245cad58c01271cee38b7347409be3dc265cad58c0ca349a5c8c73474002452c6258ad58c04de5a37b8c7347408bfa247758ad58c0dfc0e446917347402499d53b5cad58c05c10db27917347404e18833d5cad58c00fa1a5869173474065de4f325ead58c00369b5769173474071ff36305ead58c057ddd90d917347409a1c88765fad58c0c822f20291734740b15e56725fad58c033219c0590734740e66e7c9260ad58c0cee561fc8f734740b6a2282b61ad58c00a606f078f7347403925202661ad58c00bf0dde68d7347405727c2e160ad58c0462234828d734740',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)
def row(s,seg,ts,w,h0,h1,kind="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,kind)
def massing(s):
    s.walls(-8,22,-7,7,0,12)
    s.roof_gable(-8,22,-7,7,12,17,axis="u",over=0.35)
    s.walls(2,10,-10.5,10.5,0,12)
    s.roof_gable(2,10,-10.5,10.5,12,16.5,axis="v",over=0.35)
    s.prism([(-8,-5),(-13,-3),(-14.5,0),(-13,3),(-8,5)],0,11,mat="wall",cap="roof")
    s.walls(20,26,-9,-3,0,26)
    s.walls(20,26,3,9,0,26)
    s.cone(23,-6,3.4,26,37,mat="roof",seg=8)
    s.cone(23,6,3.4,26,37,mat="roof",seg=8)
    s.walls(20,26,-3,3,0,15)
    s.roof_gable(20,26,-3,3,15,18.5,axis="u",over=0.3)

def identity(s):
    row(s,((-8,-7),(22,-7)),[0.18,0.38,0.72,0.88],1.7,3.0,9.5,"gothic")
    row(s,((22,7),(-8,7)),[0.12,0.28,0.62,0.82],1.7,3.0,9.5,"gothic")
    s.win(((2,-10.5),(10,-10.5)),0.5,2.6,3.0,10.5,"gothic")
    s.win(((10,10.5),(2,10.5)),0.5,2.6,3.0,10.5,"gothic")
    for seg in [((26,-9),(26,-3)),((26,3),(26,9))]:
        s.win(seg,0.5,1.5,4,8,"gothic"); s.win(seg,0.5,1.2,11,15,"gothic"); s.win(seg,0.5,1.6,19,24,"arch")
    s.win(((26,-3),(26,3)),0.5,2.8,0.4,4.2,"door")
    s.win(((26,-3),(26,3)),0.5,2.6,7.5,13.5,"gothic")
    s.win(((-14.5,0),(-13,3)),0.5,1.5,3,9,"gothic")

def finish(s):
    for u in (-4,0,14,18):
        s.box(u-0.4,u+0.4,-7.6,-6.9,0,9,mat="wall"); s.box(u-0.4,u+0.4,6.9,7.6,0,9,mat="wall")
    s.band(20,26,-9,-3,25.4,26.1,mat="trim",off=0.12)
    s.band(20,26,3,9,25.4,26.1,mat="trim",off=0.12)
    for cu,cv in [(20.6,-8.4),(25.4,-8.4),(20.6,-3.6),(25.4,-3.6),(20.6,3.6),(25.4,3.6),(20.6,8.4),(25.4,8.4)]:
        s.cone(cu,cv,0.55,26,29,mat="roof",seg=8)
    s.cone(23,-6,0.18,37,38,mat="trim",seg=6); s.cone(23,6,0.18,37,38,mat="trim",seg=6)
    s.cone(6,0,1.1,16.5,20.5,mat="roof",seg=8)
    s.steps(((26,-3),(26,3)),0.5,w=5.0,top=0.6,n=4)
    s.box(25.8,26.15,-0.5,0.5,13.8,15.2,mat="trim")

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Nave eave 12m, ridge 17m, spires 38m = nomination 125ft.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
