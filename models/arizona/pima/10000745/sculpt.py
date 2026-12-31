#!/usr/bin/env python3
"""Type A at 2101 E. Water St (10000745), 2101 E. Water St, Tucson.
Evidence: Joesler Type A 1940 Sonoran Revival rectilinear house, L-shaped entry facade with concrete terrace in L, buff painted stucco-clad concrete-tile walls, flat asphalt roof modest corbelled parapet cap, multi-pane steel casements stucco sills, stepped knee walls, later metal porch roof on wood post, carport at east end, rear bedroom wing projecting north at east end (original 840sqft + additions). Section 7 read; Photos stub, text-only.
MATCH: identity_held: score 31.6 (<34), dist 8.4m nearest, area 201.8m2; 130.6m2 candidate 10m west rejected as neighbouring Water St house (Type A on NE corner Olsen/Water, chosen centre east of point), assumptive nearest<=25m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 17m at 0deg, v depth 13m; openings on modelled walls, panelized walls/roofs.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="10000745"; NAME='Type A at 2101 E. Water St'; GERS="b75b38ae-25df-4079-be46-b41260b7761a"
ANG=0; EAVE=3.4; TOTAL=3.7; W=17; D=13
WALL=[0.86, 0.77, 0.62, 1]; ROOF=[0.64, 0.61, 0.56, 1]; ACCENT=[0.07, 0.10, 0.12, 1]; TEXTURE="stucco"
ANCHOR=(-110.94126200,32.25281833)
FOOTPRINTS=[
 {'gersId': 'b75b38ae-25df-4079-be46-b41260b7761a', 'version': 2, 'outline': [[-110.941352, 32.252887], [-110.941352, 32.252733], [-110.941245, 32.252733], [-110.941245, 32.252835], [-110.941189, 32.252835], [-110.941189, 32.252887], [-110.941352, 32.252887]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000008c81751c3fbc5bc0b24ae9995e2040408c81751c3fbc5bc05bcf108e592040408121ab5b3dbc5bc05bcf108e592040408121ab5b3dbc5bc05f24b4e55c204040b796c9703cbc5bc05f24b4e55c204040b796c9703cbc5bc0b24ae9995e2040408c81751c3fbc5bc0b24ae9995e204040",-110.94126200,32.25281833)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def pwalls(s,u0,u1,v0,v1,h0,h1):
    nu=max(1,int(abs(u1-u0)/3.5)); nv=max(1,int(abs(v1-v0)/3.5))
    for i in range(nu):
        a=u0+(u1-u0)*i/nu; b=u0+(u1-u0)*(i+1)/nu
        s.seg((a,v1),(b,v1),h0,h1); s.seg((b,v0),(a,v0),h0,h1)
    for i in range(nv):
        a=v0+(v1-v0)*i/nv; b=v0+(v1-v0)*(i+1)/nv
        s.seg((u1,a),(u1,b),h0,h1); s.seg((u0,b),(u0,a),h0,h1)
def flat(s,u0,u1,v0,v1,h):
    n=max(1,int(abs(u1-u0)/3.0))
    for i in range(n):
        a=u0+(u1-u0)*i/n; b=u0+(u1-u0)*(i+1)/n
        s.box(a,b,v0,v1,h-0.18,h,mat='roof')
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.5,shed_v_step=1.4)
    # Stage 5 fix: true L entry facade; terrace fills the L notch attached to both
    # walls; carport attached to east wing with beam + driveway slab (nothing floats).
    pwalls(s,-7,0,-6.5,3.5,0,3.4); flat(s,-7,0,-6.5,3.5,3.55)      # west/main bar
    pwalls(s,0,7,-1,6.5,0,3.4); flat(s,0,7,-1,6.5,3.55)            # east/rear wing projecting north
    s.band(-7,0,-6.5,3.5,3.16,3.44,mat='trim',off=0.1)              # corbelled parapet cap
    s.band(0,7,-1,6.5,3.16,3.44,mat='trim',off=0.1)
    # concrete terrace in L notch (0..5, -6.5..-1), stepped knee walls S+E
    s.box(0,5,-6.5,-1,0,0.35,mat='trim')
    s.box(0,2.2,-6.5,-6.22,0.35,0.85,mat='wall'); s.box(2.2,5,-6.5,-6.22,0.35,1.12,mat='wall')
    s.box(4.72,5,-6.5,-3.6,0.35,1.12,mat='wall'); s.box(4.72,5,-3.6,-1,0.35,0.85,mat='wall')
    s.steps(((0,-6.5),(5,-6.5)),0.78,w=1.6,top=0.35,n=2)
    # later metal porch roof attached to east-wing south wall, post on terrace
    s.box(0.4,4.6,-4.4,-1,2.72,2.9,mat='roof'); s.box(0.4,4.6,-4.55,-4.4,2.5,2.72,mat='trim')
    for u in (0.7,4.3): s.column(u,-4.25,0.35,2.72,0.11,mat='trim')
    s.win(((0,-1),(5,-1)),0.5,1.3,0.35,2.62,'door')                 # entry from terrace
    for t in (0.25,0.75): s.win(((0,-6.5),(0,-1)),t,1.25,1.0,2.72)  # casements facing terrace
    for t in (0.2,0.5,0.8): s.win(((0,-6.5),(-7,-6.5)),t,1.3,1.0,2.72)
    for seg in (((-7,3.5),(0,3.5)),((0,6.5),(7,6.5))):
        for t in (0.25,0.55,0.85): s.win(seg,t,1.25,1.0,2.72)
    # carport attached east: slab tied into wing wall, edge beam, posts, driveway slab
    s.box(7,10.4,-0.6,4.6,2.58,2.8,mat='roof'); s.box(10.22,10.4,-0.6,4.6,2.32,2.58,mat='trim')
    s.box(7,10.4,-0.6,4.6,0,0.16,mat='trim')
    for v in (-0.25,2.0,4.25): s.column(10.15,v,0.16,2.58,0.12,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 3.7m from nomination stories/dimensions and text proportion; Overture height 3.3032772541046143 not used as sole source.",photo_credit="NRHP nomination / substitute evidence in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
