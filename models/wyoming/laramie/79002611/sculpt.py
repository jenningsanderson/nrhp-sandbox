#!/usr/bin/env python3
"""Castle on 19th Street, 1318 E. 19th St., Cheyenne (79002611).
Evidence: NPS nomination Section 7 + Photos in shared Wyoming NPS cache
(fetched 2026-12-31; photos viewed).
1914 Mission Style, massive two-story wood-frame cube finished in coarse
aggregate concrete, flat built-up roofs, parapets with curvilinear gables
(modified Stars-of-David), tower atop SE quarter (south/east elevations
flush with facades, pyramidal asphalted pressed-metal Spanish-tile-look
roof, exposed rafters, north roof-deck entrance), large south porte-cochere
(driveway under western third, rest veranda; viga/semicircular arches on
rectilinear pedestals, fine stucco-like concrete, roof deck above),
double-hung windows plus two large south plate windows, small west atrium
on brackets, north rear frame stair.
Match: top candidate 2457556a v2 named Castle on 19th Street, 178.7 m2,
dist 8.4 m, score 56.6; outline main cube approx 12x12 m plus south/west
porte-cochere strip. footprintProblem none. ANG=25: u NE, v NW; south
front at low v, east face at high u.
Anchor is the footprint ring vertex-mean, never NRHP point.
Stage 5 fix: porte arches opened (spandrel walls on pedestals, low
veranda wall, drive-through west bay), curvilinear-gable parapets with
actual star medallions, large plate windows, grouped small tower
lights, viga/rafter rows, lighter aggregate concrete vs pale stucco
porte. No generator, no photo textures, no Mapillary. Pending
re-judge."""
FOOTPRINTS=[{'gersId': '2457556a-0068-4ef4-9e07-3c5695ebe039', 'version': 2, 'outline': [[-104.8017026, 41.1413589], [-104.8017603, 41.1414565], [-104.8018928, 41.1414121], [-104.8018454, 41.1413319], [-104.8018844, 41.1413188], [-104.8018629, 41.1412824], [-104.8017367, 41.1413247], [-104.801748, 41.1413437], [-104.8017026, 41.1413589]]}]
REF="79002611"; NAME='Castle on 19th Street'
GERS="2457556a-0068-4ef4-9e07-3c5695ebe039"
WALL=[0.68, 0.59, 0.49, 1]; ROOF=[0.45, 0.25, 0.18, 1]; ACCENT=[0.18, 0.2, 0.24, 1]
TEXTURE="stucco"
ANCHOR=(-104.8018041, 41.1413536)
WKB="0103000000010000000900000090076c184f335ac0d03f660c18924440cbee6e0a50335ac03fa7203f1b92444077b92d3652335ac01c61acca19924440ad5c5e6f51335ac0d630e829179244400c4bf21252335ac0ad2704bc169244400cd8c4b851335ac00dc0ab8a1592444031a072a74f335ac0fa4e82ed169244408ae8d7d64f335ac0717fe48c1792444090076c184f335ac0d03f660c18924440"
ANG=25
NOTE='Two-story Mission cube, SE tower with pyramidal tile-look roof, south porte-cochere/veranda with open arches; eave 7.0 m, tower top 12.4 m estimated from photos; stage-5 fix, pending re-judge (see README).'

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
def rect(s,r,h0,h1,mat="wall",cap=None):
    s.prism([(r[0],r[2]),(r[1],r[2]),(r[1],r[3]),(r[0],r[3])],h0,h1,mat=mat,cap=cap)

EAVE=7.0; TOTAL=12.4
MAIN=(-4.0,8.0,-3.0,9.0); TOWER=(2.0,8.0,-3.0,3.0)
def build(stage=5):
    s=sculptor(2,3)
    # Stage 1 massing: concrete cube, SE tower + pyramid roof, south
    # porte-cochere/veranda slab on piers, west atrium bump.
    rect(s,MAIN,0,EAVE,cap="accent")
    rect(s,TOWER,EAVE,10.2)
    s.pyramid(5.0,0.0,3.4,3.4,10.2,TOTAL)
    s.box(-7.8,3.8,-5.3,-2.8,3.6,4.1,"wall")          # porte roof/deck
    s.box(-7.8,3.8,-5.45,-5.15,4.1,5.05,"trim")       # south parapet (pale stucco)
    s.box(-7.95,-7.65,-5.3,-2.8,3.6,4.75,"trim")      # west parapet return
    s.box(-7.8,3.8,-5.3,-2.8,0,0.16,"trim")           # porte/veranda floor
    for u in (-7.4,-3.8,-0.2,3.4):
        s.box(u-0.45,u+0.45,-5.45,-4.75,0,3.6,"wall") # arch pedestals
    # low veranda wall in the two eastern bays; western bay is the
    # open driveway (photo 2)
    for u in (-2.0,1.6):
        s.box(u-1.32,u+1.32,-5.42,-5.02,0.16,1.0,"trim")
        s.box(u-1.38,u+1.38,-5.48,-4.96,1.0,1.12,"wall")  # coping
    s.box(-4.9,-4.0,1.5,4.5,2.2,4.6,"wall")           # west atrium
    if stage<2: return s
    # Stage 2 openings: three semicircular porte arches, plate and
    # double-hung windows, tower windows, deck doors.
    # Stage 5: OPEN semicircular arches -- spandrel wall above each
    # arch curve between pedestals, arch ring trim, veranda depth and
    # drive-through visible; no filled arch panels.
    import math as _m
    def spandrel_s(cu):
        r=1.35; spring=2.25
        n=14
        for i in range(n):
            u0=cu-r+2*r*i/n; u1=cu-r+2*r*(i+1)/n; um=(u0+u1)/2
            hb=spring+_m.sqrt(max(0.0,r*r-(um-cu)**2))
            if hb<3.6:
                s.box(u0,u1,-5.45,-5.05,hb,3.62,"trim")
            # arch ring segment
            s.box(u0-0.02,u1+0.02,-5.52,-5.42,hb-0.16,hb+0.1,"wall")
    for u in (-5.6,-2.0,1.6):
        spandrel_s(u)
    # west arch (driveway side), spandrel along v
    r=1.08; spring=2.42; cv=-4.05; n=12
    for i in range(n):
        v0=cv-r+2*r*i/n; v1=cv-r+2*r*(i+1)/n; vm=(v0+v1)/2
        hb=spring+_m.sqrt(max(0.0,r*r-(vm-cv)**2))
        if hb<3.6:
            s.box(-7.95,-7.55,v0,v1,hb,3.62,"trim")
        s.box(-8.02,-7.92,v0-0.02,v1+0.02,hb-0.16,hb+0.1,"wall")
    s.box(-7.95,-7.55,-3.35,-2.8,0,3.6,"wall")  # west arch north pier (roof edge)
    for u in (-2.6,0.2):  # two large south plate windows, undivided
        s.box(u-1.02,u+1.02,-3.14,-2.98,0.92,3.38,"trim")
        s.box(u-0.92,u+0.92,-3.18,-3.02,1.02,3.28,"accent")
        s.box(u-0.05,u+0.05,-3.2,-3.04,1.02,3.28,"trim")   # plate mullions
        s.box(u-0.92,u+0.92,-3.2,-3.04,2.1,2.2,"trim")
    win(s,0.2,-3.0,1.1,4.3,6.6,"door",face="S")      # deck door
    win(s,-2.6,-3.0,1.0,4.6,6.5,face="S")
    for u in (4.2,6.2):
        win(s,u,-3.0,0.9,1.4,3.2,face="S"); win(s,u,-3.0,0.9,4.6,6.5,face="S")
    for u in (3.7,4.7,5.7):  # grouped small tower lights (photo 1)
        win(s,u,-3.0,0.52,8.55,9.55,face="S")
    for v in (0.0,4.0,7.0):
        win(s,8.0,v,1.0,1.4,3.2,face="E"); win(s,8.0,v,1.0,4.6,6.5,face="E")
    for v in (-1.7,-0.7,0.3):
        win(s,8.0,v,0.52,8.55,9.55,face="E")         # tower east
    for u in (-2.0,1.0,4.0):
        win(s,u,9.0,1.0,1.4,3.2,face="N"); win(s,u,9.0,1.0,4.6,6.5,face="N")
    win(s,5.0,3.0,1.0,7.2,9.4,"door",face="N")       # tower deck entrance
    for v in (6.5,8.0):
        win(s,-4.0,v,1.0,4.6,6.5,face="W")
    win(s,-4.9,3.0,1.6,2.6,4.3,face="W")             # atrium glass
    if stage<3: return s
    # Stage 3 materials: parapet bands, stepped curvilinear-gable
    # parapets with star discs, vigas/rafter tails, impost mouldings.
    s.band(*MAIN,EAVE-0.5,EAVE,mat="trim",off=0.1)
    s.band(*TOWER,9.7,10.2,mat="trim",off=0.1)
    # Stage 5: legible curvilinear (Mission) gables -- curved-shoulder
    # profile built in slices -- with actual six-point star medallions
    # (modified Stars-of-David), centred as in photo 2.
    import math as _m2
    def gable_s(cu,half,base,peak,v0,v1,mat="trim"):
        n=22
        for i in range(n):
            u0=cu-half+2*half*i/n; u1=cu-half+2*half*(i+1)/n; um=(u0+u1)/2
            f=abs(um-cu)/half
            h=base+(peak-base)*(max(0.0,1-f**4)**0.5)
            s.box(u0,u1,v0,v1,base-0.05,h,mat)
    def gable_e(cv,half,base,peak,u0,u1,mat="wall"):
        n=22
        for i in range(n):
            v0=cv-half+2*half*i/n; v1=cv-half+2*half*(i+1)/n; vm=(v0+v1)/2
            f=abs(vm-cv)/half
            h=base+(peak-base)*(max(0.0,1-f**4)**0.5)
            s.box(u0,u1,v0,v1,base-0.05,h,mat)
    def star_s(cu,v,hc,r=0.42):
        pts=[]
        for i in range(12):
            a=_m2.pi/2+i*_m2.pi/6; rr=r if i%2==0 else r*0.48
            pts.append((cu+rr*_m2.cos(a),hc+rr*_m2.sin(a)))
        c=[s.T(cu,v)[0],hc,-s.T(cu,v)[1]]
        for i in range(12):
            p=[s.T(pts[i][0],v)[0],pts[i][1],-s.T(pts[i][0],v)[1]]
            q=[s.T(pts[(i+1)%12][0],v)[0],pts[(i+1)%12][1],-s.T(pts[(i+1)%12][0],v)[1]]
            s.B.g.triangle("accent",c,p,q)
    def star_e(u,cv,hc,r=0.42):
        pts=[]
        for i in range(12):
            a=_m2.pi/2+i*_m2.pi/6; rr=r if i%2==0 else r*0.48
            pts.append((cv+rr*_m2.cos(a),hc+rr*_m2.sin(a)))
        c=[s.T(u,cv)[0],hc,-s.T(u,cv)[1]]
        for i in range(12):
            p=[s.T(u,pts[i][0])[0],pts[i][1],-s.T(u,pts[i][0])[1]]
            q=[s.T(u,pts[(i+1)%12][0])[0],pts[(i+1)%12][1],-s.T(u,pts[(i+1)%12][0])[1]]
            s.B.g.triangle("accent",c,p,q)
    gable_s(-1.0,1.9,5.0,6.25,-5.45,-5.15)            # porte gable
    star_s(-1.0,-5.5,5.55)
    gable_s(0.2,1.8,EAVE,8.25,-3.18,-2.88,mat="wall") # south deck parapet
    star_s(0.2,-3.23,7.55,0.38)
    gable_e(3.0,1.8,EAVE,8.25,7.88,8.18)              # east deck parapet
    star_e(8.23,3.0,7.55,0.38)
    gable_s(2.0,1.8,EAVE,8.25,8.88,9.18,mat="wall")   # north parapet
    # viga row under porte parapet coping + tower rafter tails
    for i in range(15):
        u=-7.3+i*0.78
        s.box(u-0.09,u+0.09,-5.72,-5.3,4.62,4.82,"accent")
    for i in range(9):
        u=2.4+i*0.72
        s.box(u-0.09,u+0.09,-3.62,-3.0,9.82,10.02,"accent")
        v=-2.6+i*0.72
        s.box(8.0,8.62,v-0.09,v+0.09,9.82,10.02,"accent")
    # west atrium brackets + rear (north) frame stair
    for v in (1.9,3.0,4.1):
        s.box(-5.05,-4.55,v-0.09,v+0.09,1.55,2.25,"accent")
    for k in range(8):
        s.box(5.6,6.7,9.15+0.34*k,9.49+0.34*k,0.32*k,0.32*k+0.3,"trim")
    s.rail(((6.68,9.2),(6.68,11.85)),1.15,3.55,n=7)
    for u in (-7.4,-3.8,-0.2,3.4):
        s.box(u-0.55,u+0.55,-5.55,-4.65,2.35,2.6,"trim")  # imposts
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,NOTE)
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    # Final script builds the stage-5 candidate only; rounds/stage-1..3
    # on disk are the judged rounds and are not rewritten.
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
