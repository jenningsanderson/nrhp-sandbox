#!/usr/bin/env python3
"""Lyon County Courthouse (83001112), Yerington, Nevada.
Evidence: 1911-12 DeLongchamps Beaux-Arts courthouse, 3-story 90x80 ft (27.4x24.4 m), brick skin to parapet, terra-cotta columns/window-door surrounds, wood entablature, pressed-tin cornice, bilateral symmetry, east front with full-height portico: pediment LYON COUNTY COURT HOUSE, 4 tall columns, raised entry. 1936 west half addition. Photo 1 front facade.
Match: cand0 score 90 point-in-footprint but 3707 m2 merged courthouse complex (73.9x92.5 m) incl later annexes; historic block modelled at SE portion of outline (u 4..31, v -52..-32 rel. vertex-mean anchor), front east (+u). Anchor unverified/merged flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (2026-12-30, HELD judge): portico rebuilt: 4 substantial columns, intact triangular pediment with lettering band (pyramid removed), brick/terra-cotta palette, dark glass; historic block kept at SE of merged complex, annexes not modelled."""
import math, sys
from pathlib import Path
REF="83001112"; NAME='Lyon County Courthouse'; GERS="09eed889-f2b3-4b97-b9d6-78513534ae4d"
ANG=0; EAVE=11.0; TOTAL=13.8
WALL=[0.58,0.34,0.27,1]; ROOF=[0.38,0.36,0.34,1]; ACCENT=[0.18,0.16,0.15,1]; TEXTURE="brick"
ANCHOR=(-119.16382475555555,38.9864771)
FOOTPRINTS=[
 {'gersId': '09eed889-f2b3-4b97-b9d6-78513534ae4d', 'version': 4, 'outline': [[-119.164073, 38.9861777], [-119.1640714, 38.9860099], [-119.1634186, 38.9860136], [-119.1634264, 38.9868464], [-119.1636689, 38.986845], [-119.1636687, 38.9868242], [-119.1637572, 38.9868237], [-119.163756, 38.9866965], [-119.1637963, 38.9866963], [-119.1637948, 38.9865399], [-119.1642722, 38.9865372], [-119.1642715, 38.9864684], [-119.1638799, 38.9864706], [-119.1638781, 38.9862705], [-119.163803, 38.9862709], [-119.1638047, 38.9864586], [-119.1637538, 38.9864589], [-119.1637511, 38.9861795], [-119.164073, 38.9861777]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000013000000064a0a2c80ca5dc0b2c524123b7e43405f4d542580ca5dc020048992357e4340b8a3497375ca5dc0a3b492b1357e434065d3009475ca5dc071169bfb507e4340d4371f8d79ca5dc04e9cdcef507e43403f78488c79ca5dc060f36041507e4340039f7aff7aca5dc078352f3d507e4340862172fa7aca5dc0f14927124c7e43402ced79a37bca5dc0c7ca79104c7e434050502f9d7bca5dc07c597ff0467e434016a98b6f83ca5dc0ca24d9d9467e43408d0a9c6c83ca5dc0cb44b698447e434031be1e027dca5dc095bb2aab447e4340f60192fa7cca5dc03a419b1c3e7e434026ff93bf7bca5dc08d3ff61f3e7e4340975bb5c67bca5dc0d1ed8046447e434020e637f17aca5dc0902c0549447e4340c7cbe4e57aca5dc0293e3e213b7e4340064a0a2c80ca5dc0b2c524123b7e4340",-119.16382475555555,38.9864771)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(4,31,-52,-32,0,11.0); s.box(3.8,31.2,-52.2,-31.8,11.0,11.7,mat='wall')
    s.roof_hip(8,27,-50,-34,11.7,13.2,inset=5,over=0.2)
    s.box(31,35,-49,-35,0,1.2,mat='trim')
    s.box(31,35.2,-49.2,-34.8,10.2,11.6,mat='trim')
def openings(s):
    for v in (-50.6,-33.4):
     s.win(((31,-52),(31,-32)),(v+52)/20,1.4,6.2,9.4); s.win(((31,-52),(31,-32)),(v+52)/20,1.4,1.6,4.6)
    s.win(((31,-52),(31,-32)),0.5,2.4,1.2,5.4,'arch')
    for u in (8,13,18,23,28):
     s.win(((31,-32),(4,-32)),(31-u)/27,1.3,6.2,9.4); s.win(((31,-32),(4,-32)),(31-u)/27,1.3,1.6,4.6)
     s.win(((4,-52),(31,-52)),(u-4)/27,1.3,6.2,9.4); s.win(((4,-52),(31,-52)),(u-4)/27,1.3,1.6,4.6)
def refine(s):
    # Full-height portico: substantial terra-cotta (trim) columns, intact
    # triangular pediment (gable end east), lettering band on pediment face.
    for v in (-47.8,-44.6,-39.4,-36.2): s.column(34.6,v,1.2,10.2,0.55)
    s.roof_gable(31,35.2,-49.2,-34.8,11.6,13.8,axis='u',over=0.35,mat='trim',gable='trim')
    s.box(35.2,35.5,-46.5,-37.5,11.85,12.3,mat='accent')
    for i in range(9): s.box(35.5,35.62,-46.2+i*1.02,-45.75+i*1.02,11.95,12.2,mat='trim')
    s.band(4,31,-52,-32,10.35,11.0,mat='trim',off=0.12)
    s.band(4,31,-52,-32,5.35,5.7,mat='trim',off=0.08)
    s.steps(((35,-49),(35,-35)),0.5,w=5.0,top=1.2,n=5)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.0/pediment 13.4 m: 3-story Beaux-Arts courthouse, Photo 1 proportions.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
