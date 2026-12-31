#!/usr/bin/env python3
"""St. Philip's in the Hills Episcopal Church (04001347), 4440 N. Campbell Ave., Tucson.
Evidence: 1936-57 Joesler Spanish Colonial/Mission Revival basilica church: plastered adobe walls, clay-tile roof, south facade 5ft-thick adobe with deeply recessed Roman-arch portal/carved cedar doors, circular stained-glass window, brick-topped parapet rising in 3 steps to belfry with arch/wrought-iron cross, narrow vertical windows, west transept chapel, east/south Solomonic-column arcade with red tile roof around cloister patios. Section 7 read; Photos PDF fetched, text-led.
MATCH: identity reassigned by exact name: chosen 'St. Philip's in the Hills Episcopal Church' 155.9m from NRHP point, area 1950.2m2, bbox 80x50m (church+additions+cloisters); no nearer candidate. identity_held: NRHP point offset ~156m north of named footprint; modelled church/transept/arcade shrunk within merged complex footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 34m at 0deg, v depth 44m; openings on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="04001347"; NAME="St. Philip's in the Hills Episcopal Church"; GERS="4c57bd5a-7cfa-4642-bbf3-b056d64a7930"
ANG=0; EAVE=7.0; TOTAL=13.3; W=34; D=44
WALL=[0.94, 0.90, 0.82, 1]; ROOF=[0.62, 0.32, 0.20, 1]; ACCENT=[0.15, 0.19, 0.27, 1]; TEXTURE="stucco"
ANCHOR=(-110.94328800,32.28806498)
FOOTPRINTS=[
 {'gersId': '4c57bd5a-7cfa-4642-bbf3-b056d64a7930', 'version': 3, 'outline': [[-110.9432572, 32.2881953], [-110.9432481, 32.2882844], [-110.9433116, 32.288289], [-110.9433164, 32.2882418], [-110.9435552, 32.2882593], [-110.9435657, 32.2881573], [-110.943459, 32.2881495], [-110.9434648, 32.2880928], [-110.9435234, 32.2880971], [-110.9435282, 32.2880511], [-110.9436205, 32.2880578], [-110.943632, 32.2879462], [-110.9434937, 32.2879361], [-110.9434971, 32.2879022], [-110.9433149, 32.2878889], [-110.9433063, 32.2879732], [-110.9431146, 32.2879591], [-110.9431247, 32.2878609], [-110.9428036, 32.2878374], [-110.9427854, 32.2880156], [-110.9428369, 32.2880193], [-110.9428332, 32.2880549], [-110.943082, 32.2880731], [-110.9432683, 32.2880868], [-110.9432572, 32.2881953]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000019000000dc6d72535ebc5bc0322e6695e3244040e860472d5ebc5bc037f9d280e6244040fffb9d375fbc5bc0f56569a7e6244040f3f1bf4b5fbc5bc08b2b781be5244040217e593563bc5bc0492245aee524404026c8636163bc5bc045cda156e22440407b87dba161bc5bc0ec6d3315e2244040573b2fba61bc5bc0461b9139e0244040b080f8af62bc5bc04649a35de0244040a4761ac462bc5bc0d509c3dbde24404073d53c4764bc5bc0c92df713df24404061dd787764bc5bc0f500cc6bdb244040da5e663362bc5bc03d6b1217db244040bc17a94162bc5bc025b9b2fad9244040175575455fbc5bc0d230218bd9244040172763215fbc5bc0ef0f4a4edc24404054d856fd5bbc5bc0f58a02d8db24404030a3b3275cbc5bc008a63fa0d82440404523e9e456bc5bc068c81ddbd72440405d09939856bc5bc0715ef7b1dd24404092bd947057bc5bc0f40e01d1dd24404050e50f6157bc5bc0ed79a3fbde24404090dc9a745bbc5bc0bdad4f94df244040a0f600825ebc5bc064343c07e0244040dc6d72535ebc5bc0322e6695e3244040",-110.94328800,32.28806498)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))

def pwalls(s,u0,u1,v0,v1,h0,h1,mat='wall'):
    # panelized walls (~3.5m panels) so openings render legibly, no shard quads
    nu=max(1,int(abs(u1-u0)/3.5)); nv=max(1,int(abs(v1-v0)/3.5))
    for i in range(nu):
        a=u0+(u1-u0)*i/nu; b=u0+(u1-u0)*(i+1)/nu
        s.seg((a,v1),(b,v1),h0,h1,mat=mat); s.seg((b,v0),(a,v0),h0,h1,mat=mat)
    for i in range(nv):
        a=v0+(v1-v0)*i/nv; b=v0+(v1-v0)*(i+1)/nv
        s.seg((u1,a),(u1,b),h0,h1,mat=mat); s.seg((u0,b),(u0,a),h0,h1,mat=mat)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.5,shed_v_step=1.2)
    # Stage 5 fix: floating side-window shards removed (windows now on the
    # actual nave walls x=+-8, not the 34m frame edges); stepped south
    # parapet in 3 steps to a legible belfry with arch + cross; recessed
    # portal, circular window, asymmetric narrow facade windows.
    pwalls(s,-8,8,-16,20,0,EAVE)
    for i in range(12):  # panelized nave roof strips (render sorting)
        a=-16+36*i/12; b=-16+36*(i+1)/12
        s.B.roof_quad('roof',(s.T(-8.45,a),EAVE),(s.T(-8.45,b),EAVE),(s.T(0,b),9.3),(s.T(0,a),9.3))
        s.B.roof_quad('roof',(s.T(8.45,b),EAVE),(s.T(8.45,a),EAVE),(s.T(0,a),9.3),(s.T(0,b),9.3))
    pwalls(s,-17,-8,-2,10,0,6.2); s.roof_gable(-17,-8,-2,10,6.2,8.3,axis='u',over=0.4)
    # thick stepped south parapet wall (front -v), brick caps on each step
    for (a,b,h) in [(-8.6,-6,7.3),(-6,-3.2,8.3),(-3.2,3.2,9.7),(3.2,6,8.3),(6,8.6,7.3)]:
        s.box(a,b,-19.4,-16.1,0,h,mat='wall'); s.box(a-0.08,b+0.08,-19.5,-16.0,h,h+0.22,mat='roof')
    # belfry above centre step: arched opening, tile cap, wrought-iron cross
    pwalls(s,-1.7,1.7,-18.9,-16.5,9.7,11.7)
    s.win(((-1.7,-18.9),(1.7,-18.9)),0.5,1.7,10.0,11.55,'arch')
    s.box(-2.0,2.0,-19.15,-16.25,11.7,12.0,mat='roof')
    s.box(-0.10,0.10,-17.85,-17.65,12.0,13.3,mat='accent')
    s.box(-0.58,0.58,-17.85,-17.65,12.68,12.88,mat='accent')
    SF=((8.6,-19.4),(-8.6,-19.4))
    s.win(SF,0.5,3.1,0.15,4.8,'arch')                 # recessed portal
    s.seg((-1.85,-19.4),(-1.85,-20.3),0,5.0); s.seg((1.85,-20.3),(1.85,-19.4),0,5.0)
    s.box(-2.05,2.05,-20.45,-19.35,4.95,5.25,mat='roof')
    s.win(SF,0.5,2.3,5.55,7.85,'disc')                # circular stained glass
    s.win(SF,0.16,0.75,3.6,6.6); s.win(SF,0.84,0.75,1.9,4.9)  # asymmetric narrow windows
    for t in (0.12,0.30,0.48,0.66,0.84):              # east nave windows ON nave wall
        s.win(((8,-14),(8,18)),t,1.1,2.4,5.6,'arch')
    for t in (0.3,0.7):                               # west nave, clear of transept
        s.win(((-8,18),(-8,10.5)),t,1.1,2.4,5.6,'arch')
        s.win(((-8,-2.5),(-8,-14)),t,1.1,2.4,5.6,'arch')
    s.win(((-17,-2),(-17,10)),0.5,1.4,2.2,5.4,'arch')  # transept end
    # east Solomonic arcade: stouter columns, beam, tile shed roof
    s.roof_shed_u(8,12.6,-14,14,4.35,3.45,over=0.2)
    s.box(11.95,12.35,-14,14,3.15,3.45,mat='trim')
    for v in range(-13,15,4): s.column(12.15,v,0,3.2,0.24)
    s.box(8,12.6,-14,14,0,0.22,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 11.5m from nomination stories/dimensions and photo/text proportion; Overture height 5.452945232391357 not used as sole source.",photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
