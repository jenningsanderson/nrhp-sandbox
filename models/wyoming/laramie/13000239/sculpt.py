#!/usr/bin/env python3
"""Cheyenne Veterans Administration Hospital Historic District,
2360 Pershing Blvd., Cheyenne (13000239). COMPLEX-PARTIAL model.
Evidence: NPS nomination Section 7 (summary, campus description, and
individual resources 1, 1C/45, 1CA, 4) + embedded Photos 1-7 viewed
2026-12-31 (approach to 1C/45+1, facade of Resource 1, facade of 1C/45,
rear elevations, maintenance group). District: 15 contributing buildings
(+1 structure, 1 object) of 17 contributing resources, Mission/Spanish
Colonial Revival, tapestry brick, low-pitched hipped Spanish-tile roofs,
overhanging eaves with exposed rafter tails, arched openings, rusticated
stone water tables/string courses/sills, balconies. MODELLED (principal
defensible buildings inside the matched footprint): Resource 1 main
building (1932) -- three-story main block facing south, four-story
central facade projection with segmental-arch entry, stone balconet,
oculus, five-story pyramidal-roofed tower at its eastern corner, shed-
roof balconies, second facade projection west, two perpendicular rear
wings (east 3/2-story, west 1940 gable), pair of two-story diagonal
wings from the east end with one-story clipped-gable projection; and
Resource 1C south addition (1958, two-story, Spanish-tile hip, twelve-bay
east facade, recessed segmental-arch entry, balconet) with Resource 45
(1981, one-story, truncated hip, north arcade) and the connecting hyphen.
NOT MODELLED: the noncontributing 1990 clinical addition (1CA) that
fills the western part of the merged footprint, and all other
contributing resources outside this footprint (nurses'/staff/officer's/
manager's quarters Resources 4-8, maintenance/utility 11-13/19, garages
18/20/25/26, greenhouse 28, flag pole 15) -- labelled complex-partial,
not a district-complete model.
Match: top candidate is a single merged 13,492.6 m2 footprint
(point-in-footprint, polygon-overlap 1.00) spanning main building +
south addition + noncontributing clinical addition; footprintProblem:
merged-complex-partial (checked -- identity of the principal buildings
inside it is firm from Section 7 + photos, but the polygon is not one
building and the model deliberately does not fill its western clinical-
addition portion). Frame u east / v north (ANG 0, this campus is
cardinal, unlike the rotated downtown grid); main facade faces south
(v-min). Origin = footprint ring vertex-mean, never NRHP point.
Stage 1 massing, 2 openings, 3 materials; candidate = stage 3. No
generator, no photo textures, no Mapillary. Pending judge."""
FOOTPRINTS=[{'gersId': '5a3dbca9-eab1-41ec-bd42-77d17e59f6e3', 'version': 4, 'outline': [[-104.7846987, 41.1483793], [-104.7847723, 41.1483235], [-104.7848377, 41.1483237], [-104.7848372, 41.1484129], [-104.7850556, 41.1484137], [-104.7850548, 41.148543], [-104.7850239, 41.1485428], [-104.7850236, 41.1485982], [-104.7850545, 41.1485983], [-104.7850544, 41.1486086], [-104.7851146, 41.1486088], [-104.7851144, 41.1486444], [-104.7851677, 41.1486446], [-104.7851679, 41.148609], [-104.7852443, 41.1486093], [-104.7852461, 41.1483251], [-104.7854485, 41.1483258], [-104.7854465, 41.1486658], [-104.7855927, 41.1486663], [-104.7855946, 41.1483521], [-104.785587, 41.1483521], [-104.7855872, 41.148327], [-104.7858801, 41.148328], [-104.7858802, 41.1483128], [-104.7859472, 41.1483131], [-104.7859462, 41.1484832], [-104.7859302, 41.1484831], [-104.78593, 41.1485221], [-104.7858708, 41.1485219], [-104.7858698, 41.1486767], [-104.7859707, 41.148677], [-104.7859704, 41.1487287], [-104.7860517, 41.1487289], [-104.7861429, 41.1487293], [-104.7861437, 41.1486033], [-104.7864987, 41.1486045], [-104.7864997, 41.1484405], [-104.7868177, 41.1484416], [-104.7868186, 41.1482913], [-104.786925, 41.1482917], [-104.7869253, 41.1482519], [-104.7869047, 41.1482518], [-104.7869048, 41.1482386], [-104.7872791, 41.1482399], [-104.787281, 41.1479288], [-104.7860669, 41.1479246], [-104.786067, 41.1479049], [-104.7861602, 41.1478262], [-104.7861552, 41.1477765], [-104.7860866, 41.1477768], [-104.7859996, 41.1478504], [-104.7859507, 41.1478502], [-104.7859483, 41.1482435], [-104.7858806, 41.1482433], [-104.7858807, 41.148224], [-104.7855878, 41.148223], [-104.7855881, 41.1481774], [-104.7856976, 41.1481778], [-104.7856982, 41.1480744], [-104.7855377, 41.1480738], [-104.7855382, 41.1480038], [-104.7858402, 41.1480048], [-104.785841, 41.147875], [-104.7856251, 41.1478742], [-104.7856261, 41.147707], [-104.785847, 41.1477078], [-104.7858474, 41.1476457], [-104.7859996, 41.1476463], [-104.7860012, 41.1473701], [-104.7856528, 41.1473689], [-104.7854972, 41.1474577], [-104.7854965, 41.1475724], [-104.785469, 41.1475723], [-104.7854516, 41.1475722], [-104.785449, 41.1480035], [-104.7855052, 41.1480037], [-104.7855048, 41.1480737], [-104.7854501, 41.1480735], [-104.7854492, 41.1482112], [-104.7852435, 41.1482105], [-104.7852437, 41.1481804], [-104.7848643, 41.1481791], [-104.7848221, 41.1481476], [-104.7847861, 41.148175], [-104.7846132, 41.1480346], [-104.7846278, 41.1480187], [-104.7843998, 41.1479172], [-104.7843944, 41.1479238], [-104.7842415, 41.1478561], [-104.7841691, 41.147945], [-104.7842905, 41.148], [-104.7842637, 41.1480339], [-104.7842754, 41.1480399], [-104.7841549, 41.1481265], [-104.7841631, 41.1481318], [-104.7840856, 41.1481889], [-104.7841306, 41.1482222], [-104.7841131, 41.1482363], [-104.7841956, 41.1482934], [-104.7842097, 41.1482828], [-104.7842529, 41.1483141], [-104.784329, 41.1482591], [-104.7843334, 41.1482628], [-104.7844109, 41.1482055], [-104.7844243, 41.1482144], [-104.784499, 41.1481545], [-104.7845181, 41.1481679], [-104.7845488, 41.1481412], [-104.7846879, 41.1482485], [-104.7846064, 41.1483104], [-104.7846987, 41.1483793]]}]
REF="13000239"; NAME="Cheyenne Veterans Administration Hospital Historic District"
GERS="5a3dbca9-eab1-41ec-bd42-77d17e59f6e3"
ANG=0; EAVE=11.0; TOTAL=21.0
WALL=[0.80, 0.54, 0.42, 1]; ROOF=[0.70, 0.38, 0.24, 1]; ACCENT=[0.20, 0.26, 0.32, 1]
TEXTURE="brick"
HEIGHT_NOTE="Main building three stories, eave 11.0 m estimated from photos; four-story facade projection approx 14.5 m, five-story pyramidal tower 21.0 m; south addition two stories, Resource 45 one story. No footprint height in matches."
ANCHOR=(-104.7853946, 41.1481952)
WKB="0103000000010000006f000000ae6de58038325ac0a273c817fe924440a1d398b539325ac037ddb243fc924440be8ae7c73a325ac0615c6045fc924440caabcec53a325ac0fae6a331ff924440abe2d7593e325ac0a1e35938ff92444057e47c563e325ac05d86ff74039344400445e2d43d325ac03407527303934440a525a0d33d325ac04b9f0c4405934440f8c43a553e325ac0e05ee344059344402e65cf543e325ac0c2734a9b059344402da74e513f325ac0ebf2f79c0593444098e777503f325ac0e55d9ac7069344400958063040325ac00edd47c9069344409e17dd3040325ac01572a59e05934440b5f74e7141325ac0d3b029a105934440f0b3db7841325ac085d61e51fc9244404e0cc9c944325ac09713fe56fc9244407e9065c144325ac050841e7b079344407c9e9a2647325ac03842507f0793444082ba922e47325ac07ee59c33fd9244406b4ab20e47325ac07ee59c33fd924440ff09890f47325ac0910e0f61fc924440f1040cdc4b325ac0618a7269fc924440bb6477dc4b325ac002caf0e9fb9244407f187cf54c325ac0c10875ecfb924440975a4af14c325ac0b2005c7f01934440147c2eae4c325ac01d41857e019344407fbc57ad4c325ac0db1dadc50293444068380ab54b325ac0b19effc302934440807ad8b04b325ac0af168ed6079344404f070d584d325ac06d5512d907934440f0e7ca564d325ac0013dc38a09934440c61dcaab4e325ac02bbc708c09934440e35e4f2a50325ac07ebacb8f09934440365daa2d50325ac0f1c9d46e059344402db6a4fe55325ac0ebc4e578059344401574d60256325ac071732a19009344407e5aa0385b325ac0d6ae6422009344409cb8663c5b325ac002e49535fb924440e8d9acfa5c325ac056e2f038fb92444047f9eefb5c325ac0f10813ebf992444065e487a55c325ac05c493ceaf99244403044f3a55c325ac09e80817bf9924440c2d4e0c762325ac02d3b6986f9924440c7f0d8cf62325ac07a11b754ef924440f5fd8aeb4e325ac00fa37b31ef924440c05df6eb4e325ac086353a8cee924440ad1adf7250325ac0f83e0bf8eb9244402465e65d50325ac0054f2157ea924440bab42b3e4f325ac0c48da559ea924440d22a44d14d325ac0ab590cc3ec9244402c312a044d325ac081da5ec1ec924440323619fa4c325ac01b2c9ca4f9924440e5e324de4b325ac0f1aceea2f9924440b04390de4b325ac0bc3d0801f9924440be480d1247325ac0ecc1a4f8f89244401d684f1347325ac0cf801f7af7924440ed2296de48325ac0227f7a7df7924440ab611ae148325ac0faaf181af49244409bd1ea3f46325ac07d321015f49244408fb0034246325ac08457dcc9f192444074b8b1344b325ac055d33fd2f1924440c8b60c384b325ac0b0726891ed924440acda7fae47325ac00976b28aed9244409498b1b247325ac0f4311f10e8924440392a37514b325ac09b2ed516e892444062a9e4524b325ac09072e60de6924440d22a44d14d325ac00df0ee12e69244407927fad74d325ac042f4ff05dd924440b180ae2248325ac047f9eefbdc9244405f460c9645325ac08d85d7e4df924440d6a71c9345325ac068e503a7e392444066c1c41f45325ac0d3252da6e3924440d1a5c9d644325ac03e6656a5e392444042ebe1cb44325ac0c61858c7f1924440a1359ab745325ac0ef9705c9f192444077b6ecb545325ac0e8723914f4924440f5087fd044325ac0bff38b12f4924440d7aab8cc44325ac05173a895f892444062f9f36d41325ac03f36c98ff8924440f6b8ca6e41325ac040f44993f7924440111379373b325ac0b1396288f7924440652b79863a325ac08e7d2480f6924440bf767aef39325ac0db8afd65f7924440a280481a37325ac096d63accf29244401322855737325ac025d9d946f29244404bff379b33325ac0094268f3ee92444098ca918433325ac068a6c52aef9244409faa420331325ac0ce01ddf2ec92444029c297d32f325ac0a94d9cdcef9244401004c8d031325ac06de7fba9f192444028bc5f6031325ac084995bc6f2924440ab83729131325ac06680b0f8f2924440e29f08982f325ac0e19524cff5924440b84e6dba2f325ac0b23f9afbf5924440ee505e752e325ac0ab9097daf7924440beb21c322f325ac045c5eef1f89244405f37b6e82e325ac03f4a3668f9924440b2eabd4230325ac0389b3347fb9244402fade17d30325ac0974748eefa924440c352133331325ac09184d8f4fb9244407b13437232325ac0cdea7827fa924440458ab78432325ac0509b8246fa9244400f88c6c933325ac02ecbd765f892444003acfa0134325ac0ec6580b0f8924440a92f4b3b35325ac0ab2006baf6924440afa7678b35325ac093686e2af79244406d872b0c36325ac05898744af69244404804995338325ac02d978dcef9924440de0ec3fd36325ac00ed4ced5fb924440ae6de58038325ac0a273c817fe924440"

import sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def frange(a,b,st):
    x=a
    while x<b: yield x; x+=st
def Wv(s,u,v,w,h0,h1,out=1,kind="rect",mat="accent"):
    seg=((u+w/2,v),(u-w/2,v)) if out>0 else ((u-w/2,v),(u+w/2,v))
    s.win(seg,0.5,w,h0,h1,kind,mat=mat)
def Wu(s,u,v,w,h0,h1,out=1,kind="rect",mat="accent"):
    seg=((u,v+w/2),(u,v-w/2)) if out>0 else ((u,v-w/2),(u,v+w/2))
    s.win(seg,0.5,w,h0,h1,kind,mat=mat)

MAIN=(-44,44,14,36); PROJ=(8,24,4,15); TOWER=(20,28,6,15); WEST=(-46,-34,5,36)
REAR_E=(12,28,36,52); REAR_W=(-40,-16,36,53); ADD=(-38,-5,-54,-21); R45=(-51,-5,-91,-54)
DIAG=[(42,16),(66,4),(94,-12),(102,-26),(90,-36),(58,-12),(42,0)]
def blk(s,r,h,roof=None,inset=6):
    s.prism([(r[0],r[2]),(r[1],r[2]),(r[1],r[3]),(r[0],r[3])],0,h,mat="wall",cap=None if roof else "roof")
    if roof: s.roof_hip(r[0],r[1],r[2],r[3],h,roof,inset,over=0.55)
def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    # Stage 1: Resource 1 main block + facade projection + tower + west
    # projection + rear wings + diagonal east wings; 1C/45 + hyphen.
    blk(s,MAIN,11.0,roof=14.2,inset=8)
    blk(s,PROJ,14.5,roof=17.2,inset=5)
    blk(s,TOWER,18.0); s.pyramid(24,10.5,4.6,5.1,18.0,21.0,mat="roof")
    blk(s,WEST,11.0,roof=14.0,inset=5)
    blk(s,REAR_E,11.0,roof=14.0,inset=6)
    blk(s,REAR_W,11.0); s.roof_gable(REAR_W[0],REAR_W[1],REAR_W[2],REAR_W[3],11.0,14.4,axis="v",over=0.55)
    s.prism(DIAG,0,7.2,mat="wall",cap="roof")
    s.prism([(88,-36),(102,-26),(94,-14),(84,-24)],0,4.2,mat="wall",cap="roof")
    blk(s,ADD,7.6,roof=10.4,inset=7)
    blk(s,R45,4.6,roof=6.8,inset=8)
    s.prism([(-37,-21),(-25,-21),(-25,5),(-37,5)],0,7.2,mat="wall",cap="roof")
    if stage<2: return s
    # Stage 2: main south facade window rhythm, entry arch, balconet,
    # oculus, shed-roof balconies; tower arched openings.
    for x in range(-40,44,4):
        if 6<x<30: continue
        for h0,h1 in [(1.6,3.8),(5.4,7.6),(8.6,10.4)]: Wv(s,x,14,1.3,h0,h1,out=-1)
    Wv(s,14,4,3.4,0.2,4.2,out=-1,kind="arch")
    for x in (10.5,17.5): Wv(s,x,4,1.4,1.4,3.8,out=-1,kind="arch")
    s.box(10.5,17.5,3.2,4.1,4.9,5.35,"trim"); s.rail(((10.6,3.35),(17.4,3.35)),5.35,6.2,n=10)
    for x in (11,14,17): Wv(s,x,4,1.2,5.6,8.2,out=-1)
    Wv(s,14,4,1.5,11.2,12.7,out=-1,kind="disc")
    s.box(-32,7,12.9,14.1,5.0,5.45,"trim"); s.box(25,43,12.9,14.1,5.0,5.45,"trim")
    for h0 in (3.0,6.5,10.0,13.5):
        Wv(s,24,6,1.5,h0,h0+2.2,out=-1,kind="arch")
        Wu(s,28,10.5,1.5,h0,h0+2.2,out=1,kind="arch")
    for y in range(18,34,4):
        Wu(s,44,y,1.3,5.4,7.6,out=1); Wu(s,-46,y,1.3,5.4,7.6,out=-1)
    for x in frange(-36,26,4.5): Wv(s,x,52,1.3,5.4,7.6,out=1)
    # 1C east facade (twelve bays, recessed arch entry, balconet), 45.
    for y in frange(-50,-23,3.4):
        if abs(y+37)<3: continue
        Wu(s,-5,y,1.3,1.5,3.6,out=1); Wu(s,-5,y,1.3,4.8,6.9,out=1)
    Wu(s,-5,-37,2.6,0.2,3.9,out=1,kind="arch")
    s.box(-4.9,-4.1,-39.5,-34.5,4.35,4.75,"trim")
    for y in frange(-86,-58,4.2): Wu(s,-5,y,1.4,1.4,3.5,out=1)
    for x in frange(-46,-8,4.5): Wv(s,x,-91,1.4,1.4,3.5,out=-1)
    for x in frange(-46,-8,4.5): Wv(s,x,-54,1.6,0.6,3.8,out=1,kind="arch")
    if stage<3: return s
    # Stage 3: rusticated stone water tables/string courses, eave
    # brackets (rafter tails), chimneys.
    for r,h in [(MAIN,11.0),(PROJ,14.5),(WEST,11.0),(ADD,7.6),(R45,4.6)]:
        s.band(r[0],r[1],r[2],r[3],0,0.95,mat="trim",off=0.12)
        s.band(r[0],r[1],r[2],r[3],4.55,4.9,mat="trim",off=0.1)
        s.brackets(((r[1],r[2]-0.35),(r[0],r[2]-0.35)),h-0.15,n=max(6,int((r[1]-r[0])/2.2)))
    s.chimney(-20,25,12.5,15.6,w=1.1,mat="wall")
    s.chimney(30,25,12.5,15.6,w=1.1,mat="wall")
    s.chimney(-22,-38,9.0,11.8,w=1.0,mat="wall")
    if stage<5: return s
    # Stage 5 fix (judge 2.2, complex-partial): restore the principal
    # group only -- Resources 1 + 1C/45. No footprints invented for
    # the other contributing buildings; the western clinical-addition
    # area of the merged footprint stays empty by design.
    # Real low-pitched hipped Spanish-tile roofs: steeper pitch than
    # stage 1, 1.1 m overhanging eaves, pale eave fascia and rafter
    # tails (brackets) under the south/east eaves.
    for r,eave,ridge,inset in [(MAIN,10.85,14.7,9),(PROJ,14.35,17.6,4.5),
            (WEST,10.85,14.3,9),(REAR_E,10.85,14.3,6),
            (ADD,7.45,10.9,11),(R45,4.45,7.4,13)]:
        s.roof_hip(r[0],r[1],r[2],r[3],eave,ridge,inset,over=1.1)
        s.band(r[0],r[1],r[2],r[3],eave-0.42,eave-0.05,mat="trim",off=1.02)
        s.brackets(((r[1],r[2]-0.75),(r[0],r[2]-0.75)),eave-0.1,
                   n=max(8,int((r[1]-r[0])/2.0)))
        s.brackets(((r[1]+0.75,r[3]),(r[1]+0.75,r[2])),eave-0.1,
                   n=max(6,int((r[3]-r[2])/2.0)))
    s.roof_gable(REAR_W[0],REAR_W[1],REAR_W[2],REAR_W[3],10.85,14.9,axis="v",over=1.0)
    # Diagonal east wings: hipped tile roof over the diagonal prism,
    # ridge along the wing axis, eaves overhanging the prism outline.
    def P3(u,v,h):
        x,y=s.T(u,v); return [x,h,-y]
    ridge=[(50,7,10.6),(92,-21,10.6)]
    eave_pts=[(41,17),(67,3),(95,-13),(104,-27),(91,-38),(57,-13),(41,-1)]
    for i in range(len(eave_pts)):
        a=eave_pts[i]; b=eave_pts[(i+1)%len(eave_pts)]
        r=ridge[0] if (a[0]+b[0])/2<72 else ridge[1]
        s.B.g.triangle("roof",P3(a[0],a[1],7.05),P3(b[0],b[1],7.05),P3(*r))
    s.B.g.quad("roof",P3(50,7,10.6),P3(92,-21,10.6),P3(92,-21,10.6),P3(50,7,10.6))
    s.prism([(87,-37),(103,-26),(95,-13),(83,-24)],4.05,4.35,mat="trim",cap="roof")
    # Five-story tower to full prominence: wider pyramidal tile roof
    # with overhang, stone string courses, large arched openings.
    s.pyramid(24,10.5,5.7,5.7,17.15,21.0,mat="roof")
    s.band(20,28,6,15,16.7,17.2,mat="trim",off=0.85)
    for h in (4.55,8.1,11.65,15.2):
        s.band(20,28,6,15,h,h+0.35,mat="trim",off=0.14)
    for h0 in (2.6,6.2,9.8,13.4):
        s.box(23.15,24.85,5.55,5.95,h0,h0+2.5,"accent")
        s.box(27.95,28.35,9.65,11.35,h0,h0+2.5,"accent")
    # Resource 1 south facade: legible three-story window rhythm with
    # stone sills, segmental-arch entry, balconet, oculus, balconies.
    for x in range(-40,44,4):
        if 6<x<30: continue
        for h0,h1 in [(1.55,3.85),(5.35,7.65),(8.55,10.35)]:
            s.box(x-0.78,x+0.78,13.58,13.98,h0,h1,"accent")
            s.box(x-0.95,x+0.95,13.52,13.98,h0-0.18,h0,"trim")
    s.box(11.6,18.4,3.55,4.0,0,4.95,"trim")
    s.box(12.5,17.5,3.38,3.62,0.08,4.45,"accent")
    s.box(12.5,17.5,3.3,3.45,3.7,4.45,"trim")
    for x in (10.2,19.8):
        s.box(x-0.8,x+0.8,3.58,3.98,1.35,3.9,"accent")
    s.box(10.2,19.8,2.95,4.05,4.95,5.4,"trim")
    s.rail(((10.4,3.1),(19.6,3.1)),5.4,6.3,n=14)
    for x in (11,14,17):
        s.box(x-0.68,x+0.68,3.58,3.98,5.7,8.35,"accent")
    Wv(s,14,3.85,2.3,11.0,13.3,out=-1,kind="disc",mat="accent")
    s.box(-32,7,12.75,14.05,5.0,5.5,"trim")
    s.box(25,43,12.75,14.05,5.0,5.5,"trim")
    s.rail(((-31.8,12.9),(6.8,12.9)),5.5,6.35,n=24)
    s.rail(((25.2,12.9),(42.8,12.9)),5.5,6.35,n=12)
    for r in (MAIN,PROJ,WEST,ADD,R45):
        s.band(r[0],r[1],r[2],r[3],0,1.0,mat="trim",off=0.18)
        s.band(r[0],r[1],r[2],r[3],4.5,4.92,mat="trim",off=0.16)
    # 1C twelve-bay east facade with recessed arch entry + balconet;
    # Resource 45 east/south windows and north arcade arches.
    for i in range(12):
        y=-51.5+i*2.72
        if abs(y+37)<2.2: continue
        for h0,h1 in [(1.45,3.65),(4.75,6.95)]:
            s.box(-5.02,-4.62,y-0.72,y+0.72,h0,h1,"accent")
            s.box(-5.02,-4.58,y-0.88,y+0.88,h0-0.17,h0,"trim")
    s.box(-5.05,-4.6,-39.6,-34.4,0,4.35,"trim")
    s.box(-4.72,-4.38,-38.7,-35.3,0.08,3.95,"accent")
    s.box(-4.95,-4.05,-40.0,-34.0,4.4,4.82,"trim")
    s.rail(((-4.2,-39.8),(-4.2,-34.2)),4.82,5.65,n=9)
    for y in frange(-86,-58,4.0):
        s.box(-5.02,-4.62,y-0.78,y+0.78,1.35,3.55,"accent")
    for x in frange(-46,-8,4.2):
        s.box(x-0.78,x+0.78,-91.42,-91.02,1.35,3.55,"accent")
        s.box(x-0.9,x+0.9,-54.02,-53.58,0.55,3.85,"accent")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,HEIGHT_NOTE)
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    # Final script builds the stage-5 candidate only; rounds/stage-1..3
    # on disk are the judged rounds and are not rewritten.
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
