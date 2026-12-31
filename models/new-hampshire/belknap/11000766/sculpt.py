#!/usr/bin/env python3
"""Federal Building (11000766), 719 Main St., Laconia, NH.
Evidence: Text read (Photos not digitized): 1939-40 Simplified Classical 2-story brick+granite Federal Building, H footprint (main block + hyphen + 1966 rear addition), facade west to Main St 11 bays 12/8 sash, central 3-bay temple front pediment + 2-story Doric pilasters, dentil cornice, marble entrance surround, granite stair/lampposts, granite foundation/cornice/pilasters/sills/lintels; main block 3 bays deep, hyphen 3 wide x 6 deep, addition 4 deep x 15 wide, same brick/granite detailing.
MATCH: Confident: f2c6bd53 score90 point-in-footprint dist0 area1499.9m2; outline is exact H (main u-18.8..-3.5, hyphen v-8..8, addition u15.5..31 in sculpt frame).
Frame: u at 28 deg from east, explicit dimensions rooted in Overture footprint
f2c6bd53-20ed-4bce-a1bc-3893a9db9615 v2 area 1499.9 m2 score 90.0 dist 0.0 m.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator."""
import sys
from pathlib import Path
REF="11000766"; NAME="Federal Building"; GERS="f2c6bd53-20ed-4bce-a1bc-3893a9db9615"
ANG=28; EAVE=8.6; TOTAL=10.2
WALL=[0.55, 0.3, 0.22, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.95, 0.94, 0.9, 1]; TEXTURE="brick"
ANCHOR=(-71.471402956,43.530593837)
FOOTPRINTS=[{'gersId': 'f2c6bd53-20ed-4bce-a1bc-3893a9db9615', 'version': 2, 'outline': [[-71.4709488, 43.530564], [-71.4711754, 43.5308781], [-71.4713452, 43.5308137], [-71.4712806, 43.5307242], [-71.4714889, 43.5306452], [-71.4715591, 43.5307425], [-71.471717, 43.5306826], [-71.4716397, 43.5305756], [-71.4716495, 43.5305719], [-71.4715686, 43.5304597], [-71.4715588, 43.5304635], [-71.4714818, 43.5303568], [-71.4713283, 43.530415], [-71.4713999, 43.5305142], [-71.4711872, 43.5305948], [-71.4711185, 43.5304996], [-71.4709488, 43.530564]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000ca856f0624de51c0ac376a85e9c34540816bddbc27de51c0d1d446d0f3c345401ac80e852ade51c067e20cb4f1c34540500f1b7629de51c00f1945c5eec34540547bc7df2cde51c0c3e3912eecc34540652838062ede51c0740cc85eefc34540e7fd7f9c30de51c033c74d68edc34540b2bf47582fde51c01d07b9e6e9c345402f6b62812fde51c09a56afc7e9c3454083b4102e2ede51c049ac7b1ae6c345400609f6042ede51c0611c5c3ae6c3454031eaffc12cde51c0099b4bbbe2c34540798b2c3e2ade51c0672783a3e4c345409c757c6a2bde51c02488a9e3e7c34540ce925bee27de51c0beb6c887eac34540998235ce26de51c042453069e7c34540ca856f0624de51c0ac376a85e9c34540",-71.471402956,43.530593837)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-18.8,-3.5,-20.2,20.5,0,8.6)
    s.box(-19.0,-3.3,-20.4,20.7,8.6,9.15,mat='roof')
    s.walls(-3.5,15.5,-8.0,8.2,0,8.6)
    s.box(-3.7,15.7,-8.2,8.4,8.6,9.15,mat='roof')
    s.walls(15.5,31.0,-20.1,19.2,0,8.6)
    s.box(15.3,31.2,-20.3,19.4,8.6,9.15,mat='roof')
    s.walls(-19.7,-18.8,-6.2,6.2,0,8.6)
    # Openings/features
    for i in range(11):
        v=-18.5+i*3.7
        if abs(v)>2.0: s.win(((-18.8,-20.2),(-18.8,20.5)),(v+20.2)/40.7,1.25,1.4,4.0)
        s.win(((-18.8,-20.2),(-18.8,20.5)),(v+20.2)/40.7,1.25,5.0,7.6)
    s.win(((-19.7,-6.2),(-19.7,6.2)),0.5,1.7,0.7,3.9,'door')
    for t in (0.2,0.5,0.8):
        s.win(((-18.8,-20.2),(-3.5,-20.2)),t,1.25,1.4,4.0)
        s.win(((-18.8,-20.2),(-3.5,-20.2)),t,1.25,5.0,7.6)
        s.win(((-3.5,20.5),(-18.8,20.5)),t,1.25,1.4,4.0)
        s.win(((-3.5,20.5),(-18.8,20.5)),t,1.25,5.0,7.6)
    for t in (0.12,0.28,0.44,0.6,0.76,0.92):
        s.win(((-3.5,-8.0),(15.5,-8.0)),t,1.2,1.4,4.0)
        s.win(((-3.5,-8.0),(15.5,-8.0)),t,1.2,5.0,7.6)
        s.win(((15.5,8.2),(-3.5,8.2)),t,1.2,1.4,4.0)
        s.win(((15.5,8.2),(-3.5,8.2)),t,1.2,5.0,7.6)
    for i in range(15):
        v=-18.2+i*2.6
        s.win(((31.0,-20.1),(31.0,19.2)),(v+20.1)/39.3,1.15,1.4,4.0)
        s.win(((31.0,-20.1),(31.0,19.2)),(v+20.1)/39.3,1.15,5.0,7.6)
    # Materials/refinement
    s.pyramid(-19.25,0,0.55,6.6,8.6,10.2,mat='trim')
    for v in (-5.6,-2.8,2.8,5.6): s.column(-19.85,v,0.7,8.6,0.32)
    s.band(-18.8,-3.5,-20.2,20.5,0,1.1,mat='trim',off=0.07)
    s.band(-18.8,-3.5,-20.2,20.5,8.15,8.6,mat='trim',off=0.1)
    s.band(15.5,31.0,-20.1,19.2,8.15,8.6,mat='trim',off=0.08)
    s.steps(((-19.7,-6.2),(-19.7,6.2)),0.5,w=7.0,top=0.7,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 10.2m from nomination form/photo proportion (Overture height 6.693790435791016 not used as sole source).",photo_credit="NRHP nomination Photos PDF / web evidence in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
