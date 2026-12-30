#!/usr/bin/env python3
"""Boulder Dam Park Museum (NV 169, W side, Overton).
Evidence: Boulder Dam Park Museum / Lost City Museum (1935 CCC, Overton). NPS Text Section 7 + Photos 1-2 viewed: handmade sundried adobe brick Pueblo Revival, 25-inch walls on sandstone cobble foundation 14-18 in, cut sandstone sills/tamarisk lintels, single/double casements with iron grills, flat stepped roof enclosed by sandstone-capped parapet 18 in, wood/ceramic canales, exposed vigas on posts forming porches SE + SW, original 1,990 sq ft plus 1973/1981 wings (buff block/stucco) enclosing ruin - modelled as stepped flat-roof adobe complex in footprint; reconstructed pueblo/pit house exhibits not modelled as museum building.
MATCH: ACCEPT top: score 90.0, point-in-footprint, named Lost City Museum, 1088.7 m2, margin 90.0.
Frame u at -52 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="96000126"; NAME='Boulder Dam Park Museum'; GERS="b0d01528-93e9-4f2c-a780-ae0034354d9f"
ANG=-52; EAVE=4.2; TOTAL=5.6
WALL=[0.8, 0.68, 0.52, 1]; ROOF=[0.62, 0.55, 0.45, 1]; ACCENT=[0.4, 0.32, 0.24, 1]; TEXTURE="ashlar"
ANCHOR=(-114.44097388125, 36.531540234375)
FOOTPRINTS=[
 {'gersId': 'b0d01528-93e9-4f2c-a780-ae0034354d9f', 'version': 2, 'outline': [[-114.4411456, 36.5315429], [-114.4409798, 36.5313717], [-114.4408813, 36.5314328], [-114.4408447, 36.5313086], [-114.4407429, 36.531328], [-114.4407123, 36.5313629], [-114.4407151, 36.5313756], [-114.4406858, 36.5313799], [-114.4407032, 36.5314578], [-114.4407219, 36.5314551], [-114.4407342, 36.53151], [-114.4407537, 36.5315071], [-114.4407863, 36.5316527], [-114.4408491, 36.5316786], [-114.4410435, 36.5315564], [-114.4410484, 36.53156], [-114.4410381, 36.5315665], [-114.4410345, 36.5315812], [-114.4410412, 36.5315949], [-114.441051, 36.5316049], [-114.4410671, 36.5316085], [-114.4410788, 36.5316056], [-114.4410886, 36.5316024], [-114.4410991, 36.5316135], [-114.4410466, 36.5316465], [-114.4411015, 36.5317029], [-114.4411449, 36.5316756], [-114.4411596, 36.5316907], [-114.4412448, 36.5316373], [-114.4411996, 36.5315907], [-114.4412351, 36.5315685], [-114.4411859, 36.5315177], [-114.4411456, 36.5315429]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000210000008e31c1ba3b9c5cc0e3f505990944424095cc5603399c5cc08dc2e4fc03444240c03a3366379c5cc0c70270fd054442405b47b0cc369c5cc0b28a92eb014442406e5cb521359c5cc07cb94f8e024442407adc5ca1349c5cc063e712b3034442409e561bad349c5cc039f29b1d04444240f1b33632349c5cc03920ae410444424086cf317b349c5cc0201a27cf0644424062c8a0c9349c5cc06ee580b806444240a3ce37fd349c5cc09cbf098508444240d3c5014f359c5cc0c00bb66c0844424097c1bdd7359c5cc041aa17320d44424025be24df369c5cc0d57d5b0b0e4442404227840e3a9c5cc060fd440a0a444240007d11233a9c5cc04eee77280a4442408ff2ddf7399c5cc01893fe5e0a444240187ac4e8399c5cc08f954eda0a444240128cde043a9c5cc0361c3b4d0b4442408f37f92d3a9c5cc059f21da10b444240dc7580713a9c5cc047e350bf0b4442405f3d93a23a9c5cc06b2ffda60b444240dce8adcb3a9c5cc0d03c258c0b444240e232b8f73a9c5cc0594e42e90b444240c5c0841b3a9c5cc0354415fe0c444240dc2dc9013b9c5cc01c5833d70e4442400593d1b73b9c5cc0640a31f20d444240419479f53b9c5cc02e0bdc700e444240ed61d45a3d9c5cc0b86ae8b00c44424088403f9d3c9c5cc0cbadff290b4442403a1625323d9c5cc0b98ac56f0a44424034fdc8633c9c5cc0615fa1c5084442408e31c1ba3b9c5cc0e3f5059909444240",-114.44097388125,36.531540234375)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind,mat)
    s.box(-21.8,28.4,-13.8,16.4,0,0.45,mat='trim')  # cobble foundation plinth (stage-5: trimmed to complex)
    s.walls(-20.0,8.0,-12.0,6.0,0.45,4.2)  # original adobe museum
    s.walls(8.0,28.0,-8.0,14.0,0.45,3.9)  # later wings
    s.walls(-20.0,-6.0,6.0,16.0,0.45,3.7)  # residence/addition wing
    s.box(-20.3,8.3,-12.3,6.3,4.2,4.65,mat='trim')  # parapet cap
    s.box(7.7,28.3,-8.3,14.3,3.9,4.3,mat='trim')
    s.box(-14.0,2.0,-8.0,2.0,4.55,5.0,mat='wall')  # stepped roof massing
    s.box(-19.7,7.7,-11.7,5.7,4.15,4.35,mat='roof')
    W((-20.0,-12.0),(8.0,-12.0),[0.12,0.3,0.52,0.74,0.9],1.25,1.25,3.15)
    W((-20.0,-12.0),(8.0,-12.0),[0.41],1.3,0.45,3.0,'door')
    W((8.0,-8.0),(28.0,-8.0),[0.16,0.38,0.62,0.86],1.3,1.25,3.05)
    W((28.0,-8.0),(28.0,14.0),[0.25,0.55,0.85],1.3,1.25,3.05)
    W((-20.0,16.0),(-20.0,-12.0),[0.2,0.45,0.72,0.9],1.2,1.25,3.1)
    W((-6.0,16.0),(8.0,14.0),[0.3,0.65],1.2,1.25,3.0)
    for i in range(10):
        u=-18.0+i*2.7; s.box(u-0.12,u+0.12,-12.75,-12.1,3.75,4.0,mat='accent')  # viga ends
    for u in (-16.0,-9.0,-2.0,5.0): s.column(u,-13.1,0.45,3.6,0.14)  # porch posts SE approx
    s.box(-17.0,5.0,-13.5,-12.0,3.6,3.85,mat='roof')  # porch roof
    s.chimney(-17.5,3.5,4.4,5.6,0.85,mat='accent')
    s.band(-20.0,8.0,-12.0,6.0,0.45,0.95,mat='accent',off=0.06)  # sandstone foundation band

    # Stage-5 fix: stepped flat parapet volumes, viga porches SE+SW, canales,
    # grilled casements, 1935 core distinguished from later wings.
    s.walls(-14.0,2.0,-8.0,2.0,4.55,5.35,sides='NESW')  # stepped upper parapet walls
    s.box(-14.25,2.25,-8.25,2.25,5.28,5.52,mat='trim')  # sandstone parapet cap
    s.band(8.0,28.0,-8.0,14.0,3.35,3.68,mat='accent',off=0.07)  # later-wing band
    s.band(-20.0,-6.0,6.0,16.0,0.45,0.95,mat='accent',off=0.06)  # cobble foundation, residence wing
    s.band(8.0,28.0,-8.0,14.0,0.45,0.95,mat='accent',off=0.06)
    for v in (-9.0,-4.0,1.0,6.0):
        s.column(-21.1,v,0.45,3.45,0.14)  # SW porch posts (west face)
    s.box(-21.55,-20.0,-11.0,8.0,3.45,3.72,mat='roof')  # SW porch roof
    for i in range(8):
        v=-10.0+i*2.55; s.box(-21.45,-19.9,v-0.12,v+0.12,3.55,3.78,mat='accent')  # vigas, SW
        u=10.0+i*2.55; s.box(u-0.12,u+0.12,-8.75,-8.1,3.45,3.68,mat='accent')  # vigas, later wing
    for (u,v) in [(-20.0,-12.0),(8.0,-12.0),(28.0,-8.0),(28.0,14.0),(-20.0,16.0)]:
        s.box(u-0.15,u+0.15,v-0.6,v+0.6,4.02,4.28,mat='accent')  # canales
    for u in (-16.64,-11.6,-5.44,0.72,5.2):
        s.box(u-0.05,u+0.05,-12.2,-11.9,1.25,3.15,mat='trim')  # casement grills, core front
        s.box(u-0.62,u+0.62,-12.2,-11.9,2.12,2.28,mat='trim')
        s.box(u-0.72,u+0.72,-12.22,-11.88,1.02,1.24,mat='trim')  # sandstone sills
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Parapet/eave 4.2 m, stepped upper parapet/chimney 5.6 m from photos; Overture height 4.17 m consistent.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
