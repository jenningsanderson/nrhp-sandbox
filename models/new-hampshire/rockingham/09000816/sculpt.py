#!/usr/bin/env python3
"""Portsmouth Harbor Light (09000816), .3 mi. E. of Rt. 1B jct. with Wentworth Rd., Ft. Constitution SE corner, New Castle.
Evidence: NPS nomination Section 7 + photos as noted. 1878 Portsmouth Harbor Light: cast-iron conical tower ~48ft, 14ft diameter base, white, on octagonal 1804 masonry foundation ~30ft diameter (foundation not in footprint), 6 tiers plates, west segmental-arch door 6.5x2.8ft, 3 segmental-arch stair windows offset (east, NW, south tiers), 4 circular port-lights below gallery, circular platform 15ft diameter black brackets/railing, 10-sided lantern black parapet+glazing 3.5ft, 10-segment metal roof ventilation ball. Oil house/keeper dwelling separate resources not modelled. Text only (Photos PDF not digitized - placeholder image); photos embedded in text not separately rendered.
MATCH: Top 98f7ef28 score64.4 dist0.6m area13.0 name exact height15.0 - confident. Oil House 7dc25c2e rejected as separate resource.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg from east.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="09000816"; NAME='Portsmouth Harbor Light'; GERS="98f7ef28-c50d-4714-a72a-46fa6ad89412"
ANG=0; EAVE=11.0; TOTAL=14.6
WALL=[0.95, 0.95, 0.93, 1]; ROOF=[0.12, 0.12, 0.13, 1]; ACCENT=[0.12, 0.12, 0.13, 1]; TEXTURE="stucco"  # smooth cast iron, stage-5
ANCHOR=(-70.70861902222221, 43.0710727)
FOOTPRINTS=[
 {'gersId': '98f7ef28-c50d-4714-a72a-46fa6ad89412', 'version': 1, 'outline': [[-70.7086255, 43.0710913], [-70.7086404, 43.0710839], [-70.7086452, 43.0710713], [-70.7086379, 43.0710593], [-70.7086217, 43.0710536], [-70.7086042, 43.0710568], [-70.7085937, 43.0710675], [-70.708595, 43.0710806], [-70.7086076, 43.07109], [-70.7086255, 43.0710913]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a00000025e7c41e5aad51c0db430c8519894540f5a7435d5aad51c0d5e2f84619894540ea9d65715aad51c0949746dd18894540314dc7525aad51c0d0c99c781889454019afd40e5aad51c0ac21cc4818894540ba336ec559ad51c04714a46318894540b4e9639959ad51c07c2766bd18894540fcc6d79e59ad51c0a6304a2b198945409cecb0d359ad51c04c89247a1989454025e7c41e5aad51c0db430c8519894540",-70.70861902222221,43.0710727)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.cyl(0,0,4.57,0,1.0,mat='trim',seg=8)  # stage-5 ~30 ft octagonal masonry foundation (documented, outside footprint)
    s.cyl(0,0,3.95,1.0,1.35,mat='trim',seg=8)
    x,y=s.T(0,0)  # stage-5 conical taper: 14 ft base dia. to ~10 ft at gallery
    s.B.g.cylinder('wall',[x,0.9,-y],2.13,10.1,segments=18,radius_top=1.55)
    for z in (2.6,4.3,6.0,7.7,9.4):  # cast-iron plate tier seams
        s.cyl(0,0,2.13-0.58*(z-0.9)/10.1+0.035,z,z+0.09,mat='trim',seg=18)
    s.win(((-2.08,-0.6),(-2.08,0.6)),0.5,0.95,1.15,3.1,'arch')  # west door
    s.win(((1.96,-0.5),(1.96,0.5)),0.5,0.7,3.6,5.0,'arch')
    s.win(((-0.5,-1.83),(0.5,-1.83)),0.5,0.7,6.2,7.6,'arch')
    s.win(((-1.30,1.28),(-0.66,1.68)),0.5,0.7,8.4,9.8,'arch')
    for seg in (((1.62,-0.35),(1.62,0.35)),((-1.62,0.35),(-1.62,-0.35)),
                ((-0.35,1.62),(0.35,1.62)),((0.35,-1.62),(-0.35,-1.62))):  # 4 circular port-lights
        s.win(seg,0.5,0.55,10.08,10.63,'disc')
    for i in range(8):  # gallery brackets
        a=math.radians(i*45+22.5); s.column(1.98*math.cos(a),1.98*math.sin(a),10.5,11.02,0.07,mat='accent')
    s.cyl(0,0,2.42,11.0,11.35,mat='accent',seg=18)  # gallery platform
    for i in range(8):  # gallery railing
        a0,a1=math.radians(i*45),math.radians((i+1)*45)
        s.rail(((2.32*math.cos(a0),2.32*math.sin(a0)),(2.32*math.cos(a1),2.32*math.sin(a1))),11.35,12.05,n=5)
    s.cyl(0,0,1.45,11.35,12.25,mat='accent',seg=10)  # lantern parapet
    s.cyl(0,0,1.38,12.25,13.35,mat='accent',seg=10)  # lantern glazing (dark)
    s.cone(0,0,1.75,13.35,14.6,mat='roof',seg=10)
    s.column(0,0,14.6,15.05,0.16,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Tower ~48ft=14.6m total verbatim; eave field = gallery 11.0m.',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
