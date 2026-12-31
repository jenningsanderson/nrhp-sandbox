#!/usr/bin/env python3
"""Don Martin Apartment House (10000748), 605 E 9th St, Tucson.
Evidence: Don Martin Apartment House 1929 Joesler two-story Spanish Colonial Revival asymmetrical U-plan about deep courtyard, principal facade south to 9th St, rose-beige/pink-beige stucco over brick, cross-wing low-pitch Spanish-tile gable roofs, octagonal tower courtyard end of east wing tile-capped with wrought-iron weathervane, covered balcony/open terrace west wing second story, arched entry portico parapet/pilasters at north courtyard end, iron balconies/grillwork, wood double-hung/casements arched+rectangular. Section 7 read; Photos stub, text-only.
MATCH: identity_held: score 12.1, dist 27.9m, chosen footprint 6657.6m2 is merged whole-block polygon (124x65m) containing building at SW corner; no other candidate within 388m. Model shrunk to documented U-plan ~34x28m placed in west portion of merged footprint toward 605 E 9th St/NRHP point, NOT centred on merged anchor. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 30m at 0deg, v depth 29m; openings on modelled walls, panelized walls/roofs.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="10000748"; NAME='Don Martin Apartment House'; GERS="bf0371e6-ebee-4636-8c7c-c2323dd72bf9"
ANG=0; EAVE=6.4; TOTAL=8.2; W=30; D=29
WALL=[0.83, 0.65, 0.55, 1]; ROOF=[0.54, 0.26, 0.16, 1]; ACCENT=[0.07, 0.10, 0.12, 1]; TEXTURE="stucco"
ANCHOR=(-110.96158010,32.22604278)
FOOTPRINTS=[
 {'gersId': 'bf0371e6-ebee-4636-8c7c-c2323dd72bf9', 'version': 2, 'outline': [[-110.9620115, 32.2262885], [-110.9622355, 32.2262861], [-110.9622353, 32.2262424], [-110.9623438, 32.2262419], [-110.9623436, 32.2262143], [-110.9623577, 32.2262142], [-110.962356, 32.2259439], [-110.9623424, 32.225944], [-110.9623422, 32.225911], [-110.9622915, 32.2259112], [-110.9622908, 32.2257885], [-110.9618711, 32.2257902], [-110.9618708, 32.2257339], [-110.9616179, 32.2257348], [-110.9616028, 32.2257348], [-110.961603, 32.2258064], [-110.9616033, 32.2259092], [-110.9615493, 32.2259093], [-110.9615379, 32.2259093], [-110.9615279, 32.2259093], [-110.9615277, 32.2258474], [-110.9615277, 32.2258325], [-110.9615088, 32.2258325], [-110.9614386, 32.2258342], [-110.961438, 32.2257209], [-110.961299, 32.2257215], [-110.9612989, 32.2257061], [-110.9612007, 32.2257065], [-110.9612007, 32.2257211], [-110.9610631, 32.2257216], [-110.9610639, 32.2259213], [-110.9610641, 32.2259352], [-110.9610364, 32.2259353], [-110.9610367, 32.226018], [-110.961069, 32.2260179], [-110.9610695, 32.2261363], [-110.9610354, 32.2261364], [-110.9610359, 32.2262476], [-110.9611322, 32.2262467], [-110.9611716, 32.2262467], [-110.9611924, 32.2262472], [-110.9611926, 32.2262905], [-110.9613907, 32.2262899], [-110.9613905, 32.226246], [-110.9614663, 32.2262456], [-110.9614662, 32.2262172], [-110.9614823, 32.2262172], [-110.9614823, 32.2261871], [-110.9614936, 32.2261871], [-110.9614937, 32.2262164], [-110.9615464, 32.2262163], [-110.9615945, 32.2262161], [-110.9615944, 32.2261876], [-110.9616076, 32.2261875], [-110.9616077, 32.2262188], [-110.9616207, 32.2262188], [-110.9616209, 32.2262459], [-110.9617287, 32.2262455], [-110.9617289, 32.2262885], [-110.9619534, 32.2262887], [-110.9620115, 32.2262885]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000003d0000000fb8ae9891bd5bc0ff7a8505f71c404037e3344495bd5bc00b8563f1f61c4040a2235e4395bd5bc0f97bce82f51c40408920730a97bd5bc011be9c7ef51c4040f4609c0997bd5bc09b311697f41c40407123c04497bd5bc006723f96f41c404000c79e3d97bd5bc0879dcebaeb1c404077e3930497bd5bc01c5da5bbeb1c4040e223bd0397bd5bc04167d2a6ea1c4040016e162f96bd5bc06ae67fa8ea1c404078cf262c96bd5bc00da837a3e61c4040ec5dcd4b8fbd5bc0ef607ab1e61c40408d3e8b4a8fbd5bc09d0c33d9e41c4040e2efcd258bbd5bc0d8c8bfe0e41c40407d6f78e68abd5bc0d8c8bfe0e41c4040122f4fe78abd5bc01f9d5f39e71c4040714e91e88abd5bc0c9eeb897ea1c4040783f13068abd5bc05eae8f98ea1c4040549742d689bd5bc05eae8f98ea1c4040422c51ac89bd5bc05eae8f98ea1c4040ae6c7aab89bd5bc07d714e91e81c4040ae6c7aab89bd5bc0ddef5014e81c40403db4345c89bd5bc0ddef5014e81c40402b07c43588bd5bc0bfa89322e81c40406dc83f3388bd5bc008c3256ce41c40405cab3dec85bd5bc085402e71e41c4040924bd2eb85bd5bc0fc00ffefe31c40401cd9f04f84bd5bc050ff59f3e31c40401cd9f04f84bd5bc03242d36de41c40401df9cd0e82bd5bc01a000572e41c404070f7281282bd5bc0237c39fdea1c404005b7ff1282bd5bc0f381d371eb1c4040ff10d19e81bd5bc08841aa72eb1c40405e3013a081bd5bc057276728ee1c4040c30c8d2782bd5bc0c2679027ee1c4040b7eba52982bd5bc01f78c608f21c404017539f9a81bd5bc0b4379d09f21c40400b32b89c81bd5bc035666daef51c40407b88a13083bd5bc0f9a9e0a6f51c404004f6e2d583bd5bc0f9a9e0a6f51c40407bca202d84bd5bc0e26712abf51c4040108af72d84bd5bc09f724c16f71c40406dcbdb6c87bd5bc022f54311f71c4040d80b056c87bd5bc0e86c01a1f51c404031adf2a988bd5bc0946ea69df51c4040674d87a988bd5bc077e569aff41c4040b48b0eed88bd5bc077e569aff41c4040b48b0eed88bd5bc077a3eab2f31c40400dd4731c89bd5bc077a3eab2f31c4040d833df1c89bd5bc0d0e8b3a8f41c40408a65e9f989bd5bc03b29dda7f41c4040dd60a8c38abd5bc012aa2fa6f41c404012013dc38abd5bc060611cb7f31c404071659afa8abd5bc0cba145b6f31c40403cc505fb8abd5bc0c4ded5bcf41c4040066a8c318bbd5bc0c4ded5bcf41c40409b2963328bbd5bc053ad2aa0f51c4040f98788f68cbd5bc0ffaecf9cf51c40408e475ff78cbd5bc0ff7a8505f71c4040aa51fea490bd5bc028fa3207f71c40400fb8ae9891bd5bc0ff7a8505f71c4040",-110.96158010,32.22604278)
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
    # Stage 5 fix: compact asymmetrical U with deep open courtyard void + paving,
    # octagonal tower prominent at east-wing courtyard end; still offset west in
    # merged whole-block footprint (footprint defect unchanged, model shrunk).
    pwalls(s,-67,-37,6,13,0,6.4); s.roof_gable(-67,-37,6,13,6.4,8.2,axis='u',over=0.45)    # transverse north wing
    pwalls(s,-67,-60,-14,6,0,6.4); s.roof_gable(-67,-60,-14,6,6.4,7.9,axis='v',over=0.45)  # west wing
    pwalls(s,-44,-37,-14,6,0,6.4); s.roof_gable(-44,-37,-14,6,6.4,7.9,axis='v',over=0.45)  # east wing
    s.box(-60,-44,-14,6,0,0.2,mat='trim')  # courtyard paving: the U void reads
    s.box(-60,-55,-14.2,-13.9,0,1.1,mat='wall'); s.box(-49,-44,-14.2,-13.9,0,1.1,mat='wall')  # low courtyard wall, centre gap
    # octagonal tower, east wing south/courtyard end, tile cap + weathervane
    s.cyl(-40.5,-12.2,3.0,0,7.7,mat='wall',seg=8); s.cone(-40.5,-12.2,3.45,7.7,9.2,mat='roof',seg=8)
    s.column(-40.5,-12.2,9.2,9.95,0.035,mat='accent')
    for t in (0.3,0.7): s.win(((-43.4,-14.6),(-37.6,-14.6)),t,1.1,4.1,5.9)
    # arched entry portico at north courtyard end: pilasters + parapet + arch
    pwalls(s,-54.2,-49.8,2.6,6,0,3.7); s.box(-54.5,-49.5,2.3,6,3.7,3.98,mat='trim')
    s.win(((-54.2,2.6),(-49.8,2.6)),0.5,2.1,0.2,3.35,'arch')
    for u in (-54.4,-49.6): s.box(u-0.25,u+0.25,2.35,2.85,0,3.7,mat='trim')
    s.steps(((-54.2,2.6),(-49.8,2.6)),0.5,w=2.6,top=0.2,n=2)
    # principal south facade + courtyard faces: arched ground, rectangular upper, regular
    for fl,z in ((0,0.9),(1,4.05)):
        kind='arch' if fl==0 else 'rect'
        for seg in (((-67,-14),(-60,-14)),((-44,-14),(-37,-14))):
            for t in (0.3,0.72): s.win(seg,t,1.25,z,z+1.95,kind)
        for seg in (((-60,6),(-60,-14)),((-44,-14),(-44,6))):
            for t in (0.22,0.5,0.78): s.win(seg,t,1.2,z,z+1.95,kind)
        for t in (0.14,0.32,0.68,0.86): s.win(((-67,13),(-37,13)),t,1.25,z,z+1.95)
        for seg in (((-67,-14),(-67,6)),((-37,6),(-37,-14))):
            for t in (0.3,0.7): s.win(seg,t,1.2,z,z+1.95)
    # west-wing covered balcony/terrace, south end, supported + railed
    s.box(-66.8,-60.2,-15.6,-14,3.35,3.58,mat='trim'); s.rail(((-66.7,-15.5),(-60.3,-15.5)),3.58,4.45,n=9)
    for u in (-66.4,-60.6): s.column(u,-15.3,0,3.35,0.13,mat='trim')
    s.roof_hip(-66.8,-60.2,-15.6,-13.9,5.7,6.55,1.3,over=0.22)
    for u in (-66.4,-60.6): s.column(u,-15.3,3.58,5.7,0.11,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 8.2m from nomination stories/dimensions and text proportion; Overture height 6.086235523223877 not used as sole source.",photo_credit="NRHP nomination / substitute evidence in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
