#!/usr/bin/env python3
"""Mt. Sinai Synagogue, 2610 Pioneer Ave., Cheyenne (100001575).
Evidence: NPS nomination Section 7 + embedded exterior photos viewed
2026-12-31 (east facade/entry, east+south, SE corner, south elevation,
NW corner/north). Mid-Century Modern, 1950, approx 13,000 sq ft, mostly
one story with two-story main sanctuary on the south portion; steel frame,
extruded red brick running bond on a stone water-table base, flat roofs
at varying heights with native copper cornice trim, no overhang, large
undecorated walls; east facade one-story lobby with lower flat roof
extending over three sets of large wooden doors (approx 3x10 ft each,
small windows), granite inscription panels flanking, Star of David in
brick/red granite centered on the sanctuary above the doors, ribbon
stained glass at the top of the northern east wall; south elevation tall
sanctuary wall with full-height stained-glass windows at both ends,
ribbon stained glass under the roofline, emergency door west; west
elevation plain brick, kitchen casement/awning windows and door in the
one-story NW portion, tall two-story brick chimney at NW corner; north
elevation one story, nine bays of windows/doors, full-height stained
glass at east end, sanctuary ribbon stained glass above; brick planter
along facade/south.
Match: top candidate named 'Mt. Sinai Synagogue', point-in-footprint,
name-sim 1.00; footprintProblem: none (checked). Frame u NE / v NW
(ANG 26); east facade u-max, sanctuary v-min (south half), north
elevation v-max, chimney NW (u-min/v-max). Origin = footprint ring
vertex-mean, never NRHP point. Stage 1 massing, 2 openings, 3 materials;
candidate = stage 3. No generator, no photo textures, no Mapillary.
Pending judge."""
FOOTPRINTS=[{'gersId': '848c2623-b93f-4da3-940a-dd787c5b0a97', 'version': 3, 'outline': [[-104.8237994, 41.1411224], [-104.8241949, 41.1409727], [-104.8240006, 41.1406815], [-104.8236391, 41.1408184], [-104.8237295, 41.1409538], [-104.8236954, 41.1409667], [-104.8237994, 41.1411224]]}]
REF="100001575"; NAME="Mt. Sinai Synagogue"
GERS="848c2623-b93f-4da3-940a-dd787c5b0a97"
ANG=26; EAVE=8.5; TOTAL=10.5
WALL=[0.86, 0.54, 0.40, 1]; ROOF=[0.20, 0.18, 0.17, 1]; ACCENT=[0.30, 0.48, 0.58, 1]
TEXTURE="brick"
HEIGHT_NOTE="One-story lobby/social-hall block approx 4.2 m; two-story main sanctuary (south half) 8.5 m estimated from photos; NW brick chimney 10.5 m. Footprint height 5.35 m is between the two masses."
ANCHOR=(-104.8238432, 41.1409193)
WKB="01030000000100000007000000b95d1e21b9345ac0d45d7e4c10924440eb41f79bbf345ac07d10b8640b9244409a38036dbc345ac07cd3f4d9019244403d8dc580b6345ac068565b560692444007d0effbb7345ac09b9f2cc60a9244406737e96cb7345ac09b2963320b924440b95d1e21b9345ac0d45d7e4c10924440"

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

BASE=[(13.1,18.6),(-23.9,18.2),(-23.4,-17.8),(10.5,-17.5),(10.2,-0.7),(13.4,-0.7)]
SANC=(-22.5,9.0,-17.5,1.0)
def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    # Stage 1: one-story square-plan block on the outline, two-story
    # sanctuary mass over the south half, NW chimney.
    s.prism(BASE,0,4.2,mat="wall",cap="roof")
    s.prism([(SANC[0],SANC[2]),(SANC[1],SANC[2]),(SANC[1],SANC[3]),(SANC[0],SANC[3])],0,8.5,mat="wall",cap="roof")
    s.box(-23.8,-21.9,15.8,17.7,0,10.5,"wall")
    if stage<2: return s
    # Stage 2: east entry -- three wooden door sets under the extended
    # lobby roof, inscription panels, Star of David above on sanctuary.
    s.box(9.0,11.6,-14.5,-2.0,4.05,4.4,"roof")
    for v in (-11.5,-8.2,-4.9):
        s.box(10.35,10.62,v-1.35,v+1.35,0.15,3.55,"roof")
        Wu(s,10.62,v,0.7,2.2,3.1,out=1)
    s.box(10.4,10.6,-16.5,-13.2,2.9,3.5,"trim")
    s.box(10.4,10.6,-3.2,0.1,2.9,3.5,"trim")
    # Star of David: two opposed triangles of trim bars + granite disc.
    for dv,dh in [(0,1.05),(-0.9,-0.55),(0.9,-0.55),(0,-1.05),(-0.9,0.55),(0.9,0.55)]:
        s.box(9.0,9.22,-8.2+dv-0.16,-8.2+dv+0.16,6.6+dh-0.16,6.6+dh+0.16,"trim")
    Wu(s,9.22,-8.2,0.55,6.32,6.88,out=1,kind="disc",mat="trim")
    # Ribbon stained glass: east-north, south top, sanctuary north.
    for v in frange(3,17,2.6): Wu(s,13.3,v,1.9,3.0,4.0,out=1)
    for u in frange(-19,8,3.4): Wv(s,u,-17.5,2.6,6.9,8.1,out=-1)
    for u in frange(-19,8,3.4): Wv(s,u,1.0,2.6,6.2,7.6,out=1)
    # Full-height stained glass at south ends + north-east end.
    Wv(s,-20.5,-17.5,3.0,0.5,7.6,out=-1); Wv(s,6.5,-17.5,3.0,0.5,7.6,out=-1)
    Wv(s,11.0,18.5,3.0,0.5,4.0,out=1)
    Wv(s,-18.0,-17.5,1.1,0.1,2.6,out=-1,kind="door")
    # North elevation nine bays; west kitchen windows + door.
    for u in frange(-20,8,3.6): Wv(s,u,18.4,2.2,1.1,3.4,out=1)
    for u in (-14,2): Wv(s,u,18.4,1.1,0.1,2.7,out=1,kind="door")
    for v in (5,9.5,14): Wu(s,-23.7,v,2.4,1.2,3.2,out=-1)
    Wu(s,-23.7,2.0,1.1,0.1,2.6,out=-1,kind="door")
    if stage<3: return s
    # Stage 3: stone water table, copper cornice bands, brick planter.
    s.band(-23.6,13.2,-17.6,18.4,0,0.85,mat="trim",off=0.1)
    s.band(SANC[0],SANC[1],SANC[2],SANC[3],8.15,8.55,mat="trim",off=0.14)
    s.band(-23.6,13.2,-17.6,18.4,3.9,4.25,mat="trim",off=0.12)
    s.box(10.6,11.7,-17.5,0.5,0,0.9,"wall")
    s.box(-10,11.7,-18.7,-17.6,0,0.9,"wall")
    if stage<5: return s
    # Stage 5 fix (judge 3.3): east facade signature elements at photo
    # proportion. Three large golden/tan wooden door sets, full height
    # under a clearly extended dark lobby roof, panel divisions and
    # small windows, inscription panels flanking under the roofline.
    s.box(8.8,12.1,-15.8,-0.7,3.95,4.38,"roof")
    s.box(11.95,12.15,-15.8,-0.7,3.8,4.38,"trim")
    for v in (-11.5,-8.2,-4.9):
        s.box(10.45,10.9,v-1.58,v+1.58,0.08,3.92,"trim")
        for h in (1.02,1.94,2.86):
            s.box(10.9,10.98,v-1.58,v+1.58,h,h+0.09,"roof")
        s.box(10.9,10.98,v-0.05,v+0.05,0.08,3.92,"roof")
        for dv in (-0.8,0.8):
            for h in (0.55,1.47,2.39,3.3):
                s.box(10.9,10.97,v+dv-0.32,v+dv+0.32,h,h+0.3,"accent")
    for v0,v1 in ((-17.2,-13.4),(-3.1,0.3)):
        s.box(10.5,10.82,v0,v1,2.92,3.68,"trim")
        for v in frange(v0+0.35,v1-0.3,0.55):
            s.box(10.82,10.9,v-0.13,v+0.13,3.14,3.46,"roof")
    # Star of David as an actual six-pointed star: two opposed
    # triangle outlines in pale stone on the sanctuary east wall
    # (u=9.0) centred above the doors, granite disc at its centre.
    def quad(pts,mat="trim"):
        s.B.g.quad(mat,*[[s.T(u,v)[0],h,-s.T(u,v)[1]] for u,v,h in pts])
    def bar(p,q,w=0.24):
        import math as _m
        dv,dh=q[0]-p[0],q[1]-p[1]; L=_m.hypot(dv,dh)
        nv,nh=-dh/L*w/2,dv/L*w/2
        quad([(9.12,p[0]+nv,p[1]+nh),(9.12,q[0]+nv,q[1]+nh),
              (9.12,q[0]-nv,q[1]-nh),(9.12,p[0]-nv,p[1]-nh)])
    cv,ch,R=-8.2,6.65,1.55
    up=[(cv,ch+R),(cv-R*0.87,ch-R*0.5),(cv+R*0.87,ch-R*0.5)]
    dn=[(cv,ch-R),(cv-R*0.87,ch+R*0.5),(cv+R*0.87,ch+R*0.5)]
    for tri in (up,dn):
        for i in range(3): bar(tri[i],tri[(i+1)%3])
    Wu(s,9.14,cv,0.6,ch-0.3,ch+0.3,out=1,kind="disc",mat="trim")
    # Ribbon and full-height stained glass strengthened as continuous
    # accent glazing with dark divisions (south, east-north, north).
    s.box(-19.5,7.5,-17.82,-17.5,6.85,8.15,"accent")
    for u in frange(-19.5,8,2.25):
        s.box(u-0.06,u+0.06,-17.9,-17.8,6.85,8.15,"roof")
    for u in (-20.5,6.5):
        s.box(u-1.55,u+1.55,-17.82,-17.5,0.45,7.65,"accent")
        s.box(u-0.06,u+0.06,-17.9,-17.8,0.45,7.65,"roof")
        for h in (2.2,4.0,5.8):
            s.box(u-1.55,u+1.55,-17.9,-17.8,h,h+0.1,"roof")
    s.box(13.05,13.38,2.5,17.5,2.95,4.05,"accent")
    for v in frange(2.5,17.5,2.15):
        s.box(13.36,13.44,v-0.06,v+0.06,2.95,4.05,"roof")
    s.box(-19.5,7.5,1.0,1.32,6.15,7.65,"accent")   # sanctuary north ribbon
    # North nine-bay rhythm and west kitchen windows, verified large.
    for u in frange(-20,8.5,3.55):
        s.box(u-1.15,u+1.15,18.35,18.68,1.05,3.45,"accent")
        s.box(u-0.06,u+0.06,18.66,18.74,1.05,3.45,"roof")
    s.box(9.4,12.6,18.35,18.68,0.45,4.05,"accent")  # north-east full-height
    for v in (5,9.5,14):
        s.box(-23.95,-23.62,v-1.25,v+1.25,1.15,3.25,"accent")
        s.box(-24.02,-23.93,v-0.06,v+0.06,1.15,3.25,"roof")
    # Stone water table, dark copper cornice on both roof levels,
    # brighter extruded brick in WALL, dark flat roofs in ROOF.
    s.band(-23.6,13.2,-17.6,18.4,0,0.92,mat="trim",off=0.2)
    s.band(SANC[0],SANC[1],SANC[2],SANC[3],8.12,8.58,mat="roof",off=0.22)
    s.band(-23.6,13.2,-17.6,18.4,3.88,4.3,mat="roof",off=0.2)
    s.box(10.55,11.85,-17.5,0.5,0,0.95,"wall")
    s.box(-10,11.85,-18.85,-17.55,0,0.95,"wall")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,HEIGHT_NOTE)
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    # Final script builds the stage-5 candidate only; rounds/stage-1..3
    # on disk are the judged rounds and are not rewritten.
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
