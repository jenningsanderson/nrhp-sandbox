#!/usr/bin/env python3
"""Gale Memorial Library (85002185), 695 Main St., Laconia.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (photo 1 viewed). Romanesque Revival red granite library (1901-3) + 1956-7 brick modern wing: 2-story hip-roof main block parallel Main St ending in semicircular apse with half-conical roof at SE, projecting NW pavilion with bow window + crenelated parapet, recessed central section with round stained-glass window, 1-story gabled entry porch-vestibule with semicircular arch, 3-story square tower with round corner turret, pyramidal + conical red slate roofs with copper finials, rear 2-story stack wing, 1-story office, flat-roof modern wing behind. Light granite quoins/stringcourses, deeply recessed windows, triple windows with stained-glass transoms. Photo 1 (SW front) viewed.
MATCH: CONFIDENT: score105.1, point-in-footprint, name 'Laconia Public Library' (Gale Memorial), 716.5m2 complex outline incl. modern wing.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 145deg, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85002185"; NAME="Gale Memorial Library"; GERS="2c1407a4-62dc-4418-8287-2a18d68fc9df"
ANG=145; EAVE=9.0; TOTAL=17.5
WALL=[0.47, 0.33, 0.30, 1]; ROOF=[0.40, 0.23, 0.20, 1]; ACCENT=[0.17, 0.23, 0.29, 1]; TEXTURE="stone"
ANCHOR=(-71.470661600,43.529870011)
FOOTPRINTS=[
 {'gersId': '2c1407a4-62dc-4418-8287-2a18d68fc9df', 'version': 1, 'outline': [[-71.470801, 43.529944], [-71.4708985, 43.5299109], [-71.4708639, 43.5298576], [-71.4708881, 43.5298477], [-71.4708444, 43.5297836], [-71.4708151, 43.5297407], [-71.47082, 43.5297293], [-71.4708113, 43.5297201], [-71.4707923, 43.5297222], [-71.4707857, 43.5297335], [-71.4707512, 43.5297465], [-71.4707283, 43.5297327], [-71.4706891, 43.5297353], [-71.4706646, 43.5297518], [-71.4706647, 43.5297708], [-71.4706759, 43.5297877], [-71.470621, 43.5298088], [-71.4706468, 43.529847], [-71.470599, 43.5298641], [-71.4706174, 43.52989], [-71.4706027, 43.5298955], [-71.4705702, 43.5298509], [-71.4705187, 43.5298684], [-71.4703738, 43.5299176], [-71.4704301, 43.5299944], [-71.4703969, 43.5300063], [-71.4704368, 43.5300617], [-71.4704732, 43.5300496], [-71.4704955, 43.5300779], [-71.4706145, 43.5300327], [-71.4705758, 43.5299776], [-71.4706429, 43.5299558], [-71.4706235, 43.5299272], [-71.470642, 43.5299206], [-71.4706616, 43.5299495], [-71.4707811, 43.5299104], [-71.470801, 43.529944]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000025000000247b849a21de51c0105b7a34d5c34540124f763323de51c09fa5d01ed4c345407dd756a222de51c0bec4b35fd2c34540d664d70723de51c02faea70cd2c345404ee08c5022de51c084faf1f2cfc34540a13da8d521de51c019ee128bcec34540609335ea21de51c0d29d712bcec345409505b8c521de51c055c444decdc345405aed067621de51c08b7be2efcdc345402a3b585a21de51c03d0cad4ecec345406023a4c920de51c0d255babbcec345404f73976920de51c0960ff747cec345405bc52cc51fde51c0b484c65dcec34540a3186a5e1fde51c0a2ff2fe8cec345406d78d55e1fde51c019309287cfc34540fc60cf8d1fde51c05aa95615d0c34540e4f38aa71ede51c0069156c6d0c34540e47dc1131fde51c01d71c806d2c34540f1a1444b1ede51c088693a96d2c345406d7b71981ede51c01d3d7e6fd3c34540327ac95a1ede51c01766a19dd3c3454038de78d21dde51c0caa07f27d2c34540032a77fa1cde51c088974cbad2c345404cf9b59a1ade51c093c90457d4c3454075a3d9861bde51c0158843dbd6c34540f26899fb1ade51c04496163fd7c345406fb5f3a21bde51c05b2ed10fd9c345403fe99f3b1cde51c002a150aad8c34540925a28991cde51c08b6ab697d9c345407fa1478c1ede51c0c1278c1cd8c3454080d2f5e91dde51c069ce554ed6c345400ee665031fde51c0aba97697d5c34540a94e07b21ede51c064a18ca7d4c34540f0879fff1ede51c0043d2f70d4c34540eaded4511fde51c00a849d62d5c34540cb040d4721de51c0b7e79e1ad4c34540247b849a21de51c0105b7a34d5c34540",-71.470661600,43.529870011)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # --- stage 1 massing
    s.walls(-8,14,-4,9,0,EAVE)  # main block
    s.roof_hip(-8,14,-4,9,EAVE,12.6,4.5,over=0.4)
    s.cyl(-11,-1,5.0,0,EAVE)  # SE apse
    s.cone(-11,-1,5.5,EAVE,12.8,seg=14)
    s.walls(5,13,9,15.5,0,8.5)  # NW pavilion
    # stage5: crenelated parapet (not hip) + bow window projecting from front
    s.band(5,13,9,15.5,8.5,9.05,mat='trim',off=0.12)
    s.box(4.9,13.1,8.9,15.6,8.5,8.72,mat='roof')
    for u in [5.4+i*1.05 for i in range(8)]:
        s.box(u-0.32,u+0.32,15.42,15.72,9.05,9.55,mat='wall')
        s.box(u-0.32,u+0.32,8.78,9.08,9.05,9.55,mat='wall')
    for v in [9.6+i*1.05 for i in range(6)]:
        s.box(4.78,5.08,v-0.32,v+0.32,9.05,9.55,mat='wall')
        s.box(12.92,13.22,v-0.32,v+0.32,9.05,9.55,mat='wall')
    s.cyl(9,15.35,2.35,0,8.5,seg=18)  # bow window drum
    s.cyl(9,15.35,2.5,8.5,8.85,mat='trim',seg=18)
    s.walls(-7.5,-2.5,9,15,0,13.0)  # tower
    s.pyramid(-5,12,2.9,3.4,13.0,TOTAL)
    s.cyl(-7.3,14.2,2.0,0,13.0)  # corner turret
    s.cone(-7.3,14.2,2.4,13.0,16.8,seg=12)
    s.walls(-2,4,9,12.1,0,8.5)  # stage5: recessed central stained-glass section (front set back)
    s.roof_shed_v(-2,4,9,12.1,9.6,8.5,over=0.25)
    s.band(-2,4,9,12.1,8.15,8.55,mat='trim',off=0.12)
    s.walls(-1.6,3.6,13,17.2,0,5.6)  # entry porch
    s.roof_gable(-1.6,3.6,13,17.2,5.6,7.6,axis="v",over=0.25)
    s.walls(-9,2,-20,-4,0,EAVE)  # rear stack wing
    s.roof_hip(-9,2,-20,-4,EAVE,12.6,4.0,over=0.35)
    s.walls(2,12,-24,-10,0,7.0,mat='trim')  # modern flat wing (light brick)
    s.box(1.8,12.2,-24.2,-9.8,7.0,7.35,mat='roof')
    s.walls(-13,-9,-10,-4,0,4.2)  # office section
    s.roof_hip(-13,-9,-10,-4,4.2,5.8,1.4,over=0.25)
    # --- stage 2 openings
    F=((-8,9),(14,9))
    # stage5: triple windows with stained transoms, regular groups (not single generic arches)
    for u in (-5,0,5,10):
        for du in (-0.95,0,0.95):
            s.win(F,(u+du+8)/22,0.72,1.2,4.3,'arch'); s.win(F,(u+du+8)/22,0.72,5.4,7.9)
        s.win(F,(u+8)/22,2.5,4.35,4.85)  # stained transom band
    # bow window glazing: three tall arches on drum front + upper row
    for seg in [((7.0,16.55),(8.2,17.55)),((8.2,17.55),(9.8,17.55)),((9.8,17.55),(11.0,16.55))]:
        s.win(seg,0.5,0.95,1.1,4.7,'arch'); s.win(seg,0.5,0.85,5.4,7.9)
    for u in (5.9,12.1): s.win(((5,15.5),(13,15.5)),(u-5)/8,0.9,5.4,8.0)
    s.win(((-1.6,17.2),(3.6,17.2)),0.5,2.6,0.5,4.8,'arch')
    s.win(((-2,12.1),(4,12.1)),0.5,2.4,5.5,7.9,'disc')  # round stained-glass window, recessed
    for u in (-0.8,1.0,2.8): s.win(((-2,12.1),(4,12.1)),(u+2)/6,0.85,1.2,4.6,'arch')
    s.win(((-7.5,15),(-2.5,15)),0.5,1.5,1.2,5.2,'arch')
    s.win(((-7.5,15),(-2.5,15)),0.5,1.1,6.0,9.4,'arch')
    s.win(((-7.5,15),(-2.5,15)),0.5,2.2,10.0,12.7,'arch')
    for t in (0.25,0.5,0.75): s.win(((-16,-1),(-11,4)),t,1.1,1.4,6.4,'arch')
    for t in (0.2,0.5,0.8):
        s.win(((-9,-20),(-9,-4)),t,1.4,1.4,7.6,'arch')
        s.win(((2,-10),(12,-10)),t,1.8,1.2,3.4); s.win(((2,-10),(12,-10)),t,1.8,4.2,6.4)
    # --- stage 3 refinement
    s.band(-8,14,-4,9,0,1.6,mat='trim',off=0.08)
    s.band(-8,14,-4,9,4.9,5.3,mat='trim',off=0.1)
    s.band(-8,14,-4,9,8.5,EAVE,mat='trim',off=0.14)
    s.band(5,13,9,15.5,8.0,8.5,mat='trim',off=0.14)
    s.band(-7.5,-2.5,9,15,9.6,10.0,mat='trim',off=0.12)
    s.band(-7.5,-2.5,9,15,12.55,13.0,mat='trim',off=0.14)
    # light granite quoins, alternating blocks at main/tower corners
    for (cu,cv) in ((-8,9),(14,9),(-7.5,15),(-2.5,15),(5,15.5),(13,15.5)):
        for i in range(6):
            hh=0.9+i*1.35; s.box(cu-0.34,cu+0.34,cv-0.34,cv+0.34,hh,hh+0.62,mat='trim')
    s.chimney(11,0,11.2,13.8,1.0); s.chimney(-6,0,11.2,13.8,1.0)
    s.steps(((-1.6,17.2),(3.6,17.2)),0.5,w=3.0,top=0.5,n=4)
    s.cyl(-5,12,0.14,17.3,18.1,mat='trim',seg=8)  # copper finial (pale)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 17.5m from nomination form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
