#!/usr/bin/env python3
"""Deer Park Hotel (108 W. Main St., Newark).
Evidence: NPS Text Sec.7 + Photos 54-55 viewed. 3.5-story U-plan, nine bays at south front, American
common-bond brick, belt course at base of third-floor windows, modified hip roof with continuous
molded cornice + asphalt shingles, four gabled dormers (three south, one north), 6/6 sash 1st+3rd
floors, tall 16/12 sash 2nd floor, centre entrance panelled door/transom/sidelights, parapet
chimneys at ends of original five centre bays, 1-story brick/wood rear addition. Wrap porch + corner
tower removed 1951 -- not modelled. MATCH: top candidate chosen, 'Deer Park Tavern', point-in-
footprint, score 109.4, dist 0, 711.5 m2. Identity confident. Footprint U/stepped north side
modelled as east wing + centre + west wing; anchor unverified.
Frame u at 1 deg from east, v 90 deg CCW; anchor = primary footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. No Mapillary used; NPS photos sufficient."""
import sys
from pathlib import Path
REF="82002341"; NAME='Deer Park Hotel'; GERS="fbe8f602-dada-4a99-ab1e-f411b8c0f34a"
ANG=1; EAVE=10.2; TOTAL=13.4
WALL=[0.62, 0.44, 0.36, 1]; ROOF=[0.34, 0.34, 0.36, 1]; ACCENT=[0.18, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-75.75607395714285, 39.68324281428572)
FOOTPRINTS=[
 {'gersId': 'fbe8f602-dada-4a99-ab1e-f411b8c0f34a', 'version': 2, 'outline': [[-75.7558732, 39.6830983], [-75.7558775, 39.6833638], [-75.756027, 39.6833624], [-75.7560265, 39.6833304], [-75.7560829, 39.6833298], [-75.7560827, 39.6833176], [-75.7561447, 39.683317], [-75.756144, 39.6832722], [-75.756169, 39.683272], [-75.7561681, 39.6832164], [-75.7561936, 39.6832161], [-75.7561919, 39.6831117], [-75.7561811, 39.6830934], [-75.7558732, 39.6830983]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000e000000107bfc3960f052c0023addc36fd743401092054c60f052c099220a7778d7434027f911bf62f052c075a84b6b78d74340331af9bc62f052c06a2edc5e77d74340262488a963f052c0edb0d35977d743409164b1a863f052c0ff637cf376d74340cc62bdac64f052c082e673ee76d7434044c4cda964f052c00ba2a47675d74340f04fa91265f052c0e222f77475d74340d2f1e20e65f052c0a10b8fa273d74340735cd77965f052c0e3cc0aa073d743400200b67265f052c0ea81453470d743409d96694565f052c0858ec29a6fd74340107bfc3960f052c0023addc36fd74340',-75.75607395714285,39.68324281428572)
T,_th=uv_transform(ANG)

def massing(s):
    # u east, v north; south front v=-16.4, nine bays u-9.5..16.9
    s.box(-10.6,17.3,-16.6,13.3,0,0.4,mat='trim')
    s.walls(4.2,17.0,-16.3,13.1,0,10.2)  # east wing (U plan, extends north)
    s.walls(-5.9,4.2,-16.3,8.3,0,10.2)  # original five centre bays
    s.walls(-1.1,4.2,8.3,10.3,0,10.2)  # stepped north strip in footprint (u>-1.1 to v10.3)
    s.walls(-10.4,-5.9,-16.3,3.4,0,10.2)  # west addition wing
    # Stage-5: ONE modified-hip roof, unified eave 10.2 / ridge 13.4, common
    # ridge line v=-4 u-2..11; continuous south slope, hip ends, stepped north
    # slopes falling to each stepped eave -- the U/courtyard notch stays open.
    Q=lambda pts: s.B.roof_quad('roof',*[(s.T(u,v),h) for u,v,h in pts])
    A,B=(-2.0,-4.0,13.4),(11.0,-4.0,13.4)
    Q([(-10.85,-16.75,10.2),(17.45,-16.75,10.2),B,A])                    # south slope
    Q([(-10.85,3.85,10.2),(-10.85,-16.75,10.2),A,A])                     # west hip
    Q([(17.45,-16.75,10.2),(17.45,13.55,10.2),B,B])                      # east hip
    Q([(17.45,13.55,10.2),(3.75,13.55,10.2),(3.75,-4.0,13.4),B])         # east-wing north slope
    Q([(3.75,10.75,10.2),(-1.55,10.75,10.2),(-1.55,-4.0,13.4),(3.75,-4.0,13.4)])  # centre-north slope
    Q([(-1.55,8.75,10.2),(-6.35,8.75,10.2),A,(-1.55,-4.0,13.4)])        # centre north slope
    Q([(-5.45,3.85,10.2),(-10.85,3.85,10.2),A,A])                        # west-wing north slope
    # courtyard notch left open between west-wing and centre north slopes
    s.walls(-8.1,-5.9,3.4,8.3,0,3.8)  # 1-story rear addition in courtyard notch (Photo 55)
    s.roof_shed_v(-8.1,-5.9,3.4,8.3,3.8,4.3,over=0.2)
    s.chimney(-7.0,7.6,3.8,6.4,w=1.1)  # addition's big stack (Photo 55 foreground)
def openings(s):
    W=lambda seg,ts,w,h0,h1,k="rect": [s.win(seg,t,w,h0,h1,k) for t in ts]
    bays=[-8.0+2.9*i for i in range(9)]  # nine south bays
    for u in bays:
        if abs(u-3.6)>0.1: W(((u,-16.35),(u+0.9,-16.35)),[0.5],1.05,0.9,3.1)  # 6/6 first
        W(((u,-16.35),(u+0.9,-16.35)),[0.5],1.05,4.1,6.9)  # tall 16/12 second (6ft8 text)
        W(((u,-16.35),(u+0.9,-16.35)),[0.5],1.0,7.9,9.7)  # 6/6 third
    s.win(((2.9,-16.35),(4.5,-16.35)),0.5,1.6,0.15,3.3,"door")  # centre entrance, transom/sidelights
    # west + east sides, regular bays
    for v in (-13.5,-10.0,-6.5,-3.0,0.5):
        for h0,h1 in ((0.9,3.1),(4.1,6.9),(7.9,9.7)):
            W(((-10.4,v),(-10.4,v+0.9)),[0.5],1.0,h0,h1); W(((17.0,v),(17.0,v+0.9)),[0.5],1.0,h0,h1)
    for v in (4.0,7.5,11.0):  # east wing north part
        for h0,h1 in ((0.9,3.1),(4.1,6.9),(7.9,9.7)): W(((17.0,v),(17.0,v+0.9)),[0.5],1.0,h0,h1)
    for u in (7.0,10.5,14.0):  # north facade east wing (Photo 55)
        for h0,h1 in ((0.9,3.1),(4.1,6.9),(7.9,9.7)): W(((u,13.1),(u+0.9,13.1)),[0.5],1.0,h0,h1)
    # stepped north / courtyard elevations, regular bays (Photo 55)
    for u in (-4.5,-2.5):  # centre north wall v8.3
        for h0,h1 in ((4.1,6.9),(7.9,9.7)): W(((u,8.3),(u+0.9,8.3)),[0.5],1.0,h0,h1)
    for u in (0.2,2.6):  # centre-north strip v10.3
        for h0,h1 in ((0.9,3.1),(4.1,6.9),(7.9,9.7)): W(((u,10.3),(u+0.9,10.3)),[0.5],1.0,h0,h1)
    for v in (9.0,11.5):  # east wing courtyard (west) wall u4.2
        for h0,h1 in ((0.9,3.1),(4.1,6.9),(7.9,9.7)): W(((4.2,v),(4.2,v+0.9)),[0.5],1.0,h0,h1)
    for u in (-9.6,-7.6):  # west wing north wall above rear addition
        for h0,h1 in ((4.1,6.9),(7.9,9.7)): W(((u,3.4),(u+0.9,3.4)),[0.5],1.0,h0,h1)
    # rear addition openings: north door + sash, west sash (Photo 55)
    W(((-8.1,8.3),(-5.9,8.3)),[0.3],0.9,0.9,2.9); W(((-8.1,8.3),(-5.9,8.3)),[0.72],1.0,0.15,2.9,"door")
    for v in (4.6,6.4): W(((-8.1,v),(-8.1,v+0.9)),[0.5],0.85,0.9,2.9)
def refine(s):
    for (u0,u1,v0,v1) in ((4.2,17.0,-16.3,13.1),(-5.9,4.2,-16.3,8.3),(-1.1,4.2,8.3,10.3),(-10.4,-5.9,-16.3,3.4)):
        s.band(u0,u1,v0,v1,7.55,7.85,mat='trim',off=0.1)  # belt course at base of 3rd-floor windows (text)
        s.band(u0,u1,v0,v1,9.9,10.2,mat='trim',off=0.12)  # continuous molded cornice, per U-plan block
    for u in (-2.2,3.6,9.4): s.dormer(u,-12.6,"S",10.7,w=1.35,h=1.7,depth=1.7)  # three south gabled dormers
    s.dormer(10.5,9.6,"N",10.7,w=1.35,h=1.7,depth=1.7)  # one north dormer (text)
    for (u,v) in ((-5.2,-4.0),(3.5,-4.0),(16.2,8.0),(-9.6,-12.0)):
        s.chimney(u,v,11.4,14.2,w=1.0)  # parapet/end chimneys (Photo 54)
    # (stage-5: undocumented entrance canopy removed)
    s.steps(((2.9,-16.35),(4.5,-16.35)),0.5,w=2.4,top=0.45,n=3)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.2 m (3.5 stories), hip ridge 13.4 m from Photo 54; Overture height 4.54 m is not the building height, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
