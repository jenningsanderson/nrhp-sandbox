#!/usr/bin/env python3
"""McIntosh County Courthouse Ashley (1919 Buechner & Orth, last in ND).
Section 7 + Photos viewed: light brown brick over dark brown brick basement,
flat facade cornice metal entablature on brick pilasters stone caps, front (E)
pavilion single Doric columns flanked brick pilasters, entrance surround loaf
pattern false keystone, copper-covered frame sidelights transom, large clear
pane + stained transoms second floor; octagonal dome tower three rectangular
windows each face, rib-vaulted dome bull's-eye cardinal windows sphere finial;
rectangular windows glass block/combination frames; rear NW photo central
pavilion, tall chimney. Virtually identical Sargent County exterior.
Match: certain by form: nearest footprint 10.3m, cruciform pavilion plan 31.9x22.2m matches Buechner & Orth courthouse photos, front E; score 29.7 but no alternative within 290m. Chosen b9a86c76-e142-4e6d-9450-de4fdcfb911a v2 score 29.7 10.3m 582.6m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0 deg from east.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate
(no stage-4; judge HELD). Stage-5 fix: light-brown brick + wall factor (dark basement kept), raised octagonal dome tower (3 windows/face, ribs, 4 bull's-eyes, sphere finial), projected Doric columns + pilasters + entablature, basement window row."""
import sys
from pathlib import Path
REF="80002918"; NAME='McIntosh County Courthouse'; GERS="b9a86c76-e142-4e6d-9450-de4fdcfb911a"
ANG=0; EAVE=11.2; TOTAL=20.1
WALL=[0.62, 0.45, 0.33, 1]; ROOF=[0.44, 0.46, 0.48, 1]; ACCENT=[0.42, 0.32, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-99.37105143333334,46.03598221904762)
FOOTPRINTS=[
 {"gersId": "b9a86c76-e142-4e6d-9450-de4fdcfb911a", "version": 2, "outline": [[-99.3710992, 46.0360887], [-99.3710993, 46.0360747], [-99.3712313, 46.0360752], [-99.3712317, 46.0360188], [-99.3712601, 46.0360189], [-99.3712606, 46.0359486], [-99.3712322, 46.0359485], [-99.3712325, 46.0359065], [-99.3711005, 46.0359061], [-99.3711006, 46.0358879], [-99.3710513, 46.0358878], [-99.3710019, 46.0358876], [-99.3710018, 46.0359057], [-99.3708705, 46.0359053], [-99.3708702, 46.0359473], [-99.3708484, 46.0359472], [-99.3708479, 46.0360175], [-99.3708697, 46.0360175], [-99.3708693, 46.036074], [-99.3710006, 46.0360744], [-99.3710005, 46.0360884], [-99.3710992, 46.0360887]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001600000098e4db16c0d758c0a920f58d9e04474062444717c0d758c0445b84189e0447401a30ed40c2d758c02c19b61c9e04474043af9a42c2d758c0450598439c044740d2f3b8b9c2d758c0dac46e449c044740c6d2d1bbc2d758c022abb6f699044740378eb344c2d758c08eebdff59904474097adf545c2d758c05f9b8d9598044740dfc14f1cc0d758c00b9d329298044740aa21bb1cc0d758c03b6986f997044740daa8f34dbfd758c0a6a9aff8970447403fd0c07ebed758c07d2a02f7970447407570557ebed758c0b89ed78e9804474046239f57bcd758c065a07c8b98044740e7035d56bcd758c093f0ceeb990447408871edfabbd758c0ff30f8ea990447409492d4f8bbd758c0b64ab0389c044740f3244454bcd758c0b64ab0389c044740c9a59652bcd758c0321ea5129e044740f8f24c79bed758c0851c00169e0447402d93e178bed758c0eae1708b9e04474098e4db16c0d758c0a920f58d9e044740",-99.37105143333334,46.03598221904762)
T,_th=uv_transform(ANG)
def make():
    s=UVSculptor(PTS,T,_th)
    if ANG:
        def _box(u0,u1,v0,v1,h0,h1,mat="trim"):
            s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
        s.box=_box
    return s
def massing(s):
    s.walls(-14.0,14.0,-8.5,10.3,0,11.2)                # main block
    s.box(-14.2,14.2,-8.7,10.5,11.2,11.8,mat="trim")    # metal entablature/cornice
    s.box(-13.2,13.2,-7.7,9.5,11.75,11.9,mat="roof")
    s.walls(14.0,15.7,-3.9,3.9,0,11.2)                  # E front pavilion
    s.walls(-16.2,-14.0,-3.7,4.1,0,11.2)                # W pavilion
    s.walls(-3.8,3.8,-10.5,-8.5,0,11.2)                 # S pavilion
    s.walls(-3.7,3.9,10.3,11.8,0,11.2)                  # N pavilion
    s.cyl(0.0,0.9,4.9,11.8,16.1,mat="wall",seg=8)       # octagonal dome tower, raised
    for _k in range(8):                                 # dome ribs
        import math as _m; _a=_m.radians(45*_k)
        s.column(4.55*_m.cos(_a),0.9+4.55*_m.sin(_a),15.9,16.9,r=0.16,mat="trim")  # rib feet only, below cone surface
    s.cone(0.0,0.9,5.35,16.1,19.3,mat="roof",seg=8)     # rib-vaulted dome

def identity(s):
    s.win(((15.7,-3.9),(15.7,3.9)),0.5,2.2,0.3,4.0,"door")   # front entrance E
    s.win(((15.7,-3.9),(15.7,3.9)),0.5,2.8,5.4,10.0)         # large front pane
    for v in (-6.8,-5.2,5.2,6.8):                       # E facade bays
        for h0,h1 in ((1.4,3.8),(5.2,8.2),(9.0,10.8)):
            s.win(((14.0,-8.5),(14.0,10.3)),(v+8.5)/18.8,1.35,h0,h1)
    for u in (-11,-7,7,11):                             # N/S elevations + basement row
        for h0,h1 in ((1.2,3.4),(5.2,8.2),(9.0,10.8)):
            s.win(((-14.0,10.3),(14.0,10.3)),(u+14.0)/28.0,1.5,h0,h1)
            s.win(((14.0,-8.5),(-14.0,-8.5)),(14.0-u)/28.0,1.5,h0,h1)
    for v in (-6,0,6):                                  # W rear
        for h0,h1 in ((5.2,8.2),(9.0,10.8)):
            s.win(((-14.0,10.3),(-14.0,-8.5)),(10.3-v)/18.8,1.5,h0,h1)
    for v in (-2.9,2.9):                                # front Doric columns, projected
        s.column(16.7,v,0.4,10.8,r=0.48,mat="trim")
        s.box(15.7,16.3,v-0.95,v-0.45,0.4,10.8,mat="wall")  # flanking brick pilasters
        s.box(15.7,16.3,v+0.45,v+0.95,0.4,10.8,mat="wall")
    s.box(14.0,17.3,-4.4,4.4,10.8,11.45,mat="trim")      # pavilion entablature
    for _seg in (((4.9,-1.7),(4.9,3.5)),((-4.9,3.5),(-4.9,-1.7)),
                 ((-2.6,5.8),(2.6,5.8)),((2.6,-4.0),(-2.6,-4.0))):
        for _t in (0.2,0.5,0.8):                        # three rectangular windows each face
            s.win(_seg,_t,0.95,12.7,14.6)
    for _seg in (((3.4,4.6),(-3.4,4.6)),((-3.4,-2.8),(3.4,-2.8))):
        s.win(_seg,0.5,1.35,16.7,18.0,"disc")           # bull's-eyes N/S on dome
    s.win(((4.35,-0.8),(4.35,2.6)),0.5,1.35,16.7,18.0,"disc")   # bull's-eye E
    s.win(((-4.35,2.6),(-4.35,-0.8)),0.5,1.35,16.7,18.0,"disc") # bull's-eye W

def finish(s):
    s.band(-14.0,14.0,-8.5,10.3,0,2.6,mat="accent",off=0.05)  # dark basement brick
    s.band(-14.0,14.0,-8.5,10.3,10.65,11.2,mat="trim",off=0.1)
    for u in (-13.6,-9,-4.5,4.5,9,13.6):                # pilasters N/S
        s.box(u-0.4,u+0.4,10.3,10.62,2.6,11.2,mat="wall")
        s.box(u-0.4,u+0.4,-8.82,-8.5,2.6,11.2,mat="wall")
    s.cyl(0.0,0.9,0.6,19.3,20.15,mat="trim",seg=12)     # sphere finial
    s.column(0.0,0.9,20.1,20.8,r=0.08,mat="accent")
    s.chimney(-10.0,7.0,11.2,15.4,1.0,mat="wall")        # tall chimney
    s.steps(((15.7,-3.9),(15.7,3.9)),0.5,w=3.4,top=0.4,n=2)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Basement+2 stories cornice 11.2m/dome sphere 17.4m from 1980 photos; Overture height 7.89m mean.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
