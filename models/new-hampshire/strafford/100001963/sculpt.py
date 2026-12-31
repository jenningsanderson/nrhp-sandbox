#!/usr/bin/env python3
"""First Congregational Church (100001963), 400 Main St., Farmington.
Evidence read/viewed: NPS nomination Section 7 + photos. 1875 Gothic Revival red-brick church, approx. 110x50 ft, granite foundation, dentil/sawtooth cornice, 14 buttresses, Gothic-arch stained glass (6 north bays, 4 south), east front with shed vestibule, gabled entrance dormer, 9-ft arched double doors, large arched window + lancet + trefoil/Celtic cross in gable; NE-corner 14-ft-square tower/steeple 120 ft: buttressed first stage, louvered belfry, clock faces on spire, octagonal spire with weathercock; 1974 two-level brick education addition at west (40x48 ft). Photos embedded in Text PDF viewed (Photo 1 tower/front). Photos PDF not digitized (placeholder).
MATCH: Top candidate score 90.0, dist 0.0 m (point-in-footprint), area 704.5 m2, OSM+ML; footprint 46x15.4 m incl. west addition and south bump, tower at NE (+u/+v) corner. Confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 16.8 deg from east (footprint axes, see build dimensions).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100001963"; NAME="First Congregational Church"; GERS="70ba43fb-cf82-44ac-9f01-965946801fb4"
ANG=16.8; EAVE=9.0; TOTAL=36.6
WALL=[0.55, 0.28, 0.22, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.3, 0.35, 0.55, 1]; TEXTURE="brick"
ANCHOR=(-71.06519645,43.388875760000005)
FOOTPRINTS=[
 {'gersId': '70ba43fb-cf82-44ac-9f01-965946801fb4', 'version': 2, 'outline': [[-71.0655084, 43.3889287], [-71.0654596, 43.388812], [-71.0652783, 43.388852], [-71.0652602, 43.3888087], [-71.0651563, 43.3888316], [-71.0651613, 43.3888435], [-71.0651294, 43.3888506], [-71.0651359, 43.388866], [-71.0649098, 43.3889159], [-71.0649653, 43.3890486], [-71.0655084, 43.3889287]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000040e7244a31c451c0e77c676ac8b14540644d767d30c451c06c257497c4b14540dde808852dc451c0fa7dffe6c5b14540bf2e1e392dc451c03c73c57bc4b14540376854852bc451c060d3de3bc5b14540c01d4d9a2bc451c08fe1b19fc5b1454085c080142bc451c0d60341dbc5b14540ea12c42f2bc451c05f43705cc6b14540270c6f7b27c451c07cb207ffc7b14540fdb7376428c451c0fdc63258ccb1454040e7244a31c451c0e77c676ac8b14540",-71.06519645,43.388875760000005)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-9,23.5,-2.5,12.9,0,9.0)  # main church block
    s.roof_gable(-9,23.5,-2.5,12.9,9.0,13.2,axis='u',over=0.35)
    s.walls(-22.5,-9,-0.6,12.9,0,6.5)  # 1974 west education addition
    s.roof_hip(-22.5,-9,-0.6,12.9,6.5,8.2,3.0,over=0.3)
    s.walls(-7.1,4.4,-5.6,-2.5,0,4.2)  # south low bump in footprint
    s.roof_shed_v(-7.1,4.4,-5.6,-2.5,3.6,4.6,over=0.25)
    s.walls(19.2,23.5,8.6,12.9,0,19.0)  # NE tower, 14 ft square
    s.pyramid(21.35,10.75,2.45,2.45,19.0,35.8)  # spire (octagonal in fact)
    s.cone(21.35,10.75,0.18,35.8,36.6,mat='trim',seg=8)  # finial/weathercock
    s.walls(22.9,23.7,2.2,8.2,0,4.5)  # east entrance vestibule
    s.roof_gable(22.9,23.7,2.2,8.2,4.5,6.0,axis='u',over=0.2)

    N=((-9,12.9),(23.5,12.9)); S=((23.5,-2.5),(-9,-2.5)); E=((23.5,-2.5),(23.5,12.9))
    for i in range(6): s.win(N,(i+0.5)/6,1.6,2.5,7.5,'gothic')  # six north bays
    for u in (8,12,16,20): s.win(S,(23.5-u)/32.5,1.6,2.5,7.5,'gothic')  # four south bays
    s.win(E,0.5,2.0,0,3.6,'door')  # arched double doors under dormer
    s.win(E,0.5,2.7,5.8,9.8,'gothic')  # largest stained-glass window
    s.win(E,0.5,0.8,10.6,12.2,'gothic')  # lancet above
    TE=((23.5,8.6),(23.5,12.9)); TN=((19.2,12.9),(23.5,12.9))
    for seg in (TE,TN):
        s.win(seg,0.5,1.6,13.5,17.5,'gothic')  # louvered belfry opening
        s.win(seg,0.5,1.6,20.5,22.5,'disc')  # 5-ft clock face on spire
    s.win(TE,0.5,1.4,0,3.4,'door')  # tower east entrance
    AN=((-22.5,12.9),(-9,12.9)); AS=((-9,-0.6),(-22.5,-0.6))
    for t in (0.25,0.5,0.75):
        s.win(AN,t,1.2,1.4,3.4); s.win(AN,t,1.2,4.2,6.0)
        s.win(AS,t,1.2,1.4,3.4); s.win(AS,t,1.2,4.2,6.0)

    for u in (-6,0,6,12,18): s.box(u-0.35,u+0.35,12.9,13.5,0,7.0,mat='wall')  # north buttresses
    for u in (6,10,14,18): s.box(u-0.35,u+0.35,-3.1,-2.5,0,7.0,mat='wall')  # south buttresses
    s.box(22.9,23.7,12.3,13.1,0,12.0,mat='wall'); s.box(18.6,19.4,12.3,13.1,0,12.0,mat='wall')  # tower buttresses
    s.band(-9,23.5,-2.5,12.9,8.55,9.0,mat='trim',off=0.08)  # dentil cornice
    s.band(-9,23.5,-2.5,12.9,0,0.8,mat='trim',off=0.06)  # granite foundation
    s.box(23.4,23.6,5.05,5.35,13.2,14.3,mat='trim'); s.box(23.4,23.6,4.75,5.65,13.85,14.05,mat='trim')  # Celtic cross, east peak
    s.steps(E,0.5,w=2.6,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0/ridge 13.2 from form+photo proportion; total 36.6 m = nomination 120-ft tower/spire.",photo_credit="NRHP nomination photos (Text PDF embedded / Photos PDF)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
