#!/usr/bin/env python3
"""Idaho Falls City Building (84001092), 303 W. C St., Idaho Falls, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-9). 1929-30 two-story reinforced concrete City Building on raised basement, sandstone/terra-cotta/rose brick, rectangular inset south/east entries, south main entrance double fluted Ionic columns, light-blue terra-cotta bands attic/watertable, City Building legend+eagles (plain), three doors steps, east attic inscription, rear fire garage doors, multipaned windows stone surrounds. Photo from south.
MATCH: Score57.9 dist1.7m exact City Hall name, margin over annex/state office; footprint 37x28m incl rear section, main block modelled, north strip demoted.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 61deg, model block 37.0x25.4m; merged/addition extents inset/demoted as noted.
No procedural generator; explicit dimensions from evidence. Plain dark sash/arch openings, seated features, no X/star/diamond muntins."""
import math, sys
from pathlib import Path
REF="84001092"; NAME='Idaho Falls City Building'; GERS="2d662795-7bbc-46b2-95e7-060236028c82"
ANG=61; EAVE=10.2; TOTAL=11.1
MU0=-11.8; MU1=25.2; MV0=-18.3; MV1=7.1; W=MU1-MU0; D=MV1-MV0
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.28, 0.26, 0.24, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
ANCHOR=(-112.0384668,43.4942612)
FOOTPRINTS=[{'gersId': '2d662795-7bbc-46b2-95e7-060236028c82', 'version': 3, 'outline': [[-112.0381176, 43.4943804], [-112.0383929, 43.4944903], [-112.0385107, 43.494335], [-112.0385277, 43.4943418], [-112.0385432, 43.494348], [-112.0385749, 43.4943063], [-112.03854, 43.4942923], [-112.0386101, 43.4942], [-112.0385548, 43.4941779], [-112.0385362, 43.494185], [-112.0384049, 43.4941326], [-112.0384157, 43.4941185], [-112.0383395, 43.4940881], [-112.0381176, 43.4943804]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000e000000bb59cd8470025cc046e460db47bf454083797e0775025cc0395849754bbf4540f34295f576025cc05322895e46bf45405edfe23c77025cc0dc05949746bf4540eddee57d77025cc0e86b96cb46bf4540937cdb0278025cc0775ac86d45bf45409fe5797077025cc0129557f844bf4540e6327f9678025cc073d712f241bf4540a5468dae77025cc0f673af3841bf454093ad896077025cc03e963e7441bf45406560d33975025cc09871aebc3fbf4540cac91f6775025cc09eec66463fbf454048a9842774025cc0e06b63473ebf4540bb59cd8470025cc046e460db47bf4540",-112.0384668,43.4942612)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def winS(u,w,h0,h1,kind='rect',v=None):
        v=MV0 if v is None else v; s.win(((MU0,v),(MU1,v)),(u-MU0)/W,w,h0,h1,kind,mat='accent')
    def winN(u,w,h0,h1,kind='rect',v=None):
        v=MV1 if v is None else v; s.win(((MU1,v),(MU0,v)),(MU1-u)/W,w,h0,h1,kind,mat='accent')
    def winE(v,w,h0,h1,kind='rect',u=None):
        u=MU1 if u is None else u; s.win(((u,MV0),(u,MV1)),(v-MV0)/D,w,h0,h1,kind,mat='accent')
    def winW(v,w,h0,h1,kind='rect',u=None):
        u=MU0 if u is None else u; s.win(((u,MV1),(u,MV0)),(MV1-v)/D,w,h0,h1,kind,mat='accent')
    s.walls(MU0,MU1,MV0,MV1,0,EAVE)
    s.box(MU0+0.35,MU1-0.35,MV0+0.35,MV1-0.35,EAVE,TOTAL-0.35,mat='roof')
    # fuller rear (fire-department) section within the footprint, still inset
    s.walls(-8,14,7.1,10.0,0,7.5)
    s.box(-7.65,13.65,7.45,9.65,7.5,7.9,mat='roof')
    for u in (-4,2,8): winN(u,2.6,0.2,3.4,'door',v=10.0)
    for u in (-8,-3,14,20):
        winS(u,2.2,1.7,4.7); winS(u,1.2,6.3,8.7)
        winS(u,1.4,0.35,1.25)
    for u in (3,6.5,10):
        winS(u,1.8,1.2,4.4,'door')
        s.box(u-1.15,u+1.15,MV0-0.28,MV0,4.55,5.05,mat='trim')
    for v in (-14,-8,-2,4):
        winE(v,1.8,1.7,4.7); winE(v,1.1,6.3,8.7)
    for v in (-12,-4,4): winW(v,1.8,1.7,4.7); winW(v,1.1,6.3,8.7)
    for u in (-5.5,16.5,23):
        s.box(u-0.3,u+0.3,MV0-0.2,MV0,1.5,8.9,mat='trim')
    for v in (-11,-5,1,6.5):
        s.box(MU1,MU1+0.2,v-0.3,v+0.3,1.5,8.9,mat='trim')
    # double Ionic columns (three pairs) and entablature
    for u in (1.1,2.3,5.3,6.5,9.5,10.7):
        s.cyl(u,MV0-0.9,0.38,0.9,9.4,mat='trim',seg=12)
    s.box(0.2,13.0,MV0-1.5,MV0,9.4,10.2,mat='trim')
    # terra-cotta bands: watertable, attic demarcation, roofline (trim reads light)
    s.band(MU0,MU1,MV0,MV1,0.9,1.5,mat='trim',off=0.12)
    s.band(MU0,MU1,MV0,MV1,5.15,5.55,mat='trim',off=0.09)
    s.band(MU0,MU1,MV0,MV1,8.9,9.4,mat='trim',off=0.14)
    s.band(MU0,MU1,MV0,MV1,9.85,10.2,mat='trim',off=0.12)
    # legend panel + eagle shields (plain) on south attic, legend on east attic
    s.box(2.2,10.8,MV0-0.24,MV0,9.45,9.82,mat='trim')
    for u in (-1.2,14.2): s.box(u-0.55,u+0.55,MV0-0.24,MV0,9.4,10.15,mat='trim')
    s.box(MU1,MU1+0.24,-5,3,9.45,9.82,mat='trim')
    s.steps(((1,MV0-1.5),(12,MV0-1.5)),0.5,w=7.0,top=0.9,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.2m/total 11.1m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
