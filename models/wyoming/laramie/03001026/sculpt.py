#!/usr/bin/env python3
"""Laramie County Milk Producers Cooperative Association, 2311 Reed Ave.,
Cheyenne (03001026; match record address 1122 W. 23rd St. appears copied
from Texas Oil -- nomination address used).
Evidence: NPS nomination Section 7 + Photos in shared Wyoming NPS cache
(fetched 2026-12-31; SW front/SE side, SW front with ramp, south additions).
Two-story rectangular red common-bond brick factory/warehouse, flat roof,
north half 56x32 ft and south half 64x33.5 ft, raised concrete foundation;
west facade on Reed Ave with raised brick watertable, raised-brick story
band, cement-capped parapet signboard, pedestrian entrance at north end
(converted window bay) and main entrance at south end (converted freight
door) with steel ramp; regularly spaced 1-over-1 windows with brick sills
and steel lintels; east rear freight doors/dock and faded Farmers Creamery
sign; north freight doors converted to windows; south arched bricked
entries; elongated one-story cement-block south addition 48x16 ft with
overhead door and lower shed-roof brick coal bin 24x14 ft west of it.
Match: top candidate 6f076280 v2 named Laramie County Milk Producers
Cooperative Association, 495.8 m2; outline stepped main block approx
20.6x20.5 m plus south additions matches documented halves/additions.
footprintProblem none. ANG=26: u NE, v NW; west facade u approx -10.
No generator, no photo textures, no Mapillary. Stage 5 fix (judge
stage-3 HELD 3.4): full-length steel ramp, slim signboard, perimeter-only
banding, eave lowered 7.8->7.3 m. Pending re-judge."""
FOOTPRINTS=[{'gersId': '6f076280-fa73-4f76-8c02-0a7147d486f0', 'version': 2, 'outline': [[-104.8260362, 41.1369816], [-104.8262195, 41.1369155], [-104.8261255, 41.1367461], [-104.8260808, 41.1367589], [-104.8260439, 41.1367008], [-104.8260038, 41.1367113], [-104.8259684, 41.1366602], [-104.8259021, 41.1366811], [-104.8259776, 41.136796], [-104.8259052, 41.1368273], [-104.8259607, 41.1369074], [-104.8259884, 41.1368981], [-104.8260362, 41.1369816]]}]
REF="03001026"; NAME='Laramie County Milk Producers Cooperative Association'
GERS="6f076280-fa73-4f76-8c02-0a7147d486f0"
WALL=[0.58, 0.35, 0.27, 1]; ROOF=[0.31, 0.29, 0.27, 1]; ACCENT=[0.2, 0.22, 0.25, 1]
TEXTURE="brick"
ANCHOR=(-104.8260177, 41.1367987)
WKB="0103000000010000000d000000fa13f0c6dd345ac0ae13f29c8891444051f4c0c7e0345ac0626875728691444011397d3ddf345ac083ad6de580914440a0f60082de345ac0ed77cd5081914440dce33be7dd345ac024ab6c697f914440cad70a3fdd345ac0303f81c17f914440e26190aadc345ac019d5d8147e914440a74c7b94db345ac09b3d2bc47e914440a1ce26d1dc345ac09f1c0588829144402ae67ba1db345ac09959958e839144400092448adc345ac04aca822e86914440063873fedc345ac039317fe085914440fa13f0c6dd345ac0ae13f29c88914440"
ANG=26
NOTE='Two-story brick factory/warehouse with south additions; stage-5 eave 7.3 m / parapet 7.6 m re-checked against photos (Overture height 5.93 m reads low for two stories plus signboard parapet); pending re-judge (see README).'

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
def sculptor(cx,cy):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(cx,cy); return s
def win(s,u,v,w,h0,h1,kind="rect",mat="accent",face="S"):
    if face in "SN": seg=((u-w/2,v),(u+w/2,v))
    else: seg=((u,v-w/2),(u,v+w/2))
    s.win(seg,0.5,w,h0,h1,kind,mat=mat)


EAVE=7.3; TOTAL=7.6
SOUTH=(-10.7,9.9,-1.5,8.8); NORTH=(-9.5,7.5,8.8,19.0)
CEMENT=(-3.0,3.0,-15.9,-1.5); COAL=(-6.7,-3.2,-9.2,-1.6)
def build(stage=5):
    s=sculptor(0,8.75)
    # Stage 1 massing: stepped two-story main block, cement-block
    # south addition, shed-roof coal bin, flat roofs.
    for rect in (SOUTH,NORTH):
        s.prism([(rect[0],rect[2]),(rect[1],rect[2]),(rect[1],rect[3]),(rect[0],rect[3])],0,EAVE,mat="wall",cap="roof")
    s.prism([(CEMENT[0],CEMENT[2]),(CEMENT[1],CEMENT[2]),(CEMENT[1],CEMENT[3]),(CEMENT[0],CEMENT[3])],0,3.4,mat="trim",cap="roof")
    s.prism([(COAL[0],COAL[2]),(COAL[1],COAL[2]),(COAL[1],COAL[3]),(COAL[0],COAL[3])],0,2.7,mat="wall")
    s.roof_shed_u(COAL[0],COAL[1],COAL[2],COAL[3],3.1,2.7,over=0.15)
    if stage<2: return s
    # Stage 2 openings: west facade window rhythm and entrances/ramp,
    # east rear windows/freight doors, north/south bricked entries,
    # south addition overhead door.
    for v in (1.8,4.3,6.8):
        win(s,-10.7,v,1.0,1.5,3.2,face="W"); win(s,-10.7,v,1.0,4.55,6.25,face="W")
    for v in (10.8,13.3,15.8):
        win(s,-9.5,v,1.0,1.5,3.2,face="W"); win(s,-9.5,v,1.0,4.55,6.25,face="W")
    win(s,-9.5,17.9,1.1,0.9,3.2,"door",face="W")
    win(s,-10.7,0.0,1.6,1.0,3.4,"door",face="W")
    # entry ramp itself is the stage-5 fix below (full length, photo)
    for v in (0.5,3.0,5.5,8.0):
        win(s,9.9,v,1.0,4.55,6.25,face="E")
    for v in (11.0,14.0,17.0):
        win(s,7.5,v,1.0,1.5,3.2,face="E"); win(s,7.5,v,1.0,4.55,6.25,face="E")
    for v in (1.5,6.0):
        win(s,9.9,v,2.2,0.4,3.2,"door",face="E")
    s.box(9.9,11.1,0.5,7.0,0,0.8,"trim")       # east loading dock
    for u in (-6,-2,2,5):
        win(s,u,19.0,1.0,4.55,6.25,face="N")
    win(s,-7.5,19.0,1.1,0.4,2.8,face="N")
    for u in (-8.5,7.0):
        win(s,u,-1.5,1.2,0.6,3.0,"arch",face="S")
        win(s,u,-1.5,1.2,4.0,6.1,"arch",face="S")
    win(s,0,-15.9,3.0,0.1,2.9,"door",face="S")
    win(s,-5.0,-9.2,1.0,0.2,2.3,"door",face="S")
    if stage<3: return s
    # Stage 3 materials, stage-5 slimmed: signboard west/south only
    # (lettering abstracted), raised-brick story band and watertable,
    # brick parapet with cement cap. Banding follows the exposed
    # perimeter of the stepped halves only -- never the shared
    # v=8.8 junction -- so no stripe crosses the roof or base.
    PERIM=[((-10.7,-1.5),(-10.7,8.8)),((-10.7,8.8),(-9.5,8.8)),
           ((-9.5,8.8),(-9.5,19.0)),((-9.5,19.0),(7.5,19.0)),
           ((7.5,19.0),(7.5,8.8)),((7.5,8.8),(9.9,8.8)),
           ((9.9,8.8),(9.9,-1.5)),((9.9,-1.5),(-10.7,-1.5))]
    for p,q in PERIM:
        s.seg(p,q,7.25,7.6,"wall",off=0.12)   # brick parapet strip
        s.seg(p,q,7.52,7.6,"trim",off=0.16)   # cement cap
        s.seg(p,q,0,0.85,"trim",off=0.08)     # watertable/base
    # Slim pale signboard 6.5-7.25 (stage 3: 6.75-8.1 incl. parapet),
    # under the dark brick parapet strip as photographed.
    s.box(-10.82,-10.62,-1.5,8.8,6.5,7.25,"trim")
    s.box(-9.62,-9.42,8.8,19.0,6.5,7.25,"trim")
    s.box(-10.7,9.9,-1.62,-1.42,6.5,7.25,"trim")
    s.box(-10.82,-10.62,-1.5,8.8,3.45,3.8,"wall")
    s.box(-9.62,-9.42,8.8,19.0,3.45,3.8,"wall")
    s.band(*CEMENT,3.15,3.4,mat="wall",off=0.1)
    if stage<5: return s
    # Stage 5 fix -- largest discrepancy: the inclined steel
    # handicapped ramp (1995) runs diagonally along most of the west
    # facade from the raised south-end main entrance down northward
    # to near the north pedestrian bay, with black railings; a short
    # stair flight drops south from the entrance platform. Deck
    # follows the stepped west wall (south half proud at u=-10.7,
    # north half recessed at u=-9.5), 1.55 m wide, platform 0.9 m.
    # One visual flat roof plane over both halves (two coplanar quads
    # at the stepped outline) so the half junction leaves no stripe.
    for u0,u1,v0,v1 in (SOUTH,(NORTH[0],NORTH[1],NORTH[2]-0.2,NORTH[3])):
        s.B.roof_quad("roof",(s.T(u0,v0),7.32),(s.T(u1,v0),7.32),
                      (s.T(u1,v1),7.32),(s.T(u0,v1),7.32))
    def quad(pts):
        s.B.g.quad("accent",*[[s.T(u,v)[0],h,-s.T(u,v)[1]] for u,v,h in pts])
    RAMP=[(-12.25,-10.7,1.1,0.9),(-12.25,-10.7,8.8,0.48),
          (-11.05,-9.5,9.6,0.43),(-11.05,-9.5,15.2,0.12),
          (-11.05,-9.5,15.9,0.12)]  # outer u, inner u, v, deck h
    s.box(-12.25,-10.7,-0.9,1.1,0,0.9,"accent")  # entrance platform
    for (uo0,ui0,v0,h0),(uo1,ui1,v1,h1) in zip(RAMP,RAMP[1:]):
        quad([(uo1,v1,h1),(uo0,v0,h0),(ui0,v0,h0),(ui1,v1,h1)])  # deck
        quad([(uo1,v1,h1-0.2),(uo0,v0,h0-0.2),(uo0,v0,h0),(uo1,v1,h1)])  # skirt
        # inclined top + mid rails on the outer edge
        for dh in (0.82,0.45):
            quad([(uo1+0.02,v1,h1+dh),(uo0+0.02,v0,h0+dh),
                  (uo0+0.02,v0,h0+dh+0.08),(uo1+0.02,v1,h1+dh+0.08)])
        n=max(2,int((v1-v0)/0.55))
        for i in range(n+1):  # balusters + support posts
            f=i/n; uo=uo0+(uo1-uo0)*f; v=v0+(v1-v0)*f; h=h0+(h1-h0)*f
            s.box(uo-0.025,uo+0.025,v-0.025,v+0.025,h,h+0.9,"accent")
            if i%3==0 and h>0.3:
                s.box(uo+0.08,uo+0.17,v-0.045,v+0.045,0,h-0.15,"accent")
    # platform outer railing (v=-0.9..1.1 at deck 0.9)
    quad([(-12.23,1.1,1.72),(-12.23,-0.9,1.72),(-12.23,-0.9,1.8),(-12.23,1.1,1.8)])
    for i in range(5):
        v=-0.9+0.5*i
        s.box(-12.275,-12.225,v-0.025,v+0.025,0.9,1.8,"accent")
    # stair flight south from the platform to grade
    for i in range(5):
        top=0.75-0.15*i; v1=-0.9-0.32*i
        s.box(-12.25,-10.7,v1-0.32,v1,0,top,"accent")
        s.box(-12.275,-12.225,v1-0.16,v1-0.11,top,top+0.9,"accent")
    quad([(-12.23,-0.9,1.72),(-12.23,-2.5,0.87),(-12.23,-2.5,0.95),(-12.23,-0.9,1.8)])
    return s


SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,NOTE)
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    # Final script builds the stage-5 candidate only; rounds/stage-1..3
    # on disk are the judged rounds and are not rewritten.
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
