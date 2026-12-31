#!/usr/bin/env python3
"""Stockgrowers State Bank (72000490), 8th and Main Sts., Ashland.
Evidence read/viewed: 1887 two-story Romanesque reddish-orange brick bank, approx 70x30ft, NW corner 8th/Main, angled SE corner main entrance, second east entrance, ornate metal cornice over south/east parapets, flat tarred roof behind, semicircular south pediment (A.J. Kinnear 1887), corner pediment (First National Bank 1887), arched windows singly/pairs/threes with flat brick/stone arches, keystones, pilasters with stone capitals, rose marble facing to first-floor sills. 1971 south/east photos viewed.
MATCH: ASSUMPTIVE identity_held: nearest candidate score 24.6, dist 15.4m, area 217.4m2, NW of 8th/Main point matching corner/address; 18.7x12.3m ML outline vs 70x30ft (21.3x9.1m) nomination - long south facade converges, depth over-wide/merged north. East/north candidates across streets rejected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east, v north; anchor footprint vertex-mean. Stage-5 fix: documented approx 70x30 ft (21.3x9.1m) plan anchored at SE street corner (south y=-7.4, east x=10.9, angled corner), extending west/north to documented proportions instead of merged 18.4x12.0m ML depth; west end extends beyond short ML outline, flagged.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="72000490"; NAME='Stockgrowers State Bank'; GERS="544550cc-2d43-4c1c-b73c-508a7c3c10b0"
ANG=0.0; EAVE=8.2; TOTAL=10.4
WALL=[0.58, 0.32, 0.22, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.15, 0.16, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-99.77013418, 37.18875735)
FOOTPRINTS=[{'gersId': '544550cc-2d43-4c1c-b73c-508a7c3c10b0', 'version': 4, 'outline': [[-99.7701722, 37.1887833], [-99.7702205, 37.1887827], [-99.7702187, 37.1886887], [-99.7700096, 37.1886911], [-99.7700116, 37.1888001], [-99.7701725, 37.1887982], [-99.7701722, 37.1887833]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000700000075d256804af158c0f6c3190d2a9842405c8dec4a4bf158c0794611082a98424021d15f434bf158c0f8cf89f326984240c96658d647f158c0ecc5ab07279842409ae2bbde47f158c0a37d079a2a984240d4f198814af158c09745178a2a98424075d256804af158c0f6c3190d2a984240",-99.77013418,37.18875735)
T,_th=uv_transform(ANG)

def segs(s,p,q,h0,h1,mat='wall',off=0.0):  # split long walls (render depth sorting)
    n=max(1,int(math.ceil(math.hypot(q[0]-p[0],q[1]-p[1])/3.0)))
    for i in range(n):
        a=(p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n); b=(p[0]+(q[0]-p[0])*(i+1)/n,p[1]+(q[1]-p[1])*(i+1)/n)
        s.seg(a,b,h0,h1,mat,off=off)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: documented 21.3x9.1m plan, angled SE corner entrance
    pts=[(-10.4,-7.4),(8.9,-7.4),(10.9,-5.4),(10.9,1.7),(-10.4,1.7)]
    for i in range(len(pts)): segs(s,pts[i],pts[(i+1)%len(pts)],0,8.2)
    cu=sum(q[0] for q in pts)/len(pts); cv=sum(q[1] for q in pts)/len(pts)
    for i in range(len(pts)): s.B.g.triangle('roof',P([cu,cv],8.2),P(list(pts[i]),8.2),P(list(pts[(i+1)%len(pts)]),8.2))
    # Stage 2: openings. 2nd floor RECTANGULAR grouped single/pair/triple;
    # only arched 2nd-floor window is above corner entrance (per text/photos).
    S=((8.9,-7.4),(-10.4,-7.4)); E=((10.9,1.7),(10.9,-5.4)); C=((8.9,-7.4),(10.9,-5.4))
    for u in (-8.5,-5.6,-4.4,-1.2,0.0,1.2,4.4,5.6,7.8):       # single, pair, triple, pair, single
        tt=(8.9-u)/19.3; s.win(S,tt,0.95,4.7,7.2)
        s.box(u-0.62,u+0.62,-7.52,-7.38,7.2,7.38,mat='trim')  # flat brick/stone arch lintel
    for u in (-8.0,-4.8,-1.6,1.6,4.8):                        # 1st-floor arched south windows
        s.win(S,(8.9-u)/19.3,1.7,0.95,3.65,'arch')
    for v in (0.8,-0.4):                                       # east 2nd-floor rectangular pair
        s.win(E,(1.7-v)/7.1,0.95,4.7,7.2)
        s.box(10.78,10.98,v-0.62,v+0.62,7.2,7.38,mat='trim')
    s.win(E,0.35,1.7,0.95,3.65,'arch'); s.win(E,0.78,1.1,0.15,2.9,'door')  # east window + 2nd entrance
    s.win(C,0.5,1.35,0.15,3.1,'door'); s.win(C,0.5,1.15,4.7,7.4,'arch')    # corner door + sole upper arch
    Nf=((-10.4,1.7),(10.9,1.7)); Wf=((-10.4,1.7),(-10.4,-7.4))  # unseen N/W: plain rhythm, flagged inference
    for u in (-7.0,-3.0,1.0,5.0):
        tt=(u+10.4)/21.3; s.win(Nf,tt,1.0,1.0,3.5); s.win(Nf,tt,1.0,4.7,7.2)
    for v in (-1.0,-4.5):
        tt=(1.7-v)/9.1; s.win(Wf,tt,1.0,1.0,3.5); s.win(Wf,tt,1.0,4.7,7.2)
    # Stage 3/5: dark metal cornice, parapets, clean semicircular + corner pediments
    s.box(-10.4,8.9,-7.68,-7.32,7.85,8.35,mat='accent'); s.box(10.62,10.98,-5.4,1.7,7.85,8.35,mat='accent')
    s.prism([(8.85,-7.62),(10.98,-5.35),(10.8,-5.12),(8.68,-7.4)],7.85,8.35,mat='accent')
    s.box(-10.4,8.9,-7.58,-7.34,8.35,9.0,mat='wall'); s.box(10.68,10.94,-5.4,1.7,8.35,9.0,mat='wall')
    s.prism([(8.85,-7.55),(10.95,-5.35),(10.72,-5.12),(8.65,-7.32)],8.35,9.0,mat='wall')
    # semicircular south pediment: true half-disc fan (no disc-window read)
    cu,cy,base_h,r=0.0,-7.52,9.0,1.4; cen=P([cu,cy],base_h)
    arc=[P([cu+r*math.cos(math.pi*i/12),cy],base_h+r*math.sin(math.pi*i/12)) for i in range(13)]
    for i in range(12): s.B.g.triangle('wall',cen,arc[i],arc[i+1])
    for i in range(12):                                        # stone rim segments
        a=math.pi*(i+0.5)/12; s.box(cu+r*math.cos(a)-0.16,cu+r*math.cos(a)+0.16,cy-0.07,cy+0.07,base_h+r*math.sin(a)-0.09,base_h+r*math.sin(a)+0.09,mat='trim')
    s.prism([(8.85,-7.5),(10.95,-5.35),(10.72,-5.08),(8.62,-7.2)],9.0,10.2,mat='wall',cap='trim')  # corner pediment, reduced
    s.box(-10.4,8.9,-7.55,-7.36,0,0.92,mat='wall'); s.box(10.75,10.95,-5.4,1.7,0,0.92,mat='wall')  # rose-marble facing (reddish)
    for u in (-6.6,-3.2,2.8,6.4):                              # pilasters + stone capitals
        s.box(u,u+0.42,-7.58,-7.34,0.92,7.55,mat='wall')
        s.box(u-0.08,u+0.5,-7.62,-7.32,7.55,7.85,mat='trim')
    s.steps(C,0.5,w=2.0,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.2m/parapet 9.0m/pediments to 10.4m from two-story photo proportion; no Overture height used.',photo_credit="NRHP nomination text/photos (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
