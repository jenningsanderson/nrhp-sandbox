#!/usr/bin/env python3
"""Our Lady of Sorrows Church (77000927), U.S. 85, Bernalillo.
Evidence read/viewed: NPS nomination Section 7 and photos. 1857 adobe cruciform church, 120x65 ft, brown stucco, east facade twin towers with steep pyramid/spire roofs and crosses, Gothic arched belfry windows, central gable/pediment, round window, double doors, tall narrow Gothic side windows, transept windows, 20 ft walls.
Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed.
MATCH: Score 39.3, 0.7 m; Overture name Santuario de San Lorenzo differs, but nomination dimensions match footprint, so treated as same/renamed church and flagged.
Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at 159 degrees from east; explicit masses/openings below.
No procedural generator; individual hand specification from evidence above."""
import math, sys
from pathlib import Path
REF='77000927'; NAME='Our Lady of Sorrows Church'; GERS='2867319f-0486-4730-bc75-27a3fc8f1040'
ANG=159; EAVE=6.1; TOTAL=18.4
WALL=[0.64, 0.52, 0.42, 1]; ROOF=[0.42, 0.3, 0.24, 1]; ACCENT=[0.3, 0.24, 0.2, 1]; TEXTURE='stucco'
ANCHOR=(-106.54732737500001,35.31529638)
FOOTPRINTS=[{'gersId': '2867319f-0486-4730-bc75-27a3fc8f1040', 'version': 2, 'outline': [[-106.547378, 35.3153583], [-106.5473591, 35.3153972], [-106.5474574, 35.315429], [-106.5474812, 35.3153801], [-106.5475321, 35.3153965], [-106.5475615, 35.315336], [-106.5475113, 35.3153197], [-106.5475359, 35.3152691], [-106.5474377, 35.3152373], [-106.547416, 35.3152819], [-106.5472301, 35.3152218], [-106.5472378, 35.315206], [-106.5471991, 35.3151934], [-106.5471853, 35.3152217], [-106.5471914, 35.3152236], [-106.547166, 35.3152759], [-106.547156, 35.3152727], [-106.547143, 35.3152992], [-106.5471807, 35.3153114], [-106.5471879, 35.3152968], [-106.547378, 35.3153583]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000150000003123bc3d08a35ac0d68228a95da84140c06a76ee07a35ac0ff9f79ef5ea84140013dc38a09a35ac0e19a3bfa5fa84140304b96ee09a35ac094a707605ea84140a7c013c40aa35ac0ed629ae95ea841401ec3633f0ba35ac030a017ee5ca8414030ecd56c0aa35ac06ca45b655ca84140b3f803d40aa35ac03df8e4bc5aa841403d86223809a35ac05bfd22b259a84140a8531edd08a35ac0a8c244285ba84140c1b865d105a35ac03efe1c3059a84140a488b1f105a35ac062c092ab58a84140a4b95f4f05a35ac02075e04158a8414086167e1505a35ac0a93e462f59a84140c2e9132f05a35ac0b576363f59a84140ecde8ac404a35ac0c6dbeff55aa84140da73999a04a35ac02be917db5aa8414010cf126404a35ac03c3a64b95ba8414027e0320205a35ac02a87bb1f5ca8414015d1652005a35ac0484442a55ba841403123bc3d08a35ac0d68228a95da84140',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-15,18,-5,5,0,6.1)
    s.roof_gable(-15,18,-5,5,6.1,9.5,axis='u',over=0.32)
    s.walls(-15,-5,-9.5,9.5,0,6.1)
    s.roof_gable(-15,-5,-9.5,9.5,6.1,9.0,axis='v',over=0.32)
    s.walls(-21,-15,-9,-4,0,10.5)
    s.pyramid(-18.0,-6.5,2.65,2.3,10.5,17.4)
    s.walls(-21,-15,4,9,0,10.5)
    s.pyramid(-18.0,6.5,2.65,2.3,10.5,17.4)
    s.walls(18,21,-3,3,0,5.0)
    s.roof_hip(18,21,-3,3,5.0,6.2,1.26,over=0.32)
def openings(s):
    for t in (0.5,): s.win(((-15, -5), (-15, 5)),t,2.0,0,3.6,'door')
    for t in (0.5,): s.win(((-15, -5), (-15, 5)),t,1.9,4.95,6.85,'disc')
    for t in (0.5,): s.win(((-21, -9), (-21, -4)),t,1.2,6.8,9.6,'gothic')
    for t in (0.5,): s.win(((-21, 4), (-21, 9)),t,1.2,6.8,9.6,'gothic')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(((-5, 5), (18, 5)),t,1.15,1.4,5.2,'gothic')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(((-5, -5), (18, -5)),t,1.15,1.4,5.2,'gothic')
    for t in (0.5,): s.win(((-15, 9.5), (-5, 9.5)),t,1.4,1.6,5.4,'gothic')
    for t in (0.5,): s.win(((-15, -9.5), (-5, -9.5)),t,1.4,1.6,5.4,'gothic')
def refinement(s):
    s.box(-18.12,-17.88,-6.65,-6.35,17.2,18.4,mat='trim')  # tower cross
    s.box(-18.45,-17.55,-6.62,-6.38,17.85,18.05,mat='trim')
    s.box(-18.12,-17.88,6.35,6.65,17.2,18.4,mat='trim')
    s.box(-18.45,-17.55,6.38,6.62,17.85,18.05,mat='trim')
    s.box(-15.25,-14.9,-3.2,3.2,6.1,7.4,mat='wall')  # central pediment mass
    # stage-5: steep spires, central gable steps, Gothic belfry windows on tower sides, filled facade
    s.box(-15.0,-14.55,-4.2,4.2,0,6.1,mat='wall')  # close facade recess
    for w,h in ((3.4,7.4),(2.4,8.15),(1.3,8.9)): s.box(-15.35,-14.85,-w,w,h-0.75,h,mat='wall')  # central gable
    for v in (-6.5,6.5):
        s.win(((-21,v-2.5),(-21,v+2.5)),0.5,1.35,6.6,9.9,'gothic')
        s.box(-18.7,-17.3,v-2.72,v-2.52,6.6,9.9,mat='accent')
        s.box(-18.7,-17.3,v+2.52,v+2.72,6.6,9.9,mat='accent')
        s.band(-21,-15,v-2.5,v+2.5,10.18,10.58,mat='trim',off=0.08)  # tower cornice
    for t in (0.2,0.5,0.8):
        s.win(((-15,9.5),(-5,9.5)),t,1.25,1.6,5.4,'gothic')
        s.win(((-15,-9.5),(-5,-9.5)),t,1.25,1.6,5.4,'gothic')
    # stage-6: central gable/round window + belfry detail at scale
    for w,h in ((4.6,7.8),(3.4,8.8),(2.1,9.8),(1.0,10.6)):
        s.box(-15.7,-14.7,-w,w,h-1.0,h,mat='wall')
    s.win(((-15.7,-3),(-15.7,3)),0.5,2.9,5.6,8.5,'disc')  # large round window
    s.box(-15.85,-14.6,-0.18,0.18,10.6,11.9,mat='trim'); s.box(-15.85,-14.6,-0.65,0.65,11.25,11.55,mat='trim')
    for v in (-6.5,6.5):
        s.win(((-21,v-2.5),(-21,v+2.5)),0.5,1.9,6.3,10.1,'gothic')  # belfry, front
        s.box(-21.28,-21.05,v-1.25,v+1.25,6.1,6.45,mat='trim')
        s.band(-21.3,-14.7,v-2.8,v+2.8,10.35,10.9,mat='trim',off=0.1)  # tower cornice
        s.box(-20.4,-15.6,v-2.2,v+2.2,10.5,11.15,mat='wall')  # spire base plinth
    for u in (-2,4,10,16):
        s.box(u-0.45,u+0.45,4.9,5.5,0,6.1,mat='wall'); s.box(u-0.45,u+0.45,-5.5,-4.9,0,6.1,mat='wall')
    s.box(-15.55,-14.95,-1.35,1.35,0,4.1,mat='accent')  # main doors, enlarged
    s.steps(((-15,-3),(-15,3)),0.5,w=4.4,top=0.4,n=3)
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 6.1m/total 15.2m from nomination form, documented dimensions where given, and photo proportion; Overture height not relied on.",
 photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
    # stage-6: every material carries explicit evidence baseColorFactor, no texture
    import json; p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    _trim=[min(1.0,c+0.20) for c in WALL[:3]]+[1]  # pale stone/stucco trim from wall colour
    _cols={"wall":WALL,"roof":ROOF,"accent":ACCENT,"trim":_trim}
    for m in d["materials"]:
        m["pbrMetallicRoughness"]["baseColorFactor"]=_cols.get(m["name"],WALL)
        m["pbrMetallicRoughness"].pop("baseColorTexture",None)
    p.write_text(json.dumps(d,separators=(",",":")))
if __name__=="__main__":
    main()
