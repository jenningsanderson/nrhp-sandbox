#!/usr/bin/env python3
"""Pierce County Courthouse (1908 Buechner & Orth), Rugby. Section 7 viewed
(Photos PDF exterior pages beyond interiors): chocolate-brown stone foundation,
lighter brown brick walls, metal cornice+pediment each elevation; tall dome
paired stone columns at angles, exaggerated entablature, bull's-eye cardinal
apertures, belvedere finial; front facade single columns flanked brick pilasters
lamp-motif medallions, metal frieze Pax/Lux + name (not lettered), limestone
entrance surround rosettes/keystone low arch, ornate metal light standards;
jail/sheriff residence SE two-story hip roof hipped dormers all slopes, same
brick, brick-column porches S/W, corbeling, dentiled cornices, polygonal brick
chimney east.
Match: score 56.7 name Pierce County District Court 1.6m; pavilion core + SE jail tail matches nomination (jail SE), merged so held. Chosen 9d875e52-5a7b-44dd-aaa7-9db1ed838038 v2 score 56.7 1.6m 780.6m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0 deg from east.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate
(no stage-4; judge HELD). Stage-5 fix: brown-brick colour + wall factor, tall dome with paired angle columns/entablature/4 bull's-eyes/belvedere, front columns+pilasters+medallions+frieze, jail S/W brick-column porches + dormers all slopes; merged-footprint caveat unchanged."""
import sys
from pathlib import Path
REF="80002924"; NAME='Pierce County Courthouse'; GERS="9d875e52-5a7b-44dd-aaa7-9db1ed838038"
ANG=0; EAVE=11.6; TOTAL=22.0
WALL=[0.57, 0.41, 0.31, 1]; ROOF=[0.42, 0.44, 0.46, 1]; ACCENT=[0.76, 0.7, 0.6, 1]; TEXTURE="brick"
ANCHOR=(-99.99116513142857,48.368239702857146)
FOOTPRINTS=[
 {"gersId": "9d875e52-5a7b-44dd-aaa7-9db1ed838038", "version": 2, "outline": [[-99.991058, 48.3681888], [-99.991058, 48.3682031], [-99.9910211, 48.3682031], [-99.9910211, 48.3682494], [-99.9909983, 48.3682494], [-99.9909983, 48.3683421], [-99.9910211, 48.3683421], [-99.9910211, 48.3683911], [-99.9911566, 48.3683911], [-99.9911566, 48.3684227], [-99.991294, 48.3684227], [-99.991294, 48.3683911], [-99.9914201, 48.3683911], [-99.9914201, 48.368343], [-99.9914523, 48.368343], [-99.9914523, 48.3682499], [-99.9914201, 48.3682499], [-99.9914201, 48.3682031], [-99.9912967, 48.3682031], [-99.9912967, 48.3681875], [-99.9911492, 48.3681875], [-99.9911492, 48.3682031], [-99.9911298, 48.3682031], [-99.9911298, 48.3681888], [-99.9911378, 48.3681888], [-99.9911378, 48.3681661], [-99.9911445, 48.3681661], [-99.9911445, 48.3681082], [-99.9910754, 48.3681082], [-99.9910754, 48.3681363], [-99.991058, 48.3681363], [-99.991058, 48.3681461], [-99.9910278, 48.3681461], [-99.9910278, 48.3681688], [-99.991058, 48.3681688], [-99.991058, 48.3681888]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000240000001b9c887e6dff58c0726083cf202f48401b9c887e6dff58c096647847212f48405789c3e36cff58c096647847212f48405789c3e36cff58c0c5e2dccb222f4840103922846cff58c0c5e2dccb222f4840103922846cff58c0b79e7cd5252f48405789c3e36cff58c0b79e7cd5252f48405789c3e36cff58c098518770272f4840bb8d171c6fff58c098518770272f4840bb8d171c6fff58c051cd9b79282f484025ae635c71ff58c051cd9b79282f484025ae635c71ff58c098518770272f484036864a6d73ff58c098518770272f484036864a6d73ff58c0f35a09dd252f4840d10259f473ff58c0f35a09dd252f4840d10259f473ff58c0ada00ed0222f484036864a6d73ff58c0ada00ed0222f484036864a6d73ff58c096647847212f48407fc8b66771ff58c096647847212f48407fc8b66771ff58c0e3a59bc4202f484038dd0dfd6eff58c0e3a59bc4202f484038dd0dfd6eff58c096647847212f4840d345afab6eff58c096647847212f4840d345afab6eff58c0726083cf202f484015353dcd6eff58c0726083cf202f484015353dcd6eff58c0797f1711202f48400f4757e96eff58c0797f1711202f48400f4757e96eff58c0d931642b1e2f4840b0b783c76dff58c0d931642b1e2f4840b0b783c76dff58c0387c1c171f2f48401b9c887e6dff58c0387c1c171f2f48401b9c887e6dff58c031d351691f2f4840519bddff6cff58c031d351691f2f4840519bddff6cff58c02bb4bd27202f48401b9c887e6dff58c02bb4bd27202f48401b9c887e6dff58c0726083cf202f4840",-99.99116513142857,48.368239702857146)
T,_th=uv_transform(ANG)
def make():
    s=UVSculptor(PTS,T,_th)
    if ANG:
        def _box(u0,u1,v0,v1,h0,h1,mat="trim"):
            s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
        s.box=_box
    return s
def massing(s):
    s.walls(-18.9,10.7,-4.0,16.7,0,11.6)                # courthouse core
    s.box(-19.1,10.9,-4.2,16.9,11.6,12.2,mat="trim")    # metal cornice/parapet
    s.box(-18.0,9.8,-3.2,15.9,12.15,12.3,mat="roof")
    s.walls(-9.7,2.6,-5.8,-4.0,0,11.6)                  # S front pavilion
    s.walls(-21.2,-18.9,1.1,11.4,0,11.6)                # W pavilion
    s.walls(10.7,12.3,1.1,11.3,0,11.6)                  # E pavilion
    s.walls(-9.5,0.6,16.7,20.2,0,11.6)                  # N pavilion
    s.cyl(-4.4,6.3,5.3,12.2,16.5,mat="wall",seg=8)      # tall dome tower, raised
    s.box(-10.2,1.4,0.5,12.1,16.5,17.0,mat="trim")      # exaggerated dome entablature
    s.cone(-4.4,6.3,5.8,17.0,20.6,mat="roof",seg=8)     # metal dome
    s.walls(1.5,10.2,-14.5,-7.8,0,7.2)                  # SE jail/sheriff residence
    s.roof_hip(1.5,10.2,-14.5,-7.8,7.2,9.6,2.4,over=0.5)

def identity(s):
    s.win(((-9.7,-5.8),(2.6,-5.8)),0.5,2.3,0.3,4.0,"arch")   # front entrance surround
    s.win(((-9.7,-5.8),(2.6,-5.8)),0.5,2.6,5.4,10.2)         # front upper window
    for u in (-16,-12.5,5.5,9.0):                       # S facade bays
        for h0,h1 in ((1.4,3.8),(5.2,8.2),(9.0,11.0)):
            s.win(((-18.9,-4.0),(10.7,-4.0)),(u+18.9)/29.6,1.6,h0,h1)
    for u in (-16,-11,-4,3,8):                          # N elevation
        for h0,h1 in ((5.2,8.2),(9.0,11.0)):
            s.win(((-18.9,16.7),(10.7,16.7)),(u+18.9)/29.6,1.6,h0,h1)
    for v in (-1,4,9,14):                               # E/W elevations
        for h0,h1 in ((5.2,8.2),(9.0,11.0)):
            s.win(((10.7,16.7),(10.7,-4.0)),(16.7-v)/20.7,1.6,h0,h1)
            s.win(((-18.9,-4.0),(-18.9,16.7)),(v+4.0)/20.7,1.6,h0,h1)
    for u in (-7.8,0.8):                                # front single columns + pilasters
        s.column(u,-6.5,0.4,11.0,r=0.46,mat="trim")
        s.box(u-1.15,u-0.55,-5.95,-5.7,0.4,11.0,mat="wall")
        s.box(u+0.55,u+1.15,-5.95,-5.7,0.4,11.0,mat="wall")
    for _u in (-7.8,-3.55,0.8):                         # lamp-motif medallions (discs)
        s.win(((_u-0.55,-5.95),(_u+0.55,-5.95)),0.5,0.95,8.6,9.7,"disc",mat="trim")
    import math as _m
    for _k in range(8):                                 # paired stone columns at dome angles
        _a=_m.radians(22.5+45*_k)
        s.column(-4.4+5.15*_m.cos(_a),6.3+5.15*_m.sin(_a),12.2,16.5,r=0.24,mat="trim")
    s.roof_gable(-9.7,2.6,-6.6,-3.6,11.6,13.4,axis="v",over=0.3)  # front pediment
    s.win(((0.9,3.7),(0.9,8.9)),0.5,1.6,13.6,15.4,"disc")    # bull's-eyes, 4 cardinal
    s.win(((-9.7,8.9),(-9.7,3.7)),0.5,1.6,13.6,15.4,"disc")
    s.win(((-7.0,11.6),(-1.8,11.6)),0.5,1.6,13.6,15.4,"disc")
    s.win(((-1.8,1.0),(-7.0,1.0)),0.5,1.6,13.6,15.4,"disc")
    for u in (3.2,5.8,8.4):                             # jail windows/door S
        s.win(((10.2,-14.5),(1.5,-14.5)),(10.2-u)/8.7,1.2,1.4,3.4)
        s.win(((10.2,-14.5),(1.5,-14.5)),(10.2-u)/8.7,1.2,4.4,6.4)
    s.dormer(5.8,-13.2,"S",7.4,w=1.4,h=1.6,depth=1.6)   # jail dormers, all slopes
    s.dormer(5.8,-9.1,"N",7.4,w=1.4,h=1.6,depth=1.6)
    s.dormer(9.0,-11.15,"E",7.4,w=1.4,h=1.6,depth=1.6)
    s.dormer(2.7,-11.15,"W",7.4,w=1.4,h=1.6,depth=1.6)
    s.box(1.5,10.2,-15.9,-14.5,3.3,3.65,mat="roof")     # jail S brick-column porch
    s.box(0.1,1.5,-14.5,-7.8,3.3,3.65,mat="roof")       # jail W porch
    for _u in (2.0,5.8,9.7):
        s.box(_u-0.28,_u+0.28,-15.85,-15.3,0,3.3,mat="wall")
    for _v in (-13.8,-11.1,-8.4):
        s.box(0.15,0.7,_v-0.28,_v+0.28,0,3.3,mat="wall")
    s.win(((10.2,-14.5),(1.5,-14.5)),0.5,1.3,0.2,3.0,"door")  # jail/residence door S

def finish(s):
    s.band(-18.9,10.7,-4.0,16.7,0,2.2,mat="accent",off=0.05)  # chocolate stone foundation
    s.band(-18.9,10.7,-4.0,16.7,10.85,11.6,mat="trim",off=0.12) # metal frieze/cornice
    s.cyl(-4.4,6.3,1.25,20.6,21.8,mat="trim",seg=8)     # belvedere
    s.cone(-4.4,6.3,1.5,21.8,22.6,mat="roof",seg=8)
    s.column(-4.4,6.3,22.6,23.3,r=0.1,mat="accent")     # finial
    s.chimney(10.6,-11.0,6.0,11.2,1.0,mat="wall")        # jail polygonal chimney E
    for u in (-8.6,1.6):                                # entrance light standards
        s.column(u,-7.4,0,3.6,r=0.09,mat="accent")
        s.cyl(u,-7.4,0.28,3.6,4.1,mat="trim",seg=8)
    s.steps(((-9.7,-5.8),(2.6,-5.8)),0.5,w=3.4,top=0.4,n=2)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Basement+2 stories cornice 11.6m/dome belvedere 19.8m; Overture height 9.72m. Front S pavilion inferred, jail SE.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
