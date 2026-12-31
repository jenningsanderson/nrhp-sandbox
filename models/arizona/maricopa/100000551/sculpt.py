#!/usr/bin/env python3
"""Peoria High School Old Main (100000551), 11200 N. 83rd Ave., Peoria.
Evidence: 1922 Spanish Colonial Revival Old Main, two stories + daylight basement, T plan: main classroom building 190x65ft E-W, 40ft-wide auditorium wing extending 69ft north from rear, truncated cross-hipped clay tile roof with corniced eaves, small stair wings at E/W ends with matching hipped tile roofs, auditorium flat roof clay-tile coping parapets, stucco over concrete/brick, terra-cotta ornament, Churrigueresque front (south) facade, centered entrance. Text+figures read.
MATCH: score39.5 dist0.5m area1627.2m2 name 'Old Main Building', bbox71.5x41.6 fits T plan+stair wings; margin 18.9. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v perpendicular; modelled ranges in metres
relative to anchor, explicit in build(). Accent is dark glass only.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100000551"; NAME='Peoria High School Old Main'; GERS="d54b1a64-d08e-4418-bf5f-620485a3f6c5"
ANG=0; EAVE=9.0; TOTAL=12.2
WALL=[0.86, 0.8, 0.68, 1]; ROOF=[0.62, 0.36, 0.26, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="stucco"
ANCHOR=(-112.23885556,33.58707557)
FOOTPRINTS=[{'gersId': 'd54b1a64-d08e-4418-bf5f-620485a3f6c5', 'version': 1, 'outline': [[-112.2387671, 33.5872888], [-112.2389525, 33.5872877], [-112.2389518, 33.587212], [-112.2389288, 33.5872122], [-112.2389278, 33.5871006], [-112.2391767, 33.5870991], [-112.2391761, 33.5870294], [-112.2392494, 33.5870289], [-112.2392487, 33.5869468], [-112.2391744, 33.5869472], [-112.2391743, 33.5869295], [-112.2391461, 33.5869127], [-112.2385574, 33.5869183], [-112.2385413, 33.5869328], [-112.2385414, 33.5869497], [-112.2384788, 33.5869501], [-112.2384796, 33.5870322], [-112.2385459, 33.5870318], [-112.2385465, 33.5871075], [-112.2387894, 33.587106], [-112.2387904, 33.587213], [-112.2387664, 33.5872131], [-112.2387671, 33.5872888]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000170000001777cdf5470f5cc04fa786472ccb404009336dff4a0f5cc0e96b4c3e2ccb404080947dfc4a0f5cc0cde847c329cb4040a484059c4a0f5cc0f767f5c429cb4040bcc6d3974a0f5cc0223bca1c26cb4040c61dcaab4e0f5cc06a01351026cb404007df45a94e0f5cc02f6585c723cb40409c25b7dc4f0f5cc047a753c323cb40401387c7d94f0f5cc0f53e9f1221cb4040968224a24e0f5cc0483dfa1521cb4040cc22b9a14e0f5cc060c77f8120cb4040d29d712b4e0f5cc0b40d92f41fcb404001ce4186440f5cc043f68b2320cb4040b38fba42440f5cc090792e9d20cb40407eef2543440f5cc0d1f2f22a21cb404084b2953c430f5cc025f14d2e21cb4040d8b0f03f430f5cc0775902df23cb404013c60556440f5cc0235ba7db23cb4040d1048a58440f5cc040deab5626cb40406ae85553480f5cc087a4164a26cb404052a68757480f5cc09d64abcb29cb40408ed8ddf2470f5cc0322482cc29cb40401777cdf5470f5cc04fa786472ccb4040",-112.23885556,33.58707557)
T,_th=uv_transform(ANG)

def pw(s,u0,u1,v0,v1,h0,h1,mat='wall'):
    # panelized (~1.7m) walls on this modelled range only
    for a,b in (((u0,v1),(u1,v1)),((u1,v0),(u0,v0)),((u1,v0),(u1,v1)),((u0,v1),(u0,v0))):
        n=max(1,round(math.hypot(b[0]-a[0],b[1]-a[1])/1.7))
        for i in range(n):
            s.seg((a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n),
                  (a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n),h0,h1,mat)
def capflat(s,u0,u1,v0,v1,h,mat='trim'):
    n=max(1,round((u1-u0)/1.7))
    for i in range(n): s.box(u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n,v0,v1,h-0.12,h,mat)
def flat(s,u0,u1,v0,v1,h,par=0.45):
    pw(s,u0,u1,v0,v1,h,h+par); capflat(s,u0+0.3,u1-0.3,v0+0.3,v1-0.3,h+0.1)
    s.band(u0,u1,v0,v1,h+par-0.12,h+par,mat='trim',off=0.05)
def gable(s,u0,u1,v0,v1,eave,ridge,axis='u',over=0.35):
    # panelized gable slopes (~1.7m along ridge), wall gable ends
    if axis=='u':
        vm=(v0+v1)/2; n=max(1,round((u1-u0)/1.7))
        for i in range(n):
            a=u0+(u1-u0)*i/n; b=u0+(u1-u0)*(i+1)/n
            s.B.roof_quad('roof',(s.T(a,v0-over),eave),(s.T(b,v0-over),eave),(s.T(b,vm),ridge),(s.T(a,vm),ridge))
            s.B.roof_quad('roof',(s.T(b,v1+over),eave),(s.T(a,v1+over),eave),(s.T(a,vm),ridge),(s.T(b,vm),ridge))
        for u in (u0,u1):
            s.B.g.triangle('wall',P(s.T(u,v0),eave),P(s.T(u,v1),eave),P(s.T(u,vm),ridge))
    else:
        um=(u0+u1)/2; n=max(1,round((v1-v0)/1.7))
        for i in range(n):
            a=v0+(v1-v0)*i/n; b=v0+(v1-v0)*(i+1)/n
            s.B.roof_quad('roof',(s.T(u1+over,a),eave),(s.T(u1+over,b),eave),(s.T(um,b),ridge),(s.T(um,a),ridge))
            s.B.roof_quad('roof',(s.T(u0-over,b),eave),(s.T(u0-over,a),eave),(s.T(um,a),ridge),(s.T(um,b),ridge))
        for v in (v0,v1):
            s.B.g.triangle('wall',P(s.T(u0,v),eave),P(s.T(u1,v),eave),P(s.T(um,v),ridge))
def hip(s,u0,u1,v0,v1,eave,ridge,inset,over=0.35):
    s.roof_hip(u0,u1,v0,v1,eave,ridge,inset,over=over)
def wa(s,u,v,axis,w,h0,h1,kind='rect'):
    seg=((u-6,v),(u+6,v)) if axis=='x' else ((u,v-6),(u,v+6))
    s.win(seg,0.5,w,h0,h1,kind)
def col(s,u,v,h0,h1,r=0.12): s.column(u,v,h0,h1,r,mat='trim')
def dorm(s,u,v,face,h_base): s.dormer(u,v,face,h_base,w=1.3,h=1.25,depth=1.5)
def prismp(s,pts,h0,h1,mat='wall',cap=None):
    for i in range(len(pts)):
        a=pts[i]; b=pts[(i+1)%len(pts)]
        n=max(1,round(math.hypot(b[0]-a[0],b[1]-a[1])/1.7))
        for k in range(n):
            s.seg((a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n),
                  (a[0]+(b[0]-a[0])*(k+1)/n,a[1]+(b[1]-a[1])*(k+1)/n),h0,h1,mat)
    if cap:
        cu=sum(p[0] for p in pts)/len(pts); cv=sum(p[1] for p in pts)/len(pts)
        for i in range(len(pts)):
            a=pts[i]; b=pts[(i+1)%len(pts)]
            n=max(1,round(math.hypot(b[0]-a[0],b[1]-a[1])/1.7))
            for k in range(n):
                p=(a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n)
                q=(a[0]+(b[0]-a[0])*(k+1)/n,a[1]+(b[1]-a[1])*(k+1)/n)
                s.B.g.triangle(cap,P(s.T(cu,cv),h1),P(s.T(*p),h1),P(s.T(*q),h1))
def wing(s,cx,cy,dx,dy,length,width,h0,h1=None,mat='wall'):
    if h1 is None: h1=h0; h0=0
    px,py=-dy,dx; ex,ey=cx+dx*length,cy+dy*length; w=width/2
    pts=[(cx-px*w,cy-py*w),(ex-px*w,ey-py*w),(ex+px*w,ey+py*w),(cx+px*w,cy+py*w)]
    prismp(s,pts,h0,h1,mat,cap='trim' if mat=='wall' else None)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.7)
    s.B.c=T(0,0)  # modelled centre: opening outward offsets
    # Stage 1: footprint lock + massing/roof (every modelled range roofed)
    pw(s,-30,29,-18,3,0,9.0); hip(s,-30,29,-18,3,9.0,12.2,7)
    pw(s,-9,8,3,24,0,8.2); flat(s,-9,8,3,24,8.2,0.55)
    pw(s,-37,-30,-14,-5,0,7.6); hip(s,-37,-30,-14,-5,7.6,10.2,2.6)
    pw(s,29,35,-14,-5,0,7.6); hip(s,29,35,-14,-5,7.6,10.2,2.6)
    # Stage 2: openings/features on modelled wall planes
    for x in range(-26,28,6):
     if abs(x)<4: continue
     wa(s,x,-18,'x',1.6,1.6,4.0); wa(s,x,-18,'x',1.6,5.4,8.0); wa(s,x,-18,'x',1.2,0.25,1.1)
    for x in range(-26,-11,6): wa(s,x,3,'x',1.6,1.6,4.0); wa(s,x,3,'x',1.6,5.4,8.0)
    for x in range(13,28,6): wa(s,x,3,'x',1.6,1.6,4.0); wa(s,x,3,'x',1.6,5.4,8.0)
    for y in range(7,23,5):
     wa(s,-9,y,'y',1.5,2.0,6.8); wa(s,8,y,'y',1.5,2.0,6.8)
    wa(s,0,-18,'x',2.6,0.2,4.2,'arch'); wa(s,0,-18,'x',1.8,5.2,8.0,'arch')
    wa(s,-37,-9.5,'y',1.4,1.6,4.2); wa(s,35,-9.5,'y',1.4,1.6,4.2)
    # Stage 3: materials/refinement (candidate judged)
    s.box(-3.4,3.4,-18.55,-17.95,0,9.6,mat='trim')
    s.box(-2.2,2.2,-18.75,-18.2,8.6,10.4,mat='trim')
    wa(s,0,-18.8,'x',1.0,9.0,9.9,'disc')
    s.band(-30,29,-18,3,8.55,9.0,mat='trim',off=0.08)
    s.band(-9,8,3,24,8.2,8.75,mat='roof',off=0.06)
    s.box(-18,17,-10.5,-4.5,11.9,12.2,mat='trim')
    s.steps(((-2.5,-18),(2.5,-18)),0.5,w=4.2,top=0.7,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 9.0m/total 12.2m from nomination stories/dimensions and photo proportion; Overture height checked, not adopted where it conflicts.",
 photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
