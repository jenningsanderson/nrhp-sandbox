#!/usr/bin/env python3
"""Bishop, Bernice P., Museum (82002500). Evidence: Bishop Museum historic complex (1889-1899): quarry-faced grey lava-rock ashlar, Richardsonian Romanesque, one/two/three-story exhibition buildings (Museum/Polynesian/Hawaiian Halls) plus Paki/Konia/Bishop Halls, entrance porch with two large arches on squat sandstone columns, three-story tower with high-pitched pyramidal striated-copper roof, central gabled pediment, hipped copper roofs, paired gabled dormers with round windows on Hawaiian Hall, dentilled heavy rock cornice. Photos: main building entrance + Kahili/Polynesian views viewed (Photos PDF pp.1-4 of 30).
Local frame u at 83 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "82002500"; NAME = 'Bishop, Bernice P., Museum'
GERS = "4887ca46-c9fe-46ae-a885-a7745f181fd1"
FOOTPRINTS=[
 {'gersId': '4887ca46-c9fe-46ae-a885-a7745f181fd1', 'version': 2, 'outline': [[-157.8703415, 21.3328581], [-157.8703497, 21.3328608], [-157.8703497, 21.3328722], [-157.8703164, 21.3328835], [-157.8703294, 21.3329252], [-157.8702814, 21.3329418], [-157.8702595, 21.333122], [-157.8704058, 21.3330842], [-157.8704261, 21.3330705], [-157.8704602, 21.3330463], [-157.8704952, 21.3330297], [-157.870522, 21.3330221], [-157.8705545, 21.3330153], [-157.8705935, 21.3330107], [-157.8706439, 21.3330206], [-157.8706602, 21.332957], [-157.870609, 21.3329456], [-157.8705893, 21.3329052], [-157.8705952, 21.3328782], [-157.8706008, 21.3328593], [-157.8705887, 21.3328548], [-157.8705942, 21.3328413], [-157.8706147, 21.3327965], [-157.8706496, 21.3327427], [-157.8706179, 21.3327238], [-157.8706472, 21.3326784], [-157.8705228, 21.3326125], [-157.8705456, 21.3325769], [-157.8704521, 21.3325254], [-157.8704277, 21.3325618], [-157.8703863, 21.3325338], [-157.8703391, 21.3326011], [-157.8703513, 21.332608], [-157.8703822, 21.3327458], [-157.8703513, 21.3327935], [-157.8703508, 21.3328048], [-157.8703435, 21.3328051], [-157.8703378, 21.332807], [-157.8703321, 21.3328104], [-157.8703272, 21.332815], [-157.8703228, 21.3328188], [-157.8703199, 21.3328245], [-157.8703187, 21.3328301], [-157.8703191, 21.3328358], [-157.8703211, 21.3328426], [-157.8703244, 21.3328479], [-157.8703293, 21.3328525], [-157.8703341, 21.3328559], [-157.8703415, 21.3328581]]},
]
ANG = 83; EAVE = 9.5; TOTAL = 21.0
WALL = [0.23, 0.22, 0.21, 1]; ROOF = [0.33, 0.45, 0.41, 1]
ACCENT = [0.14, 0.15, 0.16, 1]; TEXTURE = "ashlar"
ANCHOR = (-157.87044030833334, 21.332838645833334)
WKB = "0103000000010000003100000040db6ad6d9bb63c06db53d3036553540ab329de7d9bb63c0d21e8a5d36553540ab329de7d9bb63c061bfcc1c375535408565c7a1d9bb63c0c6e061da37553540eab70abdd9bb63c0a603fe953a55354026ea6058d9bb63c0ac787eac3b5535401171732ad9bb63c0ff93bf7b47553540f5a7435ddabb63c077d0910145553540b722d687dabb63c02bc3b81b44553540076f59cfdabb63c0c68db6854255354066eabf18dbbb63c0c118366f415535405a0ef450dbbb63c06258b4ef40553540575c1c95dbbb63c050919e7d405535408753e6e6dbbb63c0d3b7713040553540c89e9850dcbb63c0f1e489d640553540b99dc772dcbb63c06af981ab3c5535404ed36707dcbb63c0db583fec3b553540ec7717dedbbb63c018ab724639553540bf0177eadbbb63c0258d768137553540e37b35f6dbbb63c061ab5f44365535408d58d5dcdbbb63c00e51e0f835553540cb225ee8dbbb63c0144262163555354057fd5b13dcbb63c028b9c32632553540d1c88c5cdcbb63c0957b26a02e553540fef9111adcbb63c0d1990f632d553540544b8457dcbb63c0ea1560692a553540848da152dbbb63c0a5bdc11726553540a8357282dbbb63c0b2e77cc22355354081c75cbedabb63c0de167662205535400a21318bdabb63c01ee626c5225535405eac5e34dabb63c08ad063ef20553540c35d62d1d9bb63c0171d7f5825553540ff30f8ead9bb63c0526342cc25553540a880c52bdabb63c0a1e128d42e553540ff30f8ead9bb63c046d26ef43155354085c1ebe9d9bb63c0abf303b23255354028999cdad9bb63c028710cb7325535401f6fa8ced9bb63c03fe1ecd6325535401745b4c2d9bb63c0c8c4f70f33553540379a6db8d9bb63c0459e245d33553540d25e33afd9bb63c0747ee59c33553540db711ea9d9bb63c0bcce86fc335535401d339aa6d9bb63c0d99f7a5a34553540b1f270a7d9bb63c021f01bba345535409ab0a2abd9bb63c032b7312c35553540255d8eb2d9bb63c0d30a1d85355535400508d5bcd9bb63c050e449d235553540ff02e6c6d9bb63c0d8c7540b3655354040db6ad6d9bb63c06db53d3036553540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)

install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

def _uv_pts():
    th=math.radians(ANG); U=(math.cos(th),math.sin(th)); V=(-math.sin(th),math.cos(th))
    return [(x*U[0]+y*U[1],x*V[0]+y*V[1]) for x,y in PTS]
def build():
    s = UVSculptor(PTS, T, _th)
    def sash(seg,t,w,h0,h1,rows=3):
        s.win(seg,t,w,h0,h1)
        a,b=s.T(*seg[0]),s.T(*seg[1])
        for k in range(1,rows):
            if rows==2 and k==1: continue
            h=h0+(h1-h0)*k/rows
            s.B.poly(a,b,t,w,[(-.5,h-.03),(.5,h-.03),(.5,h+.03),(-.5,h+.03)],"trim",0.095)
    # Stage 5 fix: distinct hipped copper roofs per hall, central gabled
    # pediment, paired dormers w/ round windows, grey lava ashlar coursing,
    # two large entrance arches on squat columns.
    s.prism(_uv_pts(),0,EAVE,mat="wall",cap="wall")    # footprint stone mass
    s.roof_hip(-24.0,-2.0,-12.5,16.5,EAVE,14.6,inset=7.0,over=0.45)   # west hall
    s.roof_hip(-2.0,16.0,-12.5,16.5,EAVE,14.2,inset=7.0,over=0.45)    # east hall
    s.roof_hip(16.0,33.0,-14.8,0.0,8.0,11.8,inset=5.0,over=0.35)      # NE wing
    # central gabled pediment over entrance axis
    s.walls(-24.5,-16.5,-14.5,-10.5,0,12.6)
    s.roof_gable(-24.5,-16.5,-14.5,-10.5,12.6,15.4,axis="v",over=0.4,gable="trim")
    s.win(((-24.5,-14.5),(-16.5,-14.5)),0.5,1.1,13.0,14.2,"disc")
    # entrance tower, raised, steep pyramidal striated-copper cap
    s.box(-34.0,-25.0,-4.0,7.0,0,16.8,"wall")
    s.band(-34.0,-25.0,-4.0,7.0,16.3,16.8,mat="trim",off=0.13)
    s.pyramid(-29.5,1.5,4.9,5.9,16.8,TOTAL)
    s.cyl(-29.5,1.5,0.16,20.6,TOTAL+0.5,mat="accent",seg=8)
    # entrance porch: two large arches on squat sandstone columns
    s.box(-24.5,-16.5,-15.8,-12.5,4.9,5.5,"wall")
    s.roof_shed_v(-24.5,-16.5,-15.8,-12.5,5.5,6.1,over=0.3)
    porch=((-24.5,-15.8),(-16.5,-15.8))
    s.win(porch,0.30,2.7,0.0,4.9,"arch"); s.win(porch,0.70,2.7,0.0,4.9,"arch")
    for u in (-23.6,-20.5,-17.4):
        s.column(u,-15.55,0.0,4.9,r=0.44,mat="trim")
    s.steps(((-24.5,-16.1),(-16.5,-16.1)),0.5,w=6.5,top=0.5,n=3)
    east=((-24.0,-12.5),(16.0,-12.5)); west=((16.0,16.5),(-24.0,16.5))
    for t in (0.08,0.20,0.32,0.44,0.56,0.68,0.80,0.92):
        s.win(east,t,1.25,1.5,4.3,"arch"); sash(east,t,1.15,5.6,8.3,rows=2)
        sash(west,t,1.15,1.7,4.4,rows=2); sash(west,t,1.15,5.6,8.3,rows=2)
    for seg in (((-34.0,-4.0),(-25.0,-4.0)),((-25.0,7.0),(-34.0,7.0)),
                ((-34.0,7.0),(-34.0,-4.0))):
        s.win(seg,0.5,1.6,13.2,15.9,"arch")            # arched tower windows
        sash(seg,0.5,1.2,7.2,10.2,rows=2)
        sash(seg,0.5,1.2,2.0,4.8,rows=2)
    # paired gabled dormers with round windows (Hawaiian Hall slope)
    for u in (-13.0,-9.0,3.0,7.0):
        s.dormer(u,-11.6,"S",9.8,w=2.3,h=1.9,depth=2.2)
        s.win(((u-1.15,-11.6),(u+1.15,-11.6)),0.5,0.85,10.9,11.75,"disc")
    # ashlar coursing + dentilled rock cornice
    for h in (2.9,5.8):
        s.band(-24.0,16.0,-12.5,16.5,h,h+0.16,mat="accent",off=0.035)
    s.band(-24.0,16.0,-12.5,16.5,0,0.8,mat="accent",off=0.08)
    s.band(-24.0,16.0,-12.5,16.5,8.9,EAVE,mat="trim",off=0.15)
    s.brackets(east,8.9,n=26)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 9.5 m / total 21.0 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
