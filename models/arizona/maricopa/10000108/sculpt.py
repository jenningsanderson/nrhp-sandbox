#!/usr/bin/env python3
"""Arizona Army National Guard Arsenal (10000108), 5636 E. McDowell Rd., M5320, Phoenix.
Evidence: 1936-37 WPA adobe arsenal/armory, single-story hollow rectangle 166x268ft around central courtyard 78x161ft, monumental arched gateway/sally port south, granite fieldstone foundation, 18in adobe walls with spatter-dash plaster warm gray, concrete parapet caps with crenellations at gateway, flat/gabled roofs behind parapets, concrete-framed openings, clay tile canales. Text read; photos in text.
MATCH: REJECT nearest 761m2 wing fragment; chosen candidate3 area3176.2m2 bbox82x54m name 'Arizona Military Museum' exactly matches documented 268x166ft (81.7x50.6m) hollow rectangle. identity_held reassignment, NRHP point offset ~161m north (bogus). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v perpendicular; modelled ranges in metres
relative to anchor, explicit in build(). Accent is dark glass only.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="10000108"; NAME='Arizona Army National Guard Arsenal'; GERS="b97013c1-f236-42ae-9096-43479b23b396"
ANG=0; EAVE=5.2; TOTAL=6.4
WALL=[0.78, 0.74, 0.68, 1]; ROOF=[0.55, 0.52, 0.48, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="stucco"
ANCHOR=(-111.96911251,33.46678419)
FOOTPRINTS=[{'gersId': 'b97013c1-f236-42ae-9096-43479b23b396', 'version': 3, 'outline': [[-111.9689725, 33.4666803], [-111.9689724, 33.4666939], [-111.9687147, 33.4666922], [-111.9687104, 33.4671482], [-111.9688949, 33.4671494], [-111.9695901, 33.4671541], [-111.9695945, 33.466698], [-111.9692932, 33.466696], [-111.9692933, 33.4666825], [-111.9692188, 33.466682], [-111.9692189, 33.4666709], [-111.9690645, 33.4666699], [-111.9690644, 33.466681], [-111.9689725, 33.4666803]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000020000000e0000004c8e3ba503fe5bc0ff17192ebcbb4040812ed0a403fe5bc011df2ea0bcbb4040e3e9f06bfffd5bc02e26ec91bcbb4040e3d2e759fffd5bc050b12083cbbb4040b730c15f02fe5bc04aac318dcbbb4040a081a2c30dfe5bc09ed89eb4cbbb40406af816d60dfe5bc0e78d93c2bcbb40400d8f58e608fe5bc04696ccb1bcbb4040d8eec3e608fe5bc0c98e8d40bcbb4040c62a4aae07fe5bc0e1d05b3cbcbb4040918ab5ae07fe5bc058bf3edfbbbb4040bccd1b2705fe5bc08843dbd6bbbb4040f16db02605fe5bc01155f833bcbb40404c8e3ba503fe5bc0ff17192ebcbb4040090000009dc2a5be07fe5bc01b9b1da9bebb4040e3ad4e290afe5bc05757aab0bebb40401332eb200afe5bc036de67a6c5bb4040177e158502fe5bc0c56a3d8dc5bb4040e7f9788d02fe5bc016681c8fbebb4040217c838a05fe5bc010632d99bebb4040217c838a05fe5bc0bcc0f6ddbebb4040d2623abe07fe5bc0f87c83e5bebb40409dc2a5be07fe5bc01b9b1da9bebb4040",-111.96911251,33.46678419)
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
    s.B.c=T(-4,14)  # modelled centre: opening outward offsets
    # Stage 1: footprint lock + massing/roof (every modelled range roofed)
    pw(s,-45,37,-13,1,0,5.2); flat(s,-45,37,-13,1,5.2,0.55)
    pw(s,-45,37,27,41,0,5.2); flat(s,-45,37,27,41,5.2,0.55)
    pw(s,-45,-31,1,27,0,5.2); flat(s,-45,-31,1,27,5.2,0.55)
    pw(s,23,37,1,27,0,5.2); flat(s,23,37,1,27,5.2,0.55)
    # Stage 2: openings/features on modelled wall planes
    wa(s,-4,-13,'x',5.0,0.1,4.6,'arch')
    for x in range(-40,36,8):
     if abs(x+4)<6: continue
     wa(s,x,-13,'x',1.3,1.8,3.8); wa(s,x,41,'x',1.3,1.8,3.8)
    for y in range(5,26,7):
     wa(s,-45,y,'y',1.3,1.8,3.8); wa(s,37,y,'y',1.3,1.8,3.8)
    s.B.c=T(-4,-6)
    for x in range(-36,32,9): wa(s,x,1,'x',1.4,1.2,3.6)
    s.B.c=T(-4,34)
    for x in range(-36,32,9): wa(s,x,27,'x',1.4,1.2,3.6)
    s.B.c=T(-38,14)
    for y in range(5,26,7): wa(s,-31,y,'y',1.4,1.2,3.6)
    s.B.c=T(30,14)
    for y in range(5,26,7): wa(s,23,y,'y',1.4,1.2,3.6)
    s.B.c=T(-4,14)
    # Stage 3: materials/refinement (candidate judged)
    for x in range(-9,2,2): s.box(x-0.55,x+0.55,-13.5,-12.5,5.75,6.4,mat='wall')
    s.band(-45,37,-13,41,0,0.85,mat='trim',off=0.06)
    for x in range(-40,36,10):
     s.box(x-0.14,x+0.14,-13.65,-12.9,4.55,4.8,mat='trim')
     s.box(x-0.14,x+0.14,40.9,41.65,4.55,4.8,mat='trim')
    s.box(-7.5,-0.5,-13.45,-12.9,4.7,5.75,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 5.2m/total 6.4m from nomination stories/dimensions and photo proportion; Overture height checked, not adopted where it conflicts.",
 photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
