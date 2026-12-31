#!/usr/bin/env python3
"""Mercy Hospital (14000504), 1615 8th St., S., Nampa, Idaho.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cached tranche2-15).
Two-story plus daylight basement T-shaped Mission Revival brick hospital; original building five bays with projecting center/end bays, curvilinear shaped parapets, pent barrel-tile roofs over recessed bays, arched recessed windows with soldier-course arches and terra cotta diamonds/crosses, four 1-over-1 sash per recessed bay per floor, blind-arched windows in projecting bays, 1959 enclosed entry addition projecting ~20ft, sun porch at southeast end, Ross Wing rear additions 1936/1957. Photos show brick facade, shaped parapets and rear wings.
MATCH: 57-point complex outline (1663m2) 7.0m from point is the hospital complex; original five-bay block modelled at front (NE) with rear wings demoted, flagged one-of-several.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 137.1deg, model 36.0x14.0m offset (0,-13) from anchor.
No procedural generator; explicit dimensions from evidence above. Plain sash helper only (no fan-triangulated panes)."""
import math, sys
from pathlib import Path
REF="14000504"; NAME='Mercy Hospital'; GERS="8805a50a-8c3c-4191-8cd5-f296dd0c076b"
ANG=137.1; EAVE=9.2; TOTAL=11.2; W=36.0; D=14.0; CU=0; CV=-13
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.52, 0.31, 0.24, 1]; ROOF=[0.46, 0.28, 0.2, 1]  # muted tile, not bright red slab
ACCENT=[0.10,0.14,0.18,1]; TEXTURE="brick"
ANCHOR=(-116.56247760701754,43.570078757894734)
FOOTPRINTS=[
 {'gersId': '8805a50a-8c3c-4191-8cd5-f296dd0c076b', 'version': 1, 'outline': [[-116.5629235, 43.5699778], [-116.5628574, 43.5699331], [-116.5628757, 43.569919], [-116.5627845, 43.5698572], [-116.5627601, 43.5698761], [-116.562749, 43.5698686], [-116.5627019, 43.5699051], [-116.5626862, 43.5698945], [-116.5626083, 43.5699548], [-116.562625, 43.5699661], [-116.5625765, 43.5700037], [-116.5625855, 43.5700098], [-116.5625554, 43.5700331], [-116.5625386, 43.5700217], [-116.5624601, 43.5700822], [-116.5624772, 43.5700939], [-116.562439, 43.5701234], [-116.5623977, 43.570124], [-116.5623581, 43.5700969], [-116.5623737, 43.5700849], [-116.5622954, 43.5700313], [-116.5622797, 43.5700434], [-116.5622073, 43.5699938], [-116.562223, 43.5699818], [-116.5621768, 43.5699502], [-116.5621508, 43.5699701], [-116.5621263, 43.5699533], [-116.5620401, 43.5700196], [-116.5620746, 43.5700431], [-116.5620152, 43.5700887], [-116.5620373, 43.5701038], [-116.5620216, 43.5701159], [-116.5620988, 43.5701685], [-116.5621136, 43.5701571], [-116.5621557, 43.5701858], [-116.5621403, 43.5701976], [-116.5622197, 43.5702516], [-116.5622351, 43.5702396], [-116.5622509, 43.5702503], [-116.5622616, 43.570242], [-116.5623472, 43.5703], [-116.5624305, 43.5702354], [-116.5625228, 43.570298], [-116.562569, 43.5702623], [-116.5625857, 43.5702736], [-116.5626589, 43.5702168], [-116.5626434, 43.5702063], [-116.5626968, 43.5701648], [-116.5627133, 43.570176], [-116.5627865, 43.5701192], [-116.5627706, 43.5701084], [-116.5628038, 43.5700827], [-116.5627963, 43.5700776], [-116.5628157, 43.5700625], [-116.562831, 43.5700729], [-116.5629055, 43.5700151], [-116.5628894, 43.5700042], [-116.5629235, 43.5699778]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000003a00000097a949f006245dc017395508f5c84540f1530bdb05245dc036b45c91f3c84540a4cdcc2706245dc03c2f151bf3c84540878c47a904245dc0f0b1aa14f1c84540993ff04204245dc0d22236b3f1c84540d4b6611404245dc037024c74f1c845406979d44e03245dc06c297ba6f2c8454046bafa0c03245dc0cbd58f4df2c84540523d3ec601245dc05f196547f4c845405eba490c02245dc012aa2fa6f4c84540e23fdd4001245dc0ac0c99e1f5c845400bed9c6601245dc023b3c414f6c845400b4c5de800245dc09a1139d8f6c84540356fe6a100245dc052c19778f6c8454083b3a558ff235dc010841a74f8c84540b9af5ea0ff235dc0161340d6f8c84540adbf2500ff235dc098d7b6cdf9c845401f36ec52fe235dc01555bfd2f9c845400109d4acfd235dc087866aeff8c845405a6842eefd235dc0c2b8c08af8c845403d6cd8a5fc235dc022991fc9f6c845401aadfe63fc235dc07c26a02ef7c84540a3c45334fb235dc01df68c8ef5c84540c7832d76fb235dc05928e329f5c845407aa466b4fa235dc0a1acce20f4c84540e55a5947fa235dc05399bdc7f4c845402dae96e0f9235dc0a7dfcf3af4c8454099220a77f8235dc01d0afa66f6c84540633abe07f9235dc0bde71b2cf7c84540b7f6990ef8235dc0da28a1aaf8c8454075a84b6bf8235dc0a4294c29f9c8454051e97129f8235dc0fdb6cc8ef9c84540bcc73e6df9235dc0cd5a0a48fbc84540c22852abf9235dc0860a69e8fac84540a4b0e65bfa235dc061d229d9fbc84540df104f1bfa235dc0fc20263cfcc84540af2a5668fb235dc0ef3e2201fec8454073caeda8fb235dc02b71789cfdc8454061e932ebfb235dc060843af6fdc84540fcf21318fc235dc01f679ab0fdc84540d23f1c7ffd235dc054742497ffc8454078f17edcfe235dc0c0023d79fdc845404750a15f00245dc0b37c5d86ffc84540942f682101245dc02552e45afec84540a0ac736701245dc0d7e2aeb9fec845406a93799a02245dc09cd035ddfcc84540db93765902245dc0913c2185fcc845401664703903245dc04aaa0029fbc845408d21a57e03245dc0677bf486fbc845405708abb104245dc02d697baaf9c845409e89fa6e04245dc06396e24ff9c8454021c43afa04245dc0f8414c78f8c84540d4b3c5da04245dc05117844df8c84540394b242c05245dc08716d9cef7c84540338b506c05245dc0feea1626f8c84540444fcaa406245dc0f35c3a41f6c84540f710436106245dc094cacae5f5c8454097a949f006245dc017395508f5c84540",-116.56247760701754,43.570078757894734)
T,_th=uv_transform(ANG)
def sash(s,u,v,w,h0,h1,face='S',bar=True):
    # plain rectangular sash: trim frame + dark glazing + optional meeting rail
    if face in 'SN':
        s.box(u-w/2-0.09,u+w/2+0.09,v-0.055,v+0.055,h0-0.09,h1+0.09,mat='trim')
        s.box(u-w/2,u+w/2,v-0.085,v+0.085,h0,h1,mat='accent')
        if bar: s.box(u-w/2,u+w/2,v-0.095,v+0.095,(h0+h1)/2-0.035,(h0+h1)/2+0.035,mat='trim')
    else:
        s.box(u-0.055,u+0.055,v-w/2-0.09,v+w/2+0.09,h0-0.09,h1+0.09,mat='trim')
        s.box(u-0.085,u+0.085,v-w/2,v+w/2,h0,h1,mat='accent')
        if bar: s.box(u-0.095,u+0.095,v-w/2,v+w/2,(h0+h1)/2-0.035,(h0+h1)/2+0.035,mat='trim')
def door(s,u,v,w,h0,h1,face='S'):
    if face in 'SN':
        s.box(u-w/2-0.09,u+w/2+0.09,v-0.06,v+0.06,h0,h1+0.09,mat='trim')
        s.box(u-w/2,u+w/2,v-0.09,v+0.09,h0,h1,mat='accent')
    else:
        s.box(u-0.06,u+0.06,v-w/2-0.09,v+w/2+0.09,h0,h1+0.09,mat='trim')
        s.box(u-0.09,u+0.09,v-w/2,v+w/2,h0,h1,mat='accent')
def _P3(u,v,h):
    x,y=T(u,v); return [x,h,-y]
def quad(s,pts,mat='roof'):
    s.B.g.quad(mat,*[_P3(u,v,h) for u,v,h in pts],u=3,v=2)
def tri(s,pts,mat='wall'):
    s.B.g.triangle(mat,*[_P3(u,v,h) for u,v,h in pts])
def arch(s,u,v,w,h0,h1,face='S'):
    # plain segmental-arch sash built from strips: no fan/X triangulation
    spring=h1-w*0.32
    sash(s,u,v,w,h0,spring,face=face)
    for k in range(5):
        off=(k-2)*w/5; hh=spring+(h1-spring)*(1-(off/(w/2))**2)**0.5
        if face in 'SN':
            s.box(u+off-w/10-0.05,u+off+w/10+0.05,v-0.06,v+0.06,spring-0.05,hh+0.07,mat='trim')
            s.box(u+off-w/10,u+off+w/10,v-0.085,v+0.085,spring-0.05,hh,mat='accent')
        else:
            s.box(u-0.06,u+0.06,v+off-w/10-0.05,v+off+w/10+0.05,spring-0.05,hh+0.07,mat='trim')
            s.box(u-0.085,u+0.085,v+off-w/10,v+off+w/10,spring-0.05,hh,mat='accent')

def massing():
    s=UVSculptor(PTS,T,_th)
    s.box(U0,U1,V0,V1,0,1.6,mat='trim')  # daylight basement
    s.walls(U0,U1,V0,V1,1.6,EAVE)
    s.box(U0+0.8,U1-0.8,V0+1.4,V1-0.5,EAVE-0.18,EAVE+0.08,mat='roof')  # low tile roof inset behind parapets
    s.band(U0,U1,V0,V1,EAVE-0.05,EAVE+0.42,mat='wall',off=0.06)  # brick parapet hiding roof edge
    for du in (-15.5,0,15.5): s.box(CU+du-3.4,CU+du+3.4,V0-0.5,V0+2.2,1.6,EAVE+0.7,mat='wall')  # projecting brick bays (was cream trim)
    s.walls(CU-4.5,CU+4.5,V1,V1+13,1.6,7.4)  # Ross Wing rear, demoted/shrunk
    s.box(CU-4.1,CU+4.1,V1+0.4,V1+12.6,7.4,7.58,mat='roof')
    s.band(CU-4.5,CU+4.5,V1,V1+13,7.4,7.8,mat='wall',off=0.05)
    s.walls(CU-2.5,CU+2.5,V0-5.2,V0-0.5,0,3.3,mat='wall')  # 1959 entry addition, demoted brick
    s.box(CU-2.2,CU+2.2,V0-4.9,V0-0.8,3.3,3.46,mat='roof')
    s.band(CU-2.5,CU+2.5,V0-5.2,V0-0.5,3.3,3.68,mat='wall',off=0.05)
    return s
def openings(s):
    for bay in (-8.2,8.2):
     for k in range(4):
      u=CU+bay-2.4+k*1.6
      arch(s,u,V0,0.95,2.2,4.7); arch(s,u,V0,0.95,5.8,8.5)  # arched recessed bay sash
    for du in (-15.5,15.5):
     for k in (-1.3,1.3): arch(s,CU+du+k,V0-0.5,1.0,5.8,8.5)  # blind-arched upper, seated on bay front
    for k in (-2.0,0,2.0): arch(s,CU+k,V0-0.5,1.1,5.8,8.7)
    door(s,CU,V0-5.25,1.8,0.1,3.0)
    for du in (-12,-6,6,12): sash(s,CU+du,V1,1.0,5.8,8.4)
    return s
def features(s):
    for du in (-15.5,0,15.5):  # curvilinear Mission parapet, tall stepped profile
     # between end piers, concrete coping caps; proud of bay front (V0-0.5)
     for (hw,h0,h1) in ((3.3,EAVE+0.35,EAVE+0.95),(2.6,EAVE+0.95,EAVE+1.5),
                        (1.7,EAVE+1.5,EAVE+1.9),(0.9,EAVE+1.9,TOTAL)):
      s.box(CU+du-hw,CU+du+hw,V0-0.78,V0-0.18,h0,h1,mat='wall')
      s.box(CU+du-hw-0.09,CU+du+hw+0.09,V0-0.86,V0-0.10,h1-0.13,h1,mat='trim')  # coping
     for px in (-3.55,3.55):  # rectangular end piers with coping
      s.box(CU+du+px-0.3,CU+du+px+0.3,V0-0.82,V0-0.14,EAVE+0.35,EAVE+1.35,mat='wall')
      s.box(CU+du+px-0.4,CU+du+px+0.4,V0-0.9,V0-0.06,EAVE+1.35,EAVE+1.5,mat='trim')
     s.box(CU+du-0.26,CU+du+0.26,V0-0.84,V0-0.3,EAVE+0.95,EAVE+1.4,mat='trim')  # terra-cotta cross/diamond read
    for bay in (-8.2,8.2):  # pent barrel-tile roofs over recessed bays
     quad(s,[(CU+bay-3.6,V0-0.95,8.62),(CU+bay+3.6,V0-0.95,8.62),(CU+bay+3.6,V0+0.7,9.28),(CU+bay-3.6,V0+0.7,9.28)],mat='roof')
     s.box(CU+bay-3.6,CU+bay+3.6,V0-1.02,V0-0.86,8.44,8.66,mat='roof')
    s.band(U0,U1,V0,V1,8.72,8.92,mat='trim',off=0.07)  # thin decorative header band
    s.box(U1-0.4,U1+2.3,V0+1,V1-1,1.6,7.4,mat='wall')  # SE sun porch, brick/demoted
    s.roof_hip(U1-0.4,U1+2.3,V0+1,V1-1,7.4,8.25,1.1,over=0.22)
    return s
def build():
    return features(openings(massing()))
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.2m/total 11.2m (parapet) from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
