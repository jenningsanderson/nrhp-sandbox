#!/usr/bin/env python3
"""Trinity Episcopal Church (1108 N. Adams St., Wilmington).
Evidence: NPS Text Section 7 + Photos viewed. Late-19th-c. Gothic Revival after English parish churches: cruciform main body, nave oriented north, rectangular chapel at south end, grayish-white Avondale limestone random coursed rock-faced ashlar, blue-gray Pennsylvania slate gable roof, one-story body, three-story square west tower (1925) with single tall pointed spire + four finials, pointed-arch doors/windows, strip buttresses capped with finials, pinnacles; rectory/parish house adjoining (Photos 1-3).
MATCH: Top candidate exact name, score 49.6, dist 15.4 m, but 1521 m2 footprint is merged church+chapel+parish house/rectory (NumCBldg 2); modelled as church SW + parish range NE within footprint, anchor unverified. Anchor = footprint ring vertex-mean, unverified.
Frame u at 53.8 deg from east, v 90 deg CCW. No procedural generator;
explicit dimensions from evidence above. Uncertainties: Church/parish split within merged footprint inferred from Photos 1-2; spire height from photo proportion; transept/chapel positions regularised."""
import math, sys
from pathlib import Path
REF="84000855"; NAME='Trinity Episcopal Church'; GERS="4c9a7e3e-eae5-4729-a9ab-0de3f324a3aa"
ANG=53.8; EAVE=7.0; TOTAL=29.0
WALL=[0.62, 0.58, 0.52, 1]; ROOF=[0.34, 0.38, 0.44, 1]; ACCENT=[0.18, 0.24, 0.34, 1]; TEXTURE="stone"
ANCHOR=(-75.55484174285714, 39.75021751714286)
FOOTPRINTS=[
 {'gersId': '4c9a7e3e-eae5-4729-a9ab-0de3f324a3aa', 'version': 2, 'outline': [[-75.5548928, 39.7500681], [-75.5547604, 39.7501549], [-75.5545862, 39.7502671], [-75.5545999, 39.7502796], [-75.5545066, 39.7503397], [-75.5545215, 39.7503533], [-75.5544564, 39.7503952], [-75.5545602, 39.7504905], [-75.5545935, 39.750469], [-75.554631, 39.7505034], [-75.5546575, 39.7504864], [-75.5546776, 39.7504732], [-75.5546948, 39.7504887], [-75.5547827, 39.7504311], [-75.5547485, 39.7504002], [-75.5548717, 39.7503195], [-75.5548871, 39.7503334], [-75.5549117, 39.7503173], [-75.5549323, 39.7503038], [-75.5548768, 39.7502538], [-75.5549784, 39.7501871], [-75.5550159, 39.7502209], [-75.5550921, 39.7501709], [-75.5550571, 39.7501393], [-75.555134, 39.7500889], [-75.5551196, 39.7500759], [-75.5551966, 39.7500254], [-75.5550915, 39.7499307], [-75.5550742, 39.7499421], [-75.5549938, 39.7498697], [-75.5549452, 39.7499015], [-75.5549988, 39.7499498], [-75.5549141, 39.7500053], [-75.5548766, 39.7499714], [-75.5548239, 39.750006], [-75.5548928, 39.7500681]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000240000004c32175d83e352c0eda2433b02e043406bc7c33181e352c09237651305e0434007f41d577ee352c0e4e198c008e043405a3794907ee352c0906d742909e04340a21a40097de352c0fa319c210be0434073dbbe477de352c00cf9b1930be04340b543b2367ce352c0a6892df30ce0434072aa10ea7de352c0b6ba9c1210e04340bf44bc757ee352c0b7d4415e0fe04340429605137fe352c0b644d37e10e04340cbbe2b827fe352c0e00b38f00fe04340b9f479d67fe352c022437d810fe04340b8509e1e80e352c03f42830310e04340be384c8f81e352c05e3354200ee043405340daff80e352c0b8f41e1d0de04340763e970483e352c08a0629780ae043403ade2e4583e352c05a0cc3ec0ae04340bdea5cac83e352c0bf8fb4650ae043409fffc30284e352c0428875f409e04340c953fb1983e352c09159075108e04340217f1fc484e352c0c730822106e04340a4d0686185e352c04a230b3d07e0434026f103a186e352c098f49c9905e0434068fa360e86e352c0e078889004e0434073b9c15087e352c0db4bbfe902e0434097d75b1487e352c04602b27c02e043406df6515788e352c0ac1512d500e0434068b27f9e86e352c01962abbafddf43409ef6ef5586e352c060b24c1afedf4340e61eb70485e352c073e1f6bafbdf43409f44df3884e352c055dcb8c5fcdf43406fd4af1985e352c02552e45afedf4340b7e56db683e352c0d0a9752c00e043403494241983e352c0b9f71510ffdf434082621a3c82e352c0e2e6543200e043404c32175d83e352c0eda2433b02e04340",-75.55484174285714,39.75021751714286)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-36,-12,-7,7,0,7); s.roof_gable(-36,-12,-7,7,7,12,axis="u",over=0.4)  # nave
    s.walls(-19,-11,-11,11,0,7); s.roof_gable(-19,-11,-11,11,7,11,axis="v",over=0.4)  # transept
    s.walls(-12,-2,-5,5,0,6); s.roof_gable(-12,-2,-5,5,6,9.5,axis="u",over=0.35)  # chapel/chancel
    s.walls(-37.5,-31.5,1.5,7.5,0,16)  # west tower
    s.pyramid(-34.5,4.5,3.1,3.1,16,18.2,mat="roof")  # broach transition
    s.pyramid(-34.5,4.5,2.05,2.05,18.2,29,mat="roof")  # tall slender spire, Photo 3
    # Parish house/rectory: subordinate 2-storey range physically overlapping/
    # connected to chapel end (not detached barn), steep slate gable per Photos 1-2.
    s.walls(-4,20,-8,4,0,6.0); s.roof_gable(-4,20,-8,4,6.0,9.6,axis="u",over=0.35)
    s.walls(6,11,-10,-8,0,5.6); s.box(5.8,11.2,-10.2,-7.8,5.6,5.85,mat="roof")  # canted-bay block, Photo 2 (regularised)
def openings(s):
    s.win(((-36,-4),(-36,4)),0.5,2.0,0.15,4.2,"gothic")
    s.win(((-36,-4),(-36,4)),0.5,2.6,4.6,9.2,"gothic")
    for v in (-7,7):
        for u in (-32,-27,-22): s.win(((u-1.2,v),(u+1.2,v)),0.5,1.5,1.4,6.0,"gothic")
    for v in (-11,11):
        for u in (-17,-13): s.win(((u-1.2,v),(u+1.2,v)),0.5,1.7,1.4,6.2,"gothic")
    for v in (-5,5):
        for u in (-9,-5): s.win(((u-1,v),(u+1,v)),0.5,1.2,1.3,5.2,"gothic")
    for seg in [((-37.5,1.5),(-31.5,1.5)),((-31.5,7.5),(-37.5,7.5)),((-37.5,7.5),(-37.5,1.5)),((-31.5,1.5),(-31.5,7.5))]:
        s.win(seg,0.5,1.3,11.5,15.2,"gothic")  # belfry lancets
        s.win(seg,0.5,1.0,5.5,9.0,"gothic")
    for v,us in ((-8,(14,18)),(4,(0,5,10,15,18))):
        for u in us:
            for h0,h1 in ((1.3,3.3),(4.0,5.6)): s.win(((u-1.0,v),(u+1.0,v)),0.5,1.35,h0,h1)  # casements w/ dripstones
    for u in (7.2,9.8):  # bay casements, both floors
        for h0,h1 in ((1.3,3.3),(4.0,5.4)): s.win(((u-0.9,-10),(u+0.9,-10)),0.5,1.2,h0,h1)
    s.win(((-3,-8),(0,-8)),0.5,1.35,0.15,3.2,"gothic")  # twin arched parish doors, Photo 2
    s.win(((1,-8),(4,-8)),0.5,1.35,0.15,3.2,"gothic")
    s.win(((20,-4),(20,0)),0.5,1.2,4.2,5.8,"gothic")  # gable-end window
def refine(s):
    for v in (-7,7):
        for u in (-34,-29.5,-24.5,-20):
            s.box(u-0.45,u+0.45,v-0.9 if v<0 else v,v if v<0 else v+0.9,0,4.8,mat="wall")
            s.cone(u,v-0.45 if v<0 else v+0.45,0.5,4.8,6.6,mat="wall",seg=4)  # buttress finials
    for du,dv in ((-3, -3),(3,-3),(-3,3),(3,3)):
        s.cone(-34.5+du,4.5+dv,0.55,16,19.5,mat="wall",seg=4)  # tower finials
    s.chimney(-4,0,8,12.5,w=1.0)
    s.band(-4,20,-8,4,5.75,6.0,mat="trim",off=0.1)
    s.chimney(17,-2,7.5,11.0,w=0.9)  # parish chimney, Photo 1

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'One-story nave eave 7.0/ridge 12.0 m; three-story tower with tall slender spire to 29.0 m from Photos 1,3 proportions; Overture height 9.16 m is below spire, not total. Parish house subordinate eave 6.0/ridge 9.6 m, connected to chapel.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
