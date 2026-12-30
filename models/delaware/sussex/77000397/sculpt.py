#!/usr/bin/env python3
"""Peter Marsh House (10 Dodd's Lane, Rehoboth Beach/Henlopen Acres).
Evidence: NPS Text Section 7 (p.3) + Photos pp.1-12 viewed (facade from west
p.1; rest interiors). 'two-bay, two-story-and-attic, eighteenth-century main
section' with story-and-a-half kitchen wing, one-story addition south of wing,
20c two-bay two-story wing and garage north of main; entire building cypress
shingles, pitched shingled roof, box cornice; original house interior end
chimneys, original 6/6 windows main + 18c wing; main entrance simple doorway
in west corner of 18c kitchen wing; 20c screened porch east of kitchen,
enclosed dining porch east of chamber; faces Dodd's Lane.
MATCH: chosen top 727dfdf5 score 37.4 dist 2.6m area 270.3m2, next candidate
13.9/26.1m - identity ASSUMPTIVE (no name/address in Overture) but margin and
long N-S plan (north wing/garage, main, south kitchen) fit Section 7.
Frame u=23deg (ENE, east/back), v=113deg NNW along west facade, north wing v+.
Anchor=ring vertex-mean. No Mapillary."""
import math, sys
from pathlib import Path
REF="77000397"; NAME="Marsh, Peter, House"; GERS="727dfdf5-55c5-4300-9367-fa9d6196f43d"
ANG=23; EAVE=5.4; TOTAL=8.2
WALL=[0.48, 0.38, 0.28, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="shingle"
ANCHOR=(-75.085805065, 38.725031205)
FOOTPRINTS=[
 {'gersId': '727dfdf5-55c5-4300-9367-fa9d6196f43d', 'version': 4, 'outline': [[-75.0857677, 38.7249765], [-75.0857569, 38.7249801], [-75.085728, 38.7250173], [-75.0857579, 38.7250721], [-75.0857445, 38.7250894], [-75.0857593, 38.7250964], [-75.0858207, 38.7252089], [-75.0859166, 38.725177], [-75.0858803, 38.7251598], [-75.0858847, 38.7251541], [-75.0858459, 38.7250832], [-75.0858789, 38.7250406], [-75.0858568, 38.725], [-75.0858646, 38.7249899], [-75.0858287, 38.7249241], [-75.0857804, 38.7249013], [-75.0857519, 38.7249381], [-75.0857319, 38.7249286], [-75.085745, 38.7249526], [-75.0858006, 38.7249341], [-75.0857677, 38.7249765]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001500000067a3ce377dc552c02cefaa07cc5c4340023a820a7dc552c01be0dd25cc5c43407f164b917cc552c06144ec5dcd5c4340eaf7b30e7dc552c0fb5e9e29cf5c4340f6d37fd67cc552c090d6bdbacf5c4340fc3493147dc552c0423976f5cf5c434078f41a167ec552c052222ea5d35c4340bfcb56a87fc552c0dc679599d25c4340b9f715107fc552c0dcaf4c09d25c4340836e8a227fc552c0b8077cd9d15c4340b93fcd7f7ec552c08470bb86cf5c4340a7ba360a7fc552c0d8a26021ce5c4340e90885ad7ec552c0cdcccccccc5c434095383cce7ec552c014371378cc5c4340b9e3a8377ec552c087ca1a50ca5c4340d228136d7dc552c0f829d890c95c4340798489f57cc552c0ec8f8bc5ca5c434055aea6a17cc552c0b077da75ca5c4340eab298d87cc552c039132e3fcb5c43408abeccc17dc552c0aaa0fda3ca5c434067a3ce377dc552c02cefaa07cc5c4340",-75.085805065,38.725031205)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    s.walls(-5.3,5.4,-3.8,4.8,0,5.4); s.roof_gable(-5.3,5.4,-3.8,4.8,5.4,8.2,axis="v",over=0.35)  # 2-bay 2-storey+attic main
    s.walls(-6.3,0.8,-10.5,-3.8,0,3.4); s.roof_gable(-6.3,0.8,-10.5,-3.8,3.4,6.1,axis="v",over=0.32)  # 1.5-storey kitchen wing south
    s.walls(-6.3,0.2,-13.8,-10.5,0,2.8); s.roof_gable(-6.3,0.2,-13.8,-10.5,2.8,5.0,axis="v",over=0.3)  # one-storey addition south of wing
    s.walls(-1.0,6.3,4.8,12.5,0,5.2); s.roof_gable(-1.0,6.3,4.8,12.5,5.2,7.8,axis="v",over=0.35)  # 20c 2-bay 2-storey wing north
    s.walls(-1.0,6.3,12.5,18.5,0,3.2); s.roof_gable(-1.0,6.3,12.5,18.5,3.2,5.6,axis="v",over=0.32)  # garage north
    # Stage 5: both east porches enclosed (Section 7), not slab+posts.
    s.box(0.8,5.4,-6.2,-1.0,2.7,2.9,mat='roof'); s.box(0.8,5.4,-6.2,-1.0,0,0.25,mat='trim')  # screened porch east of kitchen
    s.seg((5.4,-6.2),(5.4,-3.9),0.25,2.7,mat='accent'); s.seg((5.4,-2.9),(5.4,-1.0),0.25,2.7,mat='roof')  # screen, door gap
    s.seg((5.4,-6.2),(0.8,-6.2),0.25,2.7,mat='roof'); s.seg((0.8,-1.0),(5.4,-1.0),0.25,2.7,mat='roof')
    for v in (-6.2,-5.05,-3.9,-2.9,-1.95,-1.0): s.column(5.4,v,0.25,2.7,0.06)
    s.walls(5.4,6.7,0.2,4.4,0,2.75); s.box(5.3,6.85,0.05,4.55,2.75,2.95,mat='roof')  # enclosed dining porch east of chamber
    s.chimney(0,-3.0,6.4,9.0,0.85,mat='wall'); s.chimney(0,4.0,6.4,9.0,0.85,mat='wall'); s.chimney(-2.7,-9.6,5.0,7.2,0.8,mat='wall')  # interior end chimneys
    W(((-5.3,-3.8),(-5.3,4.8)),[0.28,0.72],0.95,0.95,2.6); W(((-5.3,-3.8),(-5.3,4.8)),[0.28,0.72],0.9,3.7,5.1)  # 2-bay main west facade 6/6
    W(((-6.3,-3.8),(-6.3,-10.5)),[0.12],1.0,0.15,2.4,'door')  # entrance west corner of kitchen wing
    W(((-6.3,-3.8),(-6.3,-10.5)),[0.45,0.78],0.9,0.95,2.5)
    W(((-6.3,-10.5),(-6.3,-13.8)),[0.5],0.9,0.95,2.4)
    W(((-1.0,4.8),(-1.0,12.5)),[0.3,0.7],0.95,0.95,2.6); W(((-1.0,4.8),(-1.0,12.5)),[0.3,0.7],0.9,3.6,5.0)  # 20c north wing 2-bay west
    W(((-1.0,12.5),(-1.0,18.5)),[0.5],2.6,0.1,2.5,'door')  # garage door west
    W(((5.4,4.8),(5.4,-3.8)),[0.3,0.7],0.9,1.0,2.6); W(((5.4,4.8),(5.4,-3.8)),[0.3,0.7],0.85,3.7,5.0)  # regular 2-bay east main, both floors
    W(((-5.3,4.8),(5.4,4.8)),[0.5],0.85,3.8,5.1); W(((0.8,-10.5),(0.8,-3.8)),[0.3,0.7],0.9,1.0,2.5)
    W(((6.7,0.2),(6.7,4.4)),[0.3,0.7],0.85,0.95,2.4); W(((5.4,4.4),(6.7,4.4)),[0.5],0.8,0.95,2.4); W(((6.7,0.2),(5.4,0.2)),[0.5],0.8,0.95,2.4)  # dining-porch glazing
    W(((6.3,4.8),(6.3,12.5)),[0.3,0.7],0.9,0.95,2.6); W(((6.3,4.8),(6.3,12.5)),[0.3,0.7],0.85,3.6,5.0)  # north wing east 2-bay
    W(((6.3,12.5),(6.3,18.5)),[0.3,0.7],0.85,1.1,2.3); W(((-1.0,18.5),(6.3,18.5)),[0.3,0.7],0.85,1.1,2.3)  # garage east/north
    W(((-1.0,12.5),(-1.0,18.5)),[0.14,0.86],0.8,1.2,2.3)  # garage west, flanking door
    W(((0.2,-13.8),(0.2,-10.5)),[0.5],0.85,0.95,2.4); W(((-6.3,-13.8),(0.2,-13.8)),[0.35,0.7],0.85,0.95,2.4)  # south addition back/south
    s.band(-5.3,5.4,-3.8,4.8,5.12,5.4,mat='trim',off=0.09); s.band(-6.3,0.8,-10.5,-3.8,3.14,3.4,mat='trim',off=0.08)  # box cornices
    s.band(-5.3,5.4,-3.8,4.8,0,0.35,mat='trim',off=0.05); s.band(-1.0,6.3,4.8,12.5,4.94,5.2,mat='trim',off=0.08)
    s.band(-1.0,6.3,12.5,18.5,2.95,3.2,mat='trim',off=0.08)  # garage cornice
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 5.4/ridge 8.2m from two-storey-and-attic proportion Photo p.1; Overture height 5.56m approx eave, not total.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
