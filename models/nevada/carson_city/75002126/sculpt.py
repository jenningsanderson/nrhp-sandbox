#!/usr/bin/env python3
"""Nevada State Capitol (101 N. Carson St., Carson City).
Evidence: Nevada State Capitol (1871, ext. 1906 E, 1913 N/S). NPS Text Section 7 + Photos pp.1-3 viewed (west entrance). Two-story Grecian-cross plan 148x98 ft orig., native sandstone, rusticated quoins, classical portico with fluted Doric colonnade + pediment west, dominant entablature/cornice on corbels, roof balustrade, eight-sided windowed cupola 30 ft dia. and 120 ft above ground with dome + flagpole pinnacle, double-arched sash, light earthen-brown stone / antique-white trim.
MATCH: Top candidate, score 115, point-in-footprint, name-sim 1.00 'Nevada State Capitol'; margin 98. Accepted.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="75002126"; NAME="Nevada State Capitol"; GERS="00d333ca-e5c0-4c7f-b08e-e1af62df1ef0"
ANG=0; EAVE=12.0; TOTAL=36.6
WALL=[0.72, 0.6, 0.45, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.25, 0.22, 0.18, 1]; TEXTURE="ashlar"
ANCHOR=(-119.76614906666667,39.163903041666664)
FOOTPRINTS=[
 {'gersId': '00d333ca-e5c0-4c7f-b08e-e1af62df1ef0', 'version': 1, 'outline': [[-119.7660363, 39.1642232], [-119.7662574, 39.1642238], [-119.7662584, 39.1640128], [-119.7663091, 39.1640129], [-119.7663101, 39.1637963], [-119.7662671, 39.1637962], [-119.7662681, 39.163578], [-119.7660397, 39.1635774], [-119.7660387, 39.1638032], [-119.7659838, 39.1638031], [-119.7659829, 39.1640047], [-119.7660372, 39.1640049], [-119.7660363, 39.1642232]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000020031ebd06f15dc04b9f0c44059543405a547a5c0af15dc0c81c1549059543404212ac600af15dc00d10165ffe94434024c852350bf15dc0a2cfec5ffe9443400c8684390bf15dc058daf346f79443400ca029850af15dc0c31a1d46f7944340f55d5b890af15dc02c2cb81ff094434002bc60cb06f15dc0afaeaf1af09443401afe2ec706f15dc0757dd580f79443400391eae005f15dc0e1bdfe7ff7944340e53224dd05f15dc0f571231bfe9443403e61e4c006f15dc01ff1d01cfe94434020031ebd06f15dc04b9f0c4405954340",-119.76614906666667,39.163903041666664)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    # Round 1: footprint lock + massing
    s.box(-10,10,-33,33,0,0.8,mat='trim')
    s.walls(-9,9,-32,32,0.8,12.0)  # N-S bar (1913 extensions)
    s.walls(-13,13,-10,10,0.8,12.0)  # E-W cross arm
    s.roof_hip(-9,9,-32,32,12.0,14.6,7,over=0.5)
    s.roof_hip(-13,13,-10,10,12.0,14.6,7,over=0.5)
    s.box(-5.5,5.5,-5.5,5.5,13.8,16.0,mat='trim')  # cupola base
    s.cyl(0,0,4.4,16.0,23.0,seg=8)  # eight-sided windowed cupola
    s.cone(0,0,5.0,23.0,29.0,seg=8)  # dome
    s.cyl(0,0,1.5,29.0,32.2,seg=8)
    s.cone(0,0,1.9,32.2,35.6,seg=8)
    s.box(-0.12,0.12,-0.12,0.12,35.6,36.6,mat='accent')  # flagpole pinnacle
    # Round 2: openings / identity features
    for v in (-6.5,-3.9,-1.3,1.3,3.9,6.5): s.column(-15.6,v,0.8,10.6,0.42)  # Doric portico colonnade W
    s.roof_gable(-16.4,-12.6,-8,8,10.6,13.4,axis='u',over=0.3)  # pediment
    s.box(-16.2,-12.8,-7.8,7.8,6.4,6.7,mat='trim')  # portico balcony slab
    s.rail(((-16.0,-7.6),(-16.0,7.6)),6.7,7.6,n=18)
    W((-13,-9),(-13,9),[0.18,0.38,0.62,0.82],1.3,1.6,5.2,'arch'); W((-13,-9),(-13,9),[0.18,0.38,0.62,0.82],1.3,7.2,10.8,'arch')
    W((-13,-9),(-13,9),[0.5],2.2,0.9,4.6,'door')
    for sgn in (-1,1):
        W((-9,sgn*14),(-9,sgn*30),[0.2,0.45,0.7,0.9],1.2,1.6,5.2,'arch'); W((-9,sgn*14),(-9,sgn*30),[0.2,0.45,0.7,0.9],1.2,7.2,10.8,'arch')
        W((9,sgn*30),(9,sgn*14),[0.2,0.45,0.7,0.9],1.2,1.6,5.2,'arch'); W((9,sgn*30),(9,sgn*14),[0.2,0.45,0.7,0.9],1.2,7.2,10.8,'arch')
        W((-7,sgn*32),(7,sgn*32),[0.25,0.5,0.75],1.2,1.6,5.2,'arch'); W((-7,sgn*32),(7,sgn*32),[0.25,0.5,0.75],1.2,7.2,10.8,'arch')
    W((13,9),(13,-9),[0.2,0.4,0.6,0.8],1.3,1.6,5.2,'arch'); W((13,9),(13,-9),[0.2,0.4,0.6,0.8],1.3,7.2,10.8,'arch')
    for a in (0,45,90,135,180,225,270,315):
        import math as _m; u=4.45*_m.cos(_m.radians(a)); v=4.45*_m.sin(_m.radians(a)); s.box(u-0.45,u+0.45,v-0.45,v+0.45,17.2,21.8,mat='accent')
    s.steps(((-16.4,-8),(-16.4,8)),0.5,w=5.0,top=0.8,n=4)
    # Round 3: materials / refinement (candidate, pending judge)
    s.band(-13,13,-10,10,11.0,12.0,mat='trim',off=0.18)  # dominant entablature
    s.band(-9,9,-32,32,11.0,12.0,mat='trim',off=0.18)
    s.band(-13,13,-10,10,6.0,6.35,mat='trim',off=0.1)
    s.brackets(((-13.3,-9),(-13.3,9)),11.0,n=12); s.brackets(((13.3,9),(13.3,-9)),11.0,n=12)
    s.rail(((-9.4,-31),(-9.4,31)),12.4,13.3,n=30)  # roof balustrade W
    s.rail(((9.4,31),(9.4,-31)),12.4,13.3,n=30)
    for u,v in ((-12.6,-9.6),(-12.6,9.6),(12.6,-9.6),(12.6,9.6)): s.box(u-0.5,u+0.5,v-0.5,v+0.5,0.8,12.0,mat='trim')  # rusticated quoins
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 12 m two tall stories from photo; total 36.6 m = nomination cupola 120 ft (Overture height 34 m close).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
