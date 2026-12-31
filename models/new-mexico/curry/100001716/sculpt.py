#!/usr/bin/env python3
"""Lincoln Jackson School (100001716), 206 Alphon St., Clovis.
Evidence read/viewed: NPS nomination Section 7 and photos. Sprawling one-story International Style L-shaped school: 1952 gymnasium, 1954 classroom building and 1956/1961/1962/1965 additions, flat roofs, brick/stucco, ribbon windows, muralled entrance and taller gym block.
Nomination availability: Photos PDF not digitized; photos embedded in Text PDF and viewed there.
MATCH: Reassignment: rejected nearest 128.5 m2 small building as too small/temporary-classroom scale; chosen 2431.8 m2 sprawling school complex 15.4 m away.
Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at 0 degrees from east; explicit masses/openings below.
No procedural generator; individual hand specification from evidence above."""
import math, sys
from pathlib import Path
REF='100001716'; NAME='Lincoln Jackson School'; GERS='82c33227-f312-4a13-81ea-36c9bd3edbb3'
ANG=0; EAVE=4.2; TOTAL=8.6
WALL=[0.76, 0.64, 0.5, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.15, 0.35, 0.55, 1]; TEXTURE='brick'
ANCHOR=(-103.22587662999999,34.400285185)
FOOTPRINTS=[{'gersId': '82c33227-f312-4a13-81ea-36c9bd3edbb3', 'version': 3, 'outline': [[-103.2256089, 34.4004152], [-103.2256465, 34.4004148], [-103.2256486, 34.4005409], [-103.2259784, 34.4005372], [-103.2259791, 34.4005793], [-103.2265181, 34.4005732], [-103.2265141, 34.4003298], [-103.2263613, 34.4003315], [-103.2263623, 34.4003935], [-103.2258635, 34.4003991], [-103.2258606, 34.4002221], [-103.2258069, 34.4002227], [-103.2258028, 34.3999726], [-103.2257599, 34.3999731], [-103.2257609, 34.4000329], [-103.2256402, 34.4000342], [-103.2256418, 34.4001294], [-103.2255855, 34.40013], [-103.2255872, 34.4002362], [-103.225606, 34.400236], [-103.2256089, 34.4004152]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000015000000f0cb4f6070ce59c0206926ce403341403d7d04fe70ce59c0cd6acbca40334140d858d30671ce59c0ef1a99ec443341408e661b6e76ce59c06c6a8fcd4433414017050b7176ce59c02f7ab82e46334140efdcc5457fce59c0b8d38cfb453341404ee5fe347fce59c09f4ec3013e3341401f251bb47cce59c0810706103e33414008e34cb87cce59c0f7031e18403341400c772e8c74ce59c086ec1747403341401e9d048074ce59c077514f7a3a33414083adc89e73ce59c0f4ce577f3a3341401856968d73ce59c0e6255a4d32334140e3cfa6d972ce59c0cee38b5132334140cb8dd8dd72ce59c07a692f47343341406dea97e370ce59c0092417523433414014e74dea70ce59c08495af7037334140ea3c2afe6fce59c00113b875373341405c994b0570ce59c071d696f03a33414002f2255470ce59c04757e9ee3a334140f0cb4f6070ce59c0206926ce40334140',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-58,-12,5,32,0,4.2)
    s.box(-57.88,-12.12,5.12,31.88,3.98,4.2,mat='roof')
    s.band(-58,-12,5,32,3.8200000000000003,4.2,mat='trim',off=0.05)
    s.walls(-44,4,-7,13,0,4.2)
    s.box(-43.88,3.88,-6.88,12.88,3.98,4.2,mat='roof')
    s.band(-44,4,-7,13,3.8200000000000003,4.2,mat='trim',off=0.05)
    s.walls(2,25,-17,14,0,4.2)
    s.box(2.12,24.88,-16.88,13.88,3.98,4.2,mat='roof')
    s.band(2,25,-17,14,3.8200000000000003,4.2,mat='trim',off=0.05)
    s.walls(7,27,-35,-17,0,8.6)
    s.box(7.12,26.88,-34.88,-17.12,8.379999999999999,8.6,mat='roof')
    s.band(7,27,-35,-17,8.219999999999999,8.6,mat='trim',off=0.05)
def openings(s):
    for t in (0.08, 0.1733, 0.2667, 0.36, 0.4533, 0.5467, 0.64, 0.7333, 0.8267, 0.92): s.win(((-44, -7), (4, -7)),t,2.2,1.2,3.3,'rect')
    for t in (0.62,): s.win(((-44, -7), (4, -7)),t,2.4,0,3.2,'door')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(((7, -35), (27, -35)),t,1.6,5.2,7.6,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(((27, -35), (27, -17)),t,1.6,5.2,7.6,'rect')
    for t in (0.08, 0.2, 0.32, 0.44, 0.56, 0.68, 0.8, 0.92): s.win(((-58, 5), (-12, 5)),t,2.0,1.2,3.3,'rect')
def refinement(s):
    s.box(-18,-8,-9.2,-7,3.35,3.65,mat='trim')  # entrance canopy
    s.box(-24,-18,-7.18,-7.05,.7,3.3,mat='accent')  # mural panel
    s.box(-8,-2,-7.18,-7.05,.7,3.3,mat='accent')
    s.column(-13,-13,0,9.5,0.05,mat='trim')  # flagpole
    # stage-5: segmented flat caps/parapets, ribbon windows, muralled entrance, gym hierarchy
    for (u0,u1,v0,v1,h) in ((-58,-12,5,32,4.2),(-44,4,-7,13,4.2),(2,25,-17,14,4.2),(7,27,-35,-17,8.6)):
        n=max(2,int((u1-u0)//9))
        for i in range(n): s.box(u0+i*(u1-u0)/n,u0+(i+1)*(u1-u0)/n-0.08,v0,v1,h,h+0.16,mat='roof')
        s.band(u0,u1,v0,v1,h,h+0.5,mat='wall',off=0.03)
    s.box(-43.5,3.5,-7.18,-7.04,1.25,3.25,mat='accent')  # classroom ribbon window band
    for u in range(-42,4,4): s.box(u-0.09,u+0.09,-7.26,-7.18,1.25,3.25,mat='trim')
    s.box(-57.5,-12.5,4.82,4.96,1.25,3.25,mat='accent')
    for u in range(-56,-12,5): s.box(u-0.09,u+0.09,4.74,4.82,1.25,3.25,mat='trim')
    s.box(7.5,26.5,-35.18,-35.04,5.0,7.9,mat='accent')  # gym clerestory ribbon
    for u in range(9,27,3): s.box(u-0.09,u+0.09,-35.26,-35.18,5.0,7.9,mat='trim')
    s.box(7.5,26.5,-35.18,-35.04,0.8,3.4,mat='accent')  # gym ground ribbon
    for u,h in ((-21,2.6),(-19.5,1.6),(-5,1.6),(-3.5,2.6)):  # mural geometry flanking entrance
        s.box(u-0.55,u+0.55,-7.34,-7.20,0.75,h,mat='trim')
    for u in (-17,-13,-9): s.column(u,-8.6,0,3.35,0.11,mat='trim')  # entrance canopy posts
    s.box(-14.6,-11.4,-7.20,-7.06,0,3.2,mat='accent')  # entrance doors
    # stage-6: gym hierarchy + muralled entrance; ribbons on all classroom wings
    s.band(7,27,-35,-17,8.55,9.25,mat='trim',off=0.14)  # gym parapet cap
    for v in (-35.3,):
        s.box(8,26,v,v+0.18,4.9,8.0,mat='accent')
        for u in range(10,27,2): s.box(u-0.09,u+0.09,v-0.1,v,4.9,8.0,mat='trim')
        s.box(8,26,v-0.1,v,6.35,6.55,mat='trim')
    s.box(26.95,27.18,-34,-18,4.9,8.0,mat='accent')  # gym east clerestory
    for v in range(-32,-17,3): s.box(27.18,27.3,v-0.09,v+0.09,4.9,8.0,mat='trim')
    s.box(14.5,19.5,-35.32,-35.14,0,3.6,mat='accent')  # gym doors
    for u0,u1,v in ((-57.5,-12.5,4.82),(-43.5,3.5,-7.18),(3,24,13.82)):
        s.box(u0,u1,v,v+0.16,1.2,3.3,mat='accent')
        for u in range(int(u0)+2,int(u1)-1,4): s.box(u-0.09,u+0.09,v-0.09,v,1.2,3.3,mat='trim')
    s.box(-24.5,-17.5,-7.42,-7.2,0.4,3.7,mat='trim'); s.box(-6.5,0.5,-7.42,-7.2,0.4,3.7,mat='trim')
    for u in (-22.5,-19.5,-4.5,-1.5):  # mural figures, full height
        s.box(u-0.8,u+0.8,-7.56,-7.42,0.7,3.3,mat='accent')
        s.box(u-0.3,u+0.3,-7.66,-7.56,1.7,2.9,mat='trim')
    s.box(-18.5,-7.5,-9.6,-7,3.45,3.8,mat='trim')  # entrance canopy, enlarged
    for u in (-17.5,-13,-8.5): s.column(u,-9.2,0,3.45,0.16,mat='trim')
    s.box(-15.2,-10.8,-7.3,-7.12,0,3.4,mat='accent')
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 4.2m/total 8.6m from nomination form, documented dimensions where given, and photo proportion; Overture height not relied on.",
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
