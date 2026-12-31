#!/usr/bin/env python3
"""Curtis Mansion (189 W. Main St., Newark).
Evidence: NPS Text Sec.7 + Photos 40-42 viewed. 2.5-story rectangular stone (random coursed, rock-
faced) Richardsonian Romanesque, five-bay facade, cross-gable/broad hip roof with small dormers,
northeast corner tower, semicircular arched entry at southeast corner, projecting cross gable at
south facade with drop pendant/ball finial, wrap-around porch with Doric posts + square balustrade
at northwest corner/west facade. North photo: round-arched tower bay left, half-timbered cross gable
centre, porch right; south photo: stacked bay windows. MATCH REASSIGNED: matches-file top candidate
2108141a SNAP Custom Pizza (score 38.9, dist 1.1 m, 167.6 m2) and neighbours sit ~720 m east of 189
W. Main St. -- the NRHP point (-75.75178,39.68342) is on E. Main, contradicting the nomination
(south side of W. Main between Hillside and Old Oak, 189 W. Main). Chosen ee564a45 'English Language
Institute' v2, 377 m2, at 39.68390,-75.76017: the mansion was acquired in 1992 by UD's English
Language Institute (189 W. Main). Identity confident by name/use/address convergence; footprint
complex (porch/additions/stepped east + SE blocks), anchor unverified.
Frame u at -23 deg from east, v 90 deg CCW; anchor = primary footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. No Mapillary used; NPS photos sufficient."""
import sys
from pathlib import Path
REF="82002339"; NAME='Curtis Mansion'; GERS="ee564a45-4146-44f6-bd28-5dad4a69c640"
ANG=-23; EAVE=7.4; TOTAL=11.2
WALL=[0.52, 0.47, 0.42, 1]; ROOF=[0.3, 0.3, 0.33, 1]; ACCENT=[0.18, 0.2, 0.24, 1]; TEXTURE="ashlar"
ANCHOR=(-75.76024350481927, 39.68399568795181)
FOOTPRINTS=[
 {'gersId': 'ee564a45-4146-44f6-bd28-5dad4a69c640', 'version': 2, 'outline': [[-75.7602124, 39.6838136], [-75.7601423, 39.683788], [-75.7601132, 39.6838399], [-75.7601231, 39.6838432], [-75.7600736, 39.6839315], [-75.7601393, 39.6839535], [-75.7601284, 39.683973], [-75.760167, 39.6839859], [-75.7601402, 39.6840335], [-75.7601931, 39.6840512], [-75.7602149, 39.6840124], [-75.7602293, 39.6840173], [-75.7602301, 39.6840175], [-75.7602309, 39.6840178], [-75.7602317, 39.684018], [-75.7602325, 39.6840182], [-75.7602333, 39.6840184], [-75.7602341, 39.6840186], [-75.7602349, 39.6840188], [-75.7602357, 39.684019], [-75.7602365, 39.6840192], [-75.7602373, 39.6840193], [-75.7602381, 39.6840195], [-75.7602389, 39.6840196], [-75.7602397, 39.6840197], [-75.7602406, 39.6840198], [-75.7602414, 39.6840199], [-75.7602422, 39.68402], [-75.7602431, 39.6840201], [-75.7602439, 39.6840202], [-75.7602447, 39.6840202], [-75.7602456, 39.6840203], [-75.7602464, 39.6840203], [-75.7602472, 39.6840203], [-75.7602481, 39.6840203], [-75.7602489, 39.6840203], [-75.7602498, 39.6840203], [-75.7602506, 39.6840203], [-75.7602514, 39.6840203], [-75.7602523, 39.6840202], [-75.7602531, 39.6840202], [-75.7602539, 39.6840201], [-75.7602548, 39.68402], [-75.7602556, 39.6840199], [-75.7602564, 39.6840198], [-75.7602573, 39.6840197], [-75.7602581, 39.6840196], [-75.7602589, 39.6840194], [-75.7602597, 39.6840193], [-75.7602605, 39.6840191], [-75.7602613, 39.684019], [-75.7602621, 39.6840188], [-75.7602629, 39.6840186], [-75.7602637, 39.6840184], [-75.7602645, 39.6840182], [-75.7602653, 39.684018], [-75.7602661, 39.6840177], [-75.7602669, 39.6840175], [-75.7602676, 39.6840172], [-75.7602684, 39.684017], [-75.7602692, 39.6840167], [-75.7602699, 39.6840164], [-75.7602707, 39.6840161], [-75.7602714, 39.6840158], [-75.7602721, 39.6840155], [-75.7602729, 39.6840152], [-75.7602736, 39.6840148], [-75.7602743, 39.6840145], [-75.760275, 39.6840141], [-75.7602757, 39.6840138], [-75.7602764, 39.6840134], [-75.7602771, 39.684013], [-75.7602777, 39.6840126], [-75.7602784, 39.6840122], [-75.760279, 39.6840118], [-75.7602797, 39.6840114], [-75.7602803, 39.684011], [-75.7602809, 39.6840106], [-75.7603645, 39.6838617], [-75.7603246, 39.6838485], [-75.7603072, 39.6838688], [-75.7602041, 39.6838337], [-75.7602124, 39.6838136]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000053000000e000e951a7f052c0af473c3487d7434099b3e32ba6f052c0d9b27c5d86d7434082d0d5b1a5f052c09719db1088d74340c9db5bdba5f052c0c6cb892c88d7434064a3bd0ba5f052c0249a40118bd74340e1794e1fa6f052c00c3ecdc98bd74340b1b096f1a5f052c06b2c616d8cd74340e61f7d93a6f052c06bb697d98cd74340fed71423a6f052c028efe3688ed7434045c9f500a7f052c010655efd8ed74340a45b655ca7f052c07c07e4b78dd74340813dcb98a7f052c0f9b2fee08dd74340d43b269ca7f052c02332ace28dd74340273a819fa7f052c0e17030e58dd743407b38dca2a7f052c00bf0dde68dd74340ce3637a6a7f052c0346f8be88dd74340213592a9a7f052c05eee38ea8dd743407533edaca7f052c0886de6eb8dd74340c83148b0a7f052c0b1ec93ed8dd743401b30a3b3a7f052c0db6b41ef8dd743406f2efeb6a7f052c005ebeef08dd74340c22c59baa7f052c09aaac5f18dd74340152bb4bda7f052c0c32973f38dd7434069290fc1a7f052c058e949f48dd74340bc276ac4a7f052c0eda820f58dd74340da8530c8a7f052c08268f7f58dd743402d848bcba7f052c01728cef68dd743408082e6cea7f052c0abe7a4f78dd743409ee0acd2a7f052c040a77bf88dd74340f2de07d6a7f052c0d56652f98dd7434045dd62d9a7f052c0d56652f98dd74340633b29dda7f052c06a2629fa8dd74340b63984e0a7f052c06a2629fa8dd743400938dfe3a7f052c06a2629fa8dd743402796a5e7a7f052c06a2629fa8dd743407a9400eba7f052c06a2629fa8dd7434098f2c6eea7f052c06a2629fa8dd74340ecf021f2a7f052c06a2629fa8dd743403fef7cf5a7f052c06a2629fa8dd743405d4d43f9a7f052c0d56652f98dd74340b04b9efca7f052c0d56652f98dd74340034af9ffa7f052c040a77bf88dd7434021a8bf03a8f052c0abe7a4f78dd7434074a61a07a8f052c01728cef68dd74340c8a4750aa8f052c08268f7f58dd74340e6023c0ea8f052c0eda820f58dd7434039019711a8f052c058e949f48dd743408cfff114a8f052c02e6a9cf28dd74340e0fd4c18a8f052c09aaac5f18dd7434033fca71ba8f052c0702b18f08dd7434086fa021fa8f052c0db6b41ef8dd74340daf85d22a8f052c0b1ec93ed8dd743402df7b825a8f052c0886de6eb8dd7434080f51329a8f052c05eee38ea8dd74340d4f36e2ca8f052c0346f8be88dd7434027f2c92fa8f052c00bf0dde68dd743407af02433a8f052c04cb159e48dd74340ceee7f36a8f052c02332ace28dd74340578d6f39a8f052c064f327e08dd74340aa8bca3ca8f052c03a747ade8dd74340fd892540a8f052c07c35f6db8dd7434086281543a8f052c0bdf671d98dd74340da267046a8f052c0ffb7edd68dd7434062c55f49a8f052c0407969d48dd74340eb634f4ca8f052c0823ae5d18dd743403f62aa4fa8f052c0c3fb60cf8dd74340c8009a52a8f052c070fd05cc8dd74340519f8955a8f052c0b2be81c98dd74340d93d7958a8f052c05ec026c68dd7434062dc685ba8f052c0a081a2c38dd74340eb7a585ea8f052c04c8347c08dd7434074194861a8f052c0f984ecbc8dd743403358cc63a8f052c0a68691b98dd74340bcf6bb66a8f052c0528836b68dd743407a354069a8f052c0ff89dbb28dd7434003d42f6ca8f052c0ac8b80af8dd74340c212b46ea8f052c0588d25ac8dd7434080513871a8f052c0058fcaa88dd743408522ddcfa9f052c0553ebac788d7434009d68228a9f052c09775ff5888d7434074ba87dfa8f052c09c60490389d743403ff2182fa7f052c08bb3d8dc87d74340e000e951a7f052c0af473c3487d74340',-75.76024350481927,39.68399568795181)
T,_th=uv_transform(ANG)

def massing(s):
    # u ESE along W. Main facade, v NNE to street. Main stone block + stepped east/SE blocks in footprint
    s.box(-4.0,10.3,-15.4,2.9,0,0.4,mat='trim')
    s.walls(-3.8,10.1,-15.2,1.6,0,7.4,sides="NW")  # main 2.5-story stone block
    for v0,v1 in ((-15.2,-9.0),(-9.0,-3.0),(-3.0,1.6)): s.seg((10.1,v0),(10.1,v1),0,7.4)  # east wall in bays
    for u0,u1 in ((-3.8,1.0),(1.0,6.0),(6.0,10.1)): s.seg((u1,-15.2),(u0,-15.2),0,7.4)  # south wall in bays
    s.roof_hip(-3.8,10.1,-15.2,1.6,7.4,11.0,inset=5.5,over=0.5)  # broad hip roof
    s.walls(1.6,6.5,1.6,7.3,0,7.4)  # projecting north cross-gable bay / NE tower block in footprint
    s.roof_gable(1.6,6.5,1.6,7.3,7.4,10.6,axis="v",over=0.4)
    s.cyl(-1.2,1.2,2.7,0,8.2,mat='wall',seg=14)  # round NW tower bay (arc in footprint, Photo 40 left)
    s.cone(-1.2,1.2,3.0,8.2,11.2,mat='roof',seg=14)
    # Stage-5: east/SE stepped footprint areas are low 1-story porch/addition
    # masses, subordinate to the 2.5-story mansion (Photos 40-42), not annexes.
    s.walls(10.1,16.2,-11.5,-0.8,0,3.4)  # east 1-story porch/addition area
    s.roof_shed_u(10.1,16.2,-11.5,-0.8,4.3,3.4,over=0.35)  # low shed roof falling east
    s.walls(10.1,17.0,-17.7,-11.5,0,3.6)  # SE 1-story addition, arched entry corner
    s.roof_hip(10.1,17.0,-17.7,-11.5,3.6,5.0,inset=2.6,over=0.35)  # low hip cap only
def openings(s):
    W=lambda seg,ts,w,h0,h1,k="rect": [s.win(seg,t,w,h0,h1,k) for t in ts]
    # north facade (v=1.6, five bays) + cross-gable bay front (v=7.3)
    W(((-3.8,1.6),(10.1,1.6)),[0.62,0.78,0.93],1.1,1.0,3.2,"arch"); W(((-3.8,1.6),(10.1,1.6)),[0.62,0.78,0.93],1.0,4.2,6.6)
    W(((1.6,7.3),(6.5,7.3)),[0.3,0.5,0.7],0.95,1.0,3.4,"arch"); W(((1.6,7.3),(6.5,7.3)),[0.5],1.6,4.3,6.9)  # triple ground, paired upper (Photo 40)
    W(((1.6,7.3),(6.5,7.3)),[0.5],0.8,7.8,9.3)  # gable window
    s.win(((-3.8,-1.2),(-3.8,2.0)),0.5,1.8,0.15,3.6,"arch")  # great semicircular arch, tower/porch (Photo 40)
    # west facade under wrap porch + south facade stacked bays (Photo 42)
    W(((-3.8,-15.2),(-3.8,1.6)),[0.25,0.5,0.75],1.0,1.0,3.2); W(((-3.8,-15.2),(-3.8,1.6)),[0.25,0.5,0.75],1.0,4.2,6.6)
    for cu in (0.5,4.5):
        s.box(cu-1.3,cu+1.3,-16.1,-15.2,0.4,6.8,mat='wall')  # stacked bay windows, south
        W(((cu-1.3,-16.1),(cu+1.3,-16.1)),[0.5],1.5,1.0,3.2); W(((cu-1.3,-16.1),(cu+1.3,-16.1)),[0.5],1.5,4.2,6.4)
    W(((-3.8,-15.2),(10.1,-15.2)),[0.12,0.85],1.0,1.0,3.2); W(((-3.8,-15.2),(10.1,-15.2)),[0.12,0.5,0.85],1.0,4.2,6.6)
    s.win(((17.0,-17.7),(17.0,-11.5)),0.35,1.7,0.15,3.2,"arch")  # semicircular arched SE entry
    W(((10.1,-17.7),(17.0,-17.7)),[0.3,0.55,0.8],1.0,0.9,2.9)  # 1-story SE addition, regular ground sash only
    W(((16.2,-11.5),(16.2,-0.8)),[0.22,0.5,0.78],1.0,0.9,2.8)  # east porch/addition ground sash
    W(((10.1,-0.8),(16.2,-0.8)),[0.35,0.7],1.0,0.9,2.8)
    # main-block east wall now reads above the low additions: regular upper sash
    W(((10.1,-11.5),(10.1,-0.8)),[0.25,0.55,0.85],1.0,4.2,6.6)
    for cv in (-8.8,-5.6,-2.4): s.box(10.02,10.24,cv-0.5,cv+0.5,4.2,6.6,mat='accent')  # proud sash, reads over low addition
    W(((6.5,1.6),(6.5,7.3)),[0.35,0.7],0.95,1.0,3.2); W(((6.5,1.6),(6.5,7.3)),[0.35,0.7],0.95,4.2,6.6)  # cross-gable east flank
    # tower identity: arched sash up the round NW tower (Photo 40)
    s.win(((-2.4,2.2),(0.0,2.2)),0.5,0.9,4.3,6.7,"arch"); s.win(((-2.4,2.2),(0.0,2.2)),0.5,0.8,1.0,3.1,"arch")
def refine(s):
    # wrap-around porch NW corner + west facade: shed roof on Doric posts, square balustrade
    s.roof_shed_u(-6.2,-3.8,-14.5,2.2,3.5,4.1,over=0.15)
    for v in (-13.5,-9.5,-5.5,-1.5,1.8): s.column(-5.9,v,0.4,3.5,0.13)
    s.rail(((-5.9,-14.5),(-5.9,2.2)),0.45,1.35,n=14)
    s.box(-6.2,-3.8,-14.8,2.5,0,0.4,mat='trim')
    # dormers on hip roof (text: several small dormers; Photos 40-41)
    for u in (-0.5,7.5): s.dormer(u,-2.2,"N",7.9,w=1.1,h=1.3,depth=1.4)
    for u in (0.5,7.0): s.dormer(u,-11.6,"S",7.9,w=1.1,h=1.3,depth=1.4)
    s.chimney(8.6,-6.0,8.0,12.0,w=1.1); s.chimney(-2.6,-11.0,8.0,11.6,w=1.0)  # tall stone chimneys, Photos 40-41
    s.band(-3.8,10.1,-15.2,1.6,7.05,7.4,mat='trim',off=0.1)  # eave course
    s.column(4.05,7.55,9.6,10.7,0.07)  # drop pendant / ball finial line at cross-gable ridge (text)
    # half-timbered cross-gable face (Photo 40): cream verticals + rail on gable triangle
    for u in (2.5,4.05,5.6): s.box(u-0.08,u+0.08,7.3,7.46,7.4,9.35,mat='trim')
    s.box(1.9,6.2,7.3,7.46,8.25,8.42,mat='trim')
    s.band(-3.8,10.1,-15.2,1.6,3.55,3.8,mat='trim',off=0.08)  # string course tying five-bay main block
    s.steps(((17.0,-17.7),(17.0,-11.5)),0.35,w=2.2,top=0.45,n=3)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4 m (2.5 stories), ridge/tower 11.2 m from Photos 40-42 proportions; Overture height 5.29 m is below eave, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
