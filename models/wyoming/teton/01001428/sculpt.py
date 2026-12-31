#!/usr/bin/env python3
"""Flat Creek Ranch, approx 12 mi E and N of Jackson (01001428) --
PARTIAL complex: 5 of 9 contributing buildings modelled.
Evidence: NPS Text+Photos cache-first 2026-12-31 (200, paced);
Section 7 Features 1-13 read, photos viewed (cabins 1/2/3/5, barn 13,
Cal's Cabin front). 1923-24 Charles Fox log ranch: nine contributing
-- Cabins A-F, bath house, U-plan Lodge (65ft south x 31ft east,
stone chimney, south porch), red board-and-batten barn 1/3 mi south;
all log except barn, saddle-notched flattened crowns, asphalt-shingle
gables with exposed log purlins (5-7), six-light horizontally sliding
windows, eight-light French doors, log-post porches/decks, stone/
treated-wood foundations. Match: no named candidate; five unnamed
candidates assigned by position/form only -- f78793d1 west-row north
T-cabin (Cabin A/B type, anchor), edfe203d large west/southwest
footprint = Lodge, 3e521c5a/2e25e532/18f2122e east-of-road cabins
(F/D/E types). Identities provisional; outlines oversize/ML-simplified
so buildings modelled at documented sizes at footprint centres,
offsets [(0.0, -0.0), (162.0, -101.9), (166.1, -173.7), (-33.2, -131.4), (181.7, -116.1)] m from anchor. Bath house, one west cabin, one cabin
and the distant barn unmodelled. footprintProblem: one-of-several.
Anchor Cabin-A footprint ring vertex-mean, never NRHP point. Frame
u east, v north. Stage 5 fix (stage-3 judge mean 2.1, held, partial
5/9): lodge identity legible (65ft south four crown-divided
sections, 11ft south porch roof on log posts at east segment,
paired ten-light east windows flanking entrance, courtyard
entrances, B&B west arm, stone chimney bisecting north ridge),
cabins with saddle-notch crowns, 5-7 purlin ends both gables,
log-post porches/decks/rails, French doors, six-light sliders;
per-building close renders supplied. Missing bath house/cabins/red
barn have no assignable footprint -- NOT invented, partial verdict
retained. candidate=stage-5, pending re-judge, publishable false."""
FOOTPRINTS=[{'gersId': 'f78793d1-4d95-4179-b9f3-dbf98758e9d2', 'version': 1, 'outline': [[-110.5439732, 43.5275806], [-110.5439555, 43.5275502], [-110.5440352, 43.5275258], [-110.5440156, 43.5274922], [-110.5439621, 43.5275086], [-110.5439343, 43.5274858], [-110.5438784, 43.5275029], [-110.5439312, 43.5275935], [-110.5439732, 43.5275806]]}, {'gersId': '2e25e532-a04f-462c-96bd-a2512fe47ba0', 'version': 4, 'outline': [[-110.542013, 43.526658], [-110.542038, 43.526583], [-110.541895, 43.526558], [-110.54187, 43.526633], [-110.542013, 43.526658]]}, {'gersId': '18f2122e-109a-4ae9-aed6-a673ed07f25a', 'version': 4, 'outline': [[-110.5419934, 43.5259296], [-110.5418308, 43.5259094], [-110.5418125, 43.5259869], [-110.5419751, 43.5260071], [-110.5419934, 43.5259296]]}, {'gersId': 'edfe203d-8f10-4307-a112-c7bcc517399b', 'version': 1, 'outline': [[-110.5444432, 43.5263263], [-110.5444755, 43.5263582], [-110.5445346, 43.5263267], [-110.5444454, 43.5262386], [-110.544286, 43.5263235], [-110.544257, 43.5262949], [-110.5441913, 43.5263299], [-110.5443122, 43.5264494], [-110.5444063, 43.5263993], [-110.5443712, 43.5263647], [-110.5444432, 43.5263263]]}, {'gersId': '3e521c5a-8c62-45bc-9ad9-caa8da6b30c6', 'version': 4, 'outline': [[-110.541637, 43.526501], [-110.541769, 43.526516], [-110.541782, 43.526458], [-110.54165, 43.526442], [-110.541637, 43.526501]]}]
import sys
from pathlib import Path
REF="01001428"; NAME="Flat Creek Ranch"
GERS="f78793d1-4d95-4179-b9f3-dbf98758e9d2"
ANG=0; EAVE=2.9; TOTAL=6.1
WALL=[0.42, 0.31, 0.22, 1]; ROOF=[0.30, 0.27, 0.24, 1]; ACCENT=[0.12, 0.15, 0.18, 1]
TEXTURE="clapboard"
ANCHOR=(-110.5439607, 43.52753)
WKB="01030000000100000009000000a1f9f774d0a25bc08580d7c287c34540adbeba2ad0a25bc0c7ffd3c386c34540dcf70379d1a25bc0eb6525f785c34540e2a0ce26d1a25bc092f249dd84c34540dd706946d0a25bc0ebaddc6685c345400d6bcfd1cfa25bc05d0d9aa784c345400d4059e7cea25bc0c8050c3785c345408ad1cec4cfa25bc0850a0e2f88c34540a1f9f774d0a25bc08580d7c287c34540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.0])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def W(s,u,v,w,h0,h1,kind="rect"):  # west-facing wall at u (front, -u side)
    s.win(((u,v-w/2),(u,v+w/2)),0.5,w,h0,h1,kind)
def E(s,u,v,w,h0,h1,kind="rect"):
    s.win(((u,v+w/2),(u,v-w/2)),0.5,w,h0,h1,kind)
def N(s,u,v,w,h0,h1,kind="rect"):  # north-facing wall at v
    s.win(((u+w/2,v),(u-w/2,v)),0.5,w,h0,h1,kind)
def S(s,u,v,w,h0,h1,kind="rect"):
    s.win(((u-w/2,v),(u+w/2,v)),0.5,w,h0,h1,kind)

A=(0.0, -0.0); D=(162.0, -101.9); E_=(166.1, -173.7); L=(-33.2, -131.4); F=(181.7, -116.1)
def crowns(s,r,h=2.7):
    # saddle-notched flattened log crowns at corners
    for u in (r[0],r[1]):
        for v in (r[2],r[3]):
            for k in range(6):
                s.box(u-0.13,u+0.13,v-0.13,v+0.13,0.25+k*(h-0.4)/6,0.45+k*(h-0.4)/6,"wall")
def courses(s,r,eave):
    for k in range(1,7):
        s.band(r[0],r[1],r[2],r[3],eave*k/7,eave*k/7+0.035,mat="roof",off=0.025)
def purlins(s,c,r,ridge,axis,n=5):
    # exposed log purlin ends in both gables
    for k in range(n):
        f=-0.72+1.44*k/(n-1)
        h=ridge-0.35-0.55*abs(f)
        if axis=="v":   # ridge N-S, gables at v ends, purlins across u
            u=c[0]+f*(r[1]-r[0])/2
            s.box(u-0.09,u+0.09,r[2]-0.55,r[2],h,h+0.18,"wall")
            s.box(u-0.09,u+0.09,r[3],r[3]+0.55,h,h+0.18,"wall")
        else:
            v=c[1]+f*(r[3]-r[2])/2
            s.box(r[0]-0.55,r[0],v-0.09,v+0.09,h,h+0.18,"wall")
            s.box(r[1],r[1]+0.55,v-0.09,v+0.09,h,h+0.18,"wall")
def cabin(s,c,w,d,eave,ridge,axis,porch):
    u0,u1,v0,v1=c[0]-w/2,c[0]+w/2,c[1]-d/2,c[1]+d/2
    s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],0,eave,mat="wall")
    s.roof_gable(u0,u1,v0,v1,eave,ridge,axis=axis,over=0.45)
    s.box(u0-0.1,u1+0.1,v0-0.1,v1+0.1,0,0.38,"trim")   # stone foundation
    r=(u0,u1,v0,v1); courses(s,r,eave); crowns(s,r,eave); purlins(s,c,r,ridge,axis)
    if porch in ("N","S"):
        sgn=1 if porch=="N" else -1
        pv=v1 if sgn>0 else v0
        s.box(u0,u1,min(pv,pv+sgn*1.9),max(pv,pv+sgn*1.9),0,0.18,"roof")
        s.roof_gable(u0,u1,min(pv-sgn*0.2,pv+sgn*2.0),max(pv-sgn*0.2,pv+sgn*2.0),
                     eave-0.2,ridge-0.65,axis="v",over=0.15)
        for u in (u0+0.35,(u0+u1)/2,u1-0.35):
            s.column(u,pv+sgn*1.65,0.18,eave-0.25,r=0.13,mat="wall")
        s.rail(((u0+0.2,pv+sgn*1.8),(u1-0.2,pv+sgn*1.8)),0.18,0.95,n=9)
    if porch=="W":
        s.box(u0-1.9,u0,v0,v1,0,0.18,"roof")
        s.roof_gable(u0-2.0,u0+0.2,v0,v1,eave-0.2,ridge-0.65,axis="u",over=0.15)
        for v in (v0+0.35,(v0+v1)/2,v1-0.35):
            s.column(u0-1.65,v,0.18,eave-0.25,r=0.13,mat="wall")
        s.rail(((u0-1.8,v0+0.2),(u0-1.8,v1-0.2)),0.18,0.95,n=7)
    return r
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.0); s.B.c=s.T(60,-60)
    # T-cabin A (Cal's): main + west bath wing, north deck, French
    # doors under both gables, six-light sliders east/west.
    ra=cabin(s,A,4.0,7.9,2.7,4.3,"v","N")
    cabin(s,(A[0]-3.4,A[1]),2.7,2.7,2.5,3.8,"u",None)
    N(s,A[0],ra[3],1.4,0.15,2.2,"door"); S(s,A[0],ra[2],1.4,0.15,2.2,"door")
    for v in (A[1]-2,A[1]+2): E(s,ra[1],v,1.3,1.05,1.95)
    W(s,A[0]-4.75,A[1],1.3,1.05,1.95); S(s,A[0]-3.4,A[1]-1.35,1.1,1.05,1.95)
    # LODGE: U-plan. South bar 65ft=19.8m, east wing 31ft, B&B west arm.
    cabin(s,(L[0],L[1]-2.5),19.8,4.6,2.9,4.7,"u",None)
    cabin(s,(L[0]+7.6,L[1]+2.2),4.6,9.4,2.9,4.7,"v",None)
    cabin(s,(L[0]-8.6,L[1]+1.8),3.4,7.5,2.7,4.3,"v",None)
    # South elevation four sections divided by log crowns; windows per
    # Section 7 pattern (east: large centre flanked; then repeated
    # pair; then higher pair; west: single slider).
    for u in (L[0]-5.0,L[0],L[0]+5.0):
        for k in range(6):
            s.box(u-0.14,u+0.14,L[1]-4.95,L[1]-4.7,0.3+k*0.42,0.52+k*0.42,"wall")
    S(s,L[0]+7.6,L[1]-4.8,1.7,0.9,2.3); S(s,L[0]+5.9,L[1]-4.8,0.9,0.95,2.25)
    S(s,L[0]+9.3,L[1]-4.8,0.9,0.95,2.25)
    S(s,L[0]+3.4,L[1]-4.8,0.95,0.95,2.25); S(s,L[0]+1.6,L[1]-4.8,0.95,0.95,2.25)
    S(s,L[0]-1.6,L[1]-4.8,0.95,1.25,2.45); S(s,L[0]-3.2,L[1]-4.8,0.95,1.25,2.45)
    S(s,L[0]-7.5,L[1]-4.8,1.3,1.05,1.95)
    # 11ft porch roof extending south over east segment, log posts.
    s.box(L[0]+5.2,L[0]+10.1,L[1]-8.1,L[1]-4.7,0,0.18,"roof")
    s.roof_shed_v(L[0]+5.2,L[0]+10.1,L[1]-8.2,L[1]-4.6,2.45,3.15,over=0.15,mat="roof")
    for u in (L[0]+5.6,L[0]+7.6,L[0]+9.7):
        s.column(u,L[1]-7.85,0.18,2.5,r=0.15,mat="wall")
    s.rail(((L[0]+5.4,L[1]-7.95),(L[0]+9.9,L[1]-7.95)),0.18,0.95,n=9)
    # East elevation: entrance flanked by paired ten-light windows.
    E(s,L[0]+9.9,L[1]+2.2,1.4,0.15,2.3,"door")
    for v in (L[1]-0.6,L[1]+0.7,L[1]+3.7,L[1]+5.0):
        E(s,L[0]+9.9,v,0.85,0.9,2.3)
    # Courtyard (north) entrances + flanking sliders; walkway posts.
    N(s,L[0]-6.5,L[1]-0.2,1.2,0.15,2.25,"door"); N(s,L[0]-1.5,L[1]-0.2,1.2,0.15,2.25,"door")
    for u in (L[0]-8.2,L[0]-3.4,L[0]+0.4): N(s,u,L[1]-0.2,1.3,1.05,1.95)
    for k in range(5):
        s.column(L[0]+4.6,L[1]+0.4+1.5*k,0,2.55,r=0.13,mat="wall")
    # Board-and-batten west arm: vertical battens over log-tone wall.
    for k in range(12):
        v=L[1]-1.6+0.62*k
        s.box(L[0]-10.42,L[0]-10.3,v-0.05,v+0.05,0.38,2.7,"roof")
    W(s,L[0]-10.3,L[1]+1.8,1.1,1.0,2.1)
    # Stone chimney bisecting east-wing north gable ridge.
    s.chimney(L[0]+7.6,L[1]+6.55,2.2,6.1,w=1.15,mat="trim")
    for h in (3.0,3.9,4.8,5.6):
        s.band(L[0]+6.9,L[0]+8.3,L[1]+5.85,L[1]+7.25,h,h+0.09,mat="roof",off=0.04)
    # Cabin D (Cissy's): false-front gable, south porch on six posts,
    # two entrances flanked by large horizontal windows.
    rd=cabin(s,D,9.1,10.1,2.9,5.0,"v","S")
    for k in range(4):  # stepped false-front gable planes S+N
        wdt=(rd[1]-rd[0])*(1-0.22*k); h0=2.9+0.38*k
        s.box(D[0]-wdt/2,D[0]+wdt/2,rd[2]-0.14,rd[2],h0,h0+0.38,"wall")
        s.box(D[0]-wdt/2,D[0]+wdt/2,rd[3],rd[3]+0.14,h0,h0+0.38,"wall")
    for u in (D[0]-2.3,D[0]+2.3):
        S(s,u,rd[2],1.3,0.15,2.25,"door")
        S(s,u-1.9,rd[2],1.5,0.95,2.15); S(s,u+1.9,rd[2],1.5,0.95,2.15)
        N(s,u,rd[3],1.3,0.95,2.15)
    for v in (D[1]-2.5,D[1]+2.5): E(s,rd[1],v,1.3,0.95,2.15); W(s,rd[0],v,1.3,0.95,2.15)
    # Cabin E (Girls'): west gable entrance + porch, symmetric sliders.
    re=cabin(s,E_,7.5,5.0,2.7,4.3,"u","W")
    W(s,re[0],E_[1],1.3,0.15,2.2,"door")
    W(s,re[0],E_[1]-1.7,1.0,0.95,2.1); W(s,re[0],E_[1]+1.7,1.0,0.95,2.1)
    for u in (E_[0]-2,E_[0]+2): S(s,u,re[2],1.3,1.0,2.0); N(s,u,re[3],1.3,1.0,2.0)
    E(s,re[1],E_[1],1.3,1.0,2.0)
    # Cabin F (Boys'): T-plan, west entrance, south wing, north porch.
    rf=cabin(s,F,4.0,7.0,2.7,4.3,"v","N")
    cabin(s,(F[0]+0.5,F[1]-5.2),3.0,3.0,2.5,3.8,"v",None)
    W(s,rf[0],F[1]+1.8,1.3,0.15,2.2,"door"); W(s,rf[0],F[1]-0.2,1.2,1.0,2.0)
    N(s,F[0],rf[3],1.3,0.15,2.2,"door")
    S(s,F[0]+0.5,F[1]-6.7,1.2,1.0,2.0); W(s,F[0]-1.0,F[1]-5.2,1.1,1.0,2.0)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Stage 5 PARTIAL 5 of 9 contributing (missing members have no assignable footprint, not invented): lodge four-section south + porch, cabins crowns/purlins/porches; stage-3 held mean 2.1, pending re-judge.")
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"stage-3 held mean 2.1 partial 5/9 one-of-several; stage-5 legibility fix, missing members unmodelled (no footprint), pending re-judge","stage":5,"status":"pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
