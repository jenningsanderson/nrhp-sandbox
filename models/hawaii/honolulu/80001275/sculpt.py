#!/usr/bin/env python3
"""John Guild House (80001275). Evidence: 3-story wood-frame gable-roofed,
elaborate figure-four bracketing, outset square corner projections each with
intersecting gabled roofs on concrete-capped tapered lava-rock pillars
(fernery/sun rooms/kitchen), white wide/narrow shingle banding, grouped
double-hung sash in 2s/3s, front (mauka/Vancouver) porte-cochere on lava
pillars + inset centred porch + bay + gabled dormer, east lava chimney with
arched bonnet, rear lava-pillared porch across 1st floor, west trellised
courtyard + bracketed 3rd-floor bay. Photos 1-4 viewed (front/west, rear,
east). Frame u at 62 deg, v toward Vancouver Dr front. Sculpt origin =
footprint ring vertex-mean. No args; writes candidate.gltf. No textures."""
import math, sys
from pathlib import Path
REF="80001275"; NAME="Guild, John, House"
GERS="b0e1e2a4-b1a5-4790-aa3f-dc7ab6e7a028"
FOOTPRINTS=[
 {'gersId': 'b0e1e2a4-b1a5-4790-aa3f-dc7ab6e7a028', 'version': 1, 'outline': [[-157.8223392, 21.302245], [-157.8223861, 21.3021568], [-157.8222533, 21.3020916], [-157.8221551, 21.3022697], [-157.8222224, 21.3023002], [-157.8222516, 21.3022491], [-157.8222666, 21.3022549], [-157.8222887, 21.3022178], [-157.8223392, 21.302245]]},
]
ANG=62; EAVE=9.2; TOTAL=13.0
WALL=[0.95,0.93,0.88,1]; ROOF=[0.38,0.34,0.30,1]; ACCENT=[0.34,0.28,0.23,1]; TEXTURE="clapboard"
ANCHOR=(-157.822270375,21.3022231375)
WKB="0103000000010000000900000000474c9a50ba63c02861a6ed5f4d3540eb85a7fc50ba63c09643e6255a4d3540e61027e64fba63c0756506e0554d3540ab5736184fba63c05d120c8c614d35403cc159a54fba63c00393c08b634d3540ad6296e24fba63c0d5be6f32604d3540fb720b0250ba63c0468ebe93604d3540da4b643050ba63c0e2444f255e4d354000474c9a50ba63c02861a6ed5f4d3540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor,footprint_from_wkb,uv_transform,ModelSpec,write_model,Builder,install_panelization
install_panelization(Builder,[True,2.2])
PTS=footprint_from_wkb(WKB,*ANCHOR); T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def sash(seg,t,w,h0,h1,rows=3):
        s.win(seg,t,w,h0,h1)
        a,b=s.T(*seg[0]),s.T(*seg[1])
        for k in range(1,rows):
            if rows==2 and k==1: continue
            h=h0+(h1-h0)*k/rows
            s.B.poly(a,b,t,w,[(-.5,h-.03),(.5,h-.03),(.5,h+.03),(-.5,h+.03)],"trim",0.095)
    # Stage 5 fix: steep intersecting gables, enlarged corner projections
    # on tapered lava pillars, grouped sash, white shingle banding.
    s.walls(-10.5,8.5,-7,6,0,8.8)
    s.roof_gable(-10.5,8.5,-7,6,8.8,TOTAL,axis="u",over=0.9)
    # front cross-gable (right, per Photo 1) intersecting main roof
    s.walls(2.2,8.5,2.6,6.7,0,8.8)
    s.roof_gable(2.2,8.5,2.6,6.7,8.8,12.3,axis="v",over=0.7)
    # rear cross-gable
    s.walls(-10.5,-4.5,-7.4,-2.6,0,8.8)
    s.roof_gable(-10.5,-4.5,-7.4,-2.6,8.8,12.0,axis="v",over=0.7)
    for (cu,cv) in ((-10.5,6),(8.5,6),(-10.5,-7),(8.5,-7)):
        # tapered lava-rock pillar stack under each corner projection
        s.box(cu-1.15,cu+1.15,cv-1.15,cv+1.15,0,1.6,"accent")
        s.box(cu-0.95,cu+0.95,cv-0.95,cv+0.95,1.6,3.1,"accent")
        s.box(cu-1.25,cu+1.25,cv-1.25,cv+1.25,3.1,3.35,"trim")  # concrete cap
        s.box(cu-2.0,cu+2.0,cv-2.0,cv+2.0,3.35,6.4,"wall")      # outset projection
        s.roof_gable(cu-2.0,cu+2.0,cv-2.0,cv+2.0,6.4,8.5,axis="v",over=0.55)
    # porte-cochere only at front centre: gabled roof on lava pillars
    s.roof_gable(-4.2,1.8,6.0,9.4,3.55,5.0,axis="v",over=0.35)
    for u in (-3.7,1.3):
        s.box(u-0.42,u+0.42,8.55,9.25,0,1.8,"accent")
        s.box(u-0.34,u+0.34,8.62,9.18,1.8,3.55,"accent")
        s.box(u-0.5,u+0.5,8.5,9.3,3.3,3.55,"trim")
    # rear porch across rear first floor, shed roof on lava pillars
    s.roof_shed_v(-10.5,8.5,-9.2,-7.0,3.05,3.75,over=0.3)
    for u in range(-10,9,3):
        s.box(u-0.34,u+0.34,-9.15,-8.5,0,3.05,"accent")
    s.rail(((-10.5,-9.1),(8.5,-9.1)),0.55,1.05,n=20)
    front=((-10.5,6),(8.5,6)); rear=((8.5,-7),(-10.5,-7))
    east=((8.5,-7),(8.5,6)); west=((-10.5,6),(-10.5,-7))
    s.win(front,0.44,1.9,0,3.1,"door")
    s.steps(((-4.2,9.4),(1.8,9.4)),0.5,w=2.4,top=0.6,n=3)
    # grouped double-hung sash in triples (front/rear) and pairs (sides)
    for seg in (front,rear):
        for tc in (0.16,0.66,0.86):
            for dt in (-0.045,0,0.045):
                sash(seg,tc+dt,0.78,1.0,3.0,rows=2)
                sash(seg,tc+dt,0.78,4.0,6.1,rows=2)
        for tc in (0.30,0.55):
            for dt in (-0.04,0.04):
                sash(seg,tc+dt,0.85,6.9,8.5,rows=2)
    for seg in (east,west):
        for tc in (0.30,0.70):
            for dt in (-0.055,0.055):
                sash(seg,tc+dt,0.8,1.0,3.0,rows=2)
                sash(seg,tc+dt,0.8,4.0,6.1,rows=2)
                sash(seg,tc+dt,0.75,6.9,8.5,rows=2)
    # centred front bay + gabled dormer; bracketed 3rd-floor side bays
    s.box(-2.3,0.3,6.0,6.85,3.6,6.4,"wall")
    s.roof_shed_v(-2.3,0.3,6.0,6.85,6.75,6.4,over=0.2)
    for dt in (-0.7,0,0.7):
        sash(((-2.3,6.85),(0.3,6.85)),0.5+dt/2.6,0.62,4.1,6.0,rows=2)
    s.dormer(-5.5,4.0,"N",8.7,w=2.6,h=2.0,depth=2.0)
    for (cu,cv) in ((8.85,-0.5),(-10.85,-0.5)):
        s.box(cu-0.4,cu+0.4,cv-1.25,cv+1.25,6.3,8.7,"wall")
        s.brackets(((cu,cv-1.25),(cu,cv+1.25)),6.3,n=4)
    # east lava chimney with arched bonnet
    s.box(8.5,9.8,-1.5,0.5,0,11.9,"accent")
    s.pyramid(9.15,-0.5,0.85,1.15,11.9,12.75,mat="trim")
    s.box(8.85,9.45,-0.85,-0.15,12.55,13.0,"accent")
    # white wide/narrow shingle banding + figure-four bracket rhythm
    for h in (3.3,6.35,8.55):
        s.band(-10.5,8.5,-7,6,h,h+0.3,mat="trim",off=0.09)
    for seg in (front,rear,east,west):
        s.brackets(seg,8.8,n=13); s.brackets(seg,6.4,n=10)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 9.2 m (3 stories) / total 13.0 m gable; estimated from nomination/photos.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",
      extras={"held":True,"heldReason":"pending independent judge; assumptive match, see README"}))
