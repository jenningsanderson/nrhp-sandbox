#!/usr/bin/env python3
"""Memorial Hall (University of Delaware campus, Newark).
Evidence: NPS Text Sec.7 + Photo 7 (north facade) viewed. 1.5-story H-plan Georgian Revival,
original square central block, Flemish-bond brick with glazed headers, white wood trim, hipped-roof
centre dome, molded boxed cornice with returns at east/west gable-end wings, 12/12 double-hung sash,
arched gable-end windows at extreme wings, north double doors + elliptical fanlight flanked by
round-arched sash, large three-bay Doric portico with full entablature north and similar south. 1938
expanded gable-roofed wings gave H shape. MATCH: top candidate chosen, exact name 'Memorial Hall',
point-in-footprint, score 115, dist 0, 2283.3 m2. Identity confident. Footprint is the full H (wings
+ filled centre); modelled as E/W wings + central domed block + N/S porticos. Anchor unverified.
Frame u at 5 deg from east, v 90 deg CCW; anchor = primary footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. No Mapillary used; NPS photos sufficient."""
import math, sys
from pathlib import Path
REF="82002344"; NAME='Memorial Hall'; GERS="3ac08df4-b64e-43c5-a03f-49937cb37933"
ANG=5; EAVE=7.6; TOTAL=16.2
WALL=[0.56, 0.36, 0.28, 1]; ROOF=[0.34, 0.36, 0.4, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="brick"
ANCHOR=(-75.75213399272727, 39.67915791272728)
FOOTPRINTS=[
 {'gersId': '3ac08df4-b64e-43c5-a03f-49937cb37933', 'version': 2, 'outline': [[-75.7520568, 39.6792529], [-75.752088, 39.6792507], [-75.7520913, 39.6792725], [-75.7521425, 39.6792685], [-75.7522015, 39.6792642], [-75.7521982, 39.6792429], [-75.7522307, 39.6792406], [-75.7522355, 39.6792403], [-75.7522341, 39.6792291], [-75.7523217, 39.6792229], [-75.7523261, 39.6792594], [-75.7523405, 39.6792584], [-75.7523454, 39.6793032], [-75.7523547, 39.6793771], [-75.7523582, 39.6793769], [-75.7524797, 39.6793683], [-75.7524657, 39.6792515], [-75.7524834, 39.6792502], [-75.7524828, 39.6792453], [-75.7524743, 39.6791742], [-75.7524592, 39.6790477], [-75.7524532, 39.679031], [-75.7524363, 39.679032], [-75.7524256, 39.6789302], [-75.7523016, 39.678939], [-75.7523021, 39.6789432], [-75.7521932, 39.6789509], [-75.7521902, 39.6789204], [-75.7521697, 39.678922], [-75.7521584, 39.6789228], [-75.7521543, 39.6788987], [-75.7520991, 39.6789027], [-75.7520463, 39.6789065], [-75.7520497, 39.6789299], [-75.7520183, 39.6789315], [-75.7520223, 39.6789635], [-75.751913, 39.6789712], [-75.7519126, 39.678968], [-75.7517893, 39.6789767], [-75.751801, 39.6790742], [-75.7518036, 39.679096], [-75.7517897, 39.679097], [-75.7518005, 39.6791878], [-75.7518135, 39.6792968], [-75.751831, 39.6792956], [-75.751844, 39.6794046], [-75.7518444, 39.6794078], [-75.7518451, 39.6794137], [-75.7519641, 39.6794052], [-75.7519499, 39.6792868], [-75.7519645, 39.6792857], [-75.75196, 39.6792484], [-75.7520473, 39.6792422], [-75.7520487, 39.6792535], [-75.7520568, 39.6792529]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb('01030000000100000037000000012fd8b221f052c0499b4fc2f1d64340b3edb43522f052c07e24dbaff1d64340cb468c4322f052c03d49ba66f2d64340a1db4b1a23f052c0fb592c45f2d6434023a0c21124f052c0fb2b1a21f2d643400b47eb0324f052c025c56c6ef1d6434005e33b8c24f052c0c68e215bf1d64340f9d85da024f052c007509d58f1d64340e79b7e9a24f052c0ea7ea9faf0d643408d64ea0926f052c0de18a7c6f0d6434058db5e1c26f052c01340d6f8f1d6434034bdc45826f052c043c472f0f1d64340f212526d26f052c0b9084268f3d643407bdf539426f052c05f132dd4f5d6434028f801a326f052c035947fd2f5d64340d9999da028f052c035385b8af5d643402737e56528f052c0252191b6f1d643401b7222b028f052c09666a9abf1d643405c339ead28f052c019bb8e82f1d643402765f78928f052c0bba4202eefd64340c2e4a14a28f052c046f6f708ebd643405171773128f052c02ffce07cead64340b03495ea27f052c0ff774485ead64340152bb4bd27f052c025a24e2fe7d643409f2e9cb525f052c04e7d2079e7d64340930db5b725f052c0b9eb5b9ce7d643408291f2ee23f052c07d8bf3dce7d64340ca575de223f052c02b4b19dde6d64340b2a2618c23f052c0784485eae6d64340595afc5c23f052c01f413bf1e6d64340ee02ca4b23f052c001e61027e6d643407776436422f052c043d59e48e6d64340fbe4cd8621f052c05a457f68e6d64340dd9d109521f052c06663ca2ce7d64340961f5d1121f052c0b35c363ae7d643403617242221f052c0bfd6a546e8d64340fc1bb4571ff052c083763d87e8d64340d29c06561ff052c0e883656ce8d64340e53ede501df052c07d9f60b5e8d643406806f1811df052c0584744e7ebd64340f7c0d88c1df052c0166c239eecd643400fbe8b521df052c0e6e786a6ecd643407427d87f1df052c0cd6b36a0efd643403ecc5eb61df052c084239232f3d643409d47c5ff1df052c08a288128f3d6434068ec4b361ef052c040e0dcbaf6d64340916bf9371ef052c0dbd2b4d5f6d643401a0ae93a1ef052c028fa3207f7d643400751082e20f052c0bd5de5bff6d64340c02e79f21ff052c0604dafdef2d6434031d0b52f20f052c0fb1175d5f2d643409cf9d51c20f052c01fee8f9cf1d64340e3a2ff8a21f052c013888d68f1d64340f5dfde9021f052c0c61858c7f1d64340012fd8b221f052c0499b4fc2f1d64340',-75.75213399272727,39.67915791272728)
T,_th=uv_transform(ANG)

def massing(s):
    # u east, v north. H plan: E/W gable wings, central block, N courtyard notch between wings
    s.box(-29.1,29.0,-28.6,26.2,0,0.4,mat='trim')
    s.walls(-28.9,-15.4,-22.9,25.8,0,7.6)  # west wing
    s.roof_gable(-28.9,-15.4,-22.9,25.8,7.6,10.6,axis="v",over=0.5)
    s.walls(15.7,28.8,-22.5,26.0,0,7.6)  # east wing
    s.roof_gable(15.7,28.8,-22.5,26.0,7.6,10.6,axis="v",over=0.5)
    s.walls(-15.4,15.7,-22.4,8.7,0,9.2)  # taller central block (Photo 7 cornice above portico)
    s.roof_hip(-15.4,15.7,-22.4,8.7,9.2,11.7,inset=9.0,over=0.5)  # hipped centre roof
    s.walls(-7.9,8.2,8.7,12.3,0,9.2)  # north central projection behind portico
    s.walls(-7.1,7.7,-28.4,-22.4,0,9.2)  # south central projection
    # Hipped dome on a broad white drum (Photo 7): octagonal frustum rings
    # with a domed (steepening) profile, flat railed crown platform, no cone.
    def ring(r0,h0,r1,h1,mat='roof',seg=8):
        for k in range(seg):
            a0=math.radians(22.5+360*k/seg); a1=math.radians(22.5+360*(k+1)/seg)
            q=lambda r,a:(0.1+r*math.cos(a),-6.8+r*math.sin(a))
            s.B.roof_quad(mat,(s.T(*q(r0,a0)),h0),(s.T(*q(r0,a1)),h0),
                          (s.T(*q(r1,a1)),h1),(s.T(*q(r1,a0)),h1))
    s.cyl(0.1,-6.8,4.9,11.0,12.5,mat='trim',seg=8)  # broad octagonal drum
    s.cyl(0.1,-6.8,5.25,12.35,12.65,mat='trim',seg=8)  # drum cornice ring
    ring(5.1,12.65,4.35,13.75); ring(4.35,13.75,3.25,14.7); ring(3.25,14.7,2.05,15.35)
    s.cyl(0.1,-6.8,2.15,15.35,15.65,mat='trim',seg=8)  # cupola drum
    ring(2.3,15.65,1.15,16.2,seg=8)  # cupola hipped cap to total height
def openings(s):
    W=lambda seg,ts,w,h0,h1,k="rect": [s.win(seg,t,w,h0,h1,k) for t in ts]
    # wing outer + inner sides: regular 12/12 sash, two levels
    for v in range(-19,24,6):
        for h0,h1 in ((1.0,3.4),(4.4,6.8)):
            W(((-28.9,v),(-28.9,v+1.0)),[0.5],1.1,h0,h1); W(((28.8,v),(28.8,v+1.0)),[0.5],1.1,h0,h1)
            if v>10: W(((-15.4,v),(-15.4,v+1.0)),[0.5],1.1,h0,h1); W(((15.7,v),(15.7,v+1.0)),[0.5],1.1,h0,h1)
    # arched gable-end windows, north ends of extreme wings (text) + south ends
    for cu in (-22.1,22.2):
        s.win(((cu-0.7,25.9),(cu+0.7,25.9)),0.5,1.5,1.2,4.6,"arch"); s.win(((cu-0.55,25.9),(cu+0.55,25.9)),0.5,1.1,5.4,8.6,"arch")
        s.win(((cu-0.7,-22.8),(cu+0.7,-22.8)),0.5,1.5,1.2,4.6,"arch")
        for du in (-4.2,4.2):
            W(((cu+du-0.5,25.9),(cu+du+0.5,25.9)),[0.5],1.05,1.0,3.4); W(((cu+du-0.5,25.9),(cu+du+0.5,25.9)),[0.5],1.05,4.4,6.8)
    # north centre: double doors, elliptical fanlight, flanking round-arch sash (text)
    s.win(((-0.9,12.3),(1.1,12.3)),0.5,2.0,0.15,3.6,"door")
    s.win(((-0.8,12.32),(1.0,12.32)),0.5,1.7,3.7,4.5,"arch")
    s.win(((-4.6,12.3),(-3.4,12.3)),0.5,1.15,1.0,4.2,"arch"); s.win(((3.8,12.3),(5.0,12.3)),0.5,1.15,1.0,4.2,"arch")
    for u in (-12.5,-9.5,9.8,12.8):  # central block north courtyard face
        W(((u,8.7),(u+1.0,8.7)),[0.5],1.1,1.0,3.4); W(((u,8.7),(u+1.0,8.7)),[0.5],1.1,4.4,6.8)
    s.win(((-0.7,-28.4),(1.3,-28.4)),0.5,2.0,0.15,3.6,"door")  # south doors
    for u in (-5.0,4.6): s.win(((u,-28.4),(u+1.1,-28.4)),0.5,1.1,1.0,4.2,"arch")
def refine(s):
    # three-bay Doric porticos N + S: columns, full entablature, pediment (text/Photo 7)
    # Full three-bay Doric porticos (Photo 7): four tall thick white columns,
    # deep flat entablature with stepped upper slab -- no pediment in photo.
    for (v0,v1,sgn) in ((12.3,17.5,1),(-33.6,-28.4,-1)):
        for u in (-6.4,-2.15,2.15,6.4): s.column(u,v1-sgn*0.65,0.4,7.15,0.44)
        s.box(-7.7,7.7,min(v0,v1),max(v0,v1),7.15,8.05,mat='trim')  # full entablature
        s.box(-7.0,7.0,min(v0,v1)+0.35,max(v0,v1)-0.35,8.05,8.4,mat='trim')  # stepped slab
        s.box(-7.7,7.7,min(v0,v1),max(v0,v1),0,0.4,mat='trim')
    s.steps(((-0.9,17.5),(1.1,17.5)),0.5,w=4.2,top=0.45,n=3)
    s.win(((-1.1,12.32),(1.3,12.32)),0.5,2.0,8.55,9.05,"disc")  # oval window above portico (Photo 7)
    for (u0,u1,v0,v1) in ((-28.9,-15.4,-22.9,25.8),(15.7,28.8,-22.5,26.0)):
        s.band(u0,u1,v0,v1,7.25,7.6,mat='trim',off=0.12)  # white molded boxed cornice
    s.band(-15.4,15.7,-22.4,8.7,8.85,9.2,mat='trim',off=0.12)  # central cornice above porticos

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Wing eave 7.6 m (1.5 stories), gable ridge 10.6 m, central dome/cupola 16.2 m from Photo 7; Overture height 8.07 m supports eave order, not dome.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
