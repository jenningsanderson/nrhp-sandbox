#!/usr/bin/env python3
"""San Marcos Hotel (82002078), 1 San Marcos Pl., Chandler.
Evidence: Section 7: 1912-13 two-story reinforced-concrete Mission Revival hotel, Z plan in 187x221ft rectangle, flat roofs parapet embattlements, segmental-arch arcades, towers red-tile roofs + curvilinear parapets, north wing 68x136ft, south 68x119ft, connecting 51x85ft slightly higher, faces east to plaza. Photos viewed.
MATCH: two same-name resort candidates tied 37.7; nearer/eastern c51314a3 (64.6m) chosen over western later resort mass (154m) by plaza frontage convergence, identity_held; merged-shrink documented Z within footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u east, v north (0deg). Individual sculpt, no generator; panelized flat
strip-panel openings on modelled walls only, dense regular rhythm incl.
secondary elevations, roofs cover every range, attached porches/dormers,
pale inset flat roofs behind parapets, accent = dark glass only.
"""
import math, sys
from pathlib import Path
REF="82002078"; NAME='San Marcos Hotel'; GERS="c51314a3-86cb-4dd8-97a2-fc107bf80d61"
ANG=0; EAVE=8; TOTAL=13
WALL=[0.9, 0.84, 0.72, 1]; ROOF=[0.62, 0.34, 0.24, 1]; ACCENT=[0.16, 0.19, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-111.84275908,33.30406153)
FOOTPRINTS=[{'gersId': 'c51314a3-86cb-4dd8-97a2-fc107bf80d61', 'version': 2, 'outline': [[-111.8426173, 33.3038066], [-111.8426196, 33.3036197], [-111.8422325, 33.3036163], [-111.8422301, 33.3038072], [-111.8424362, 33.303809], [-111.842434, 33.3039842], [-111.84239, 33.3039838], [-111.8423876, 33.304178], [-111.8424456, 33.3041785], [-111.8424443, 33.3042843], [-111.8424436, 33.3043353], [-111.8425663, 33.3043364], [-111.8425669, 33.304285], [-111.8425682, 33.3041817], [-111.8426768, 33.3041827], [-111.8426751, 33.3043159], [-111.8429778, 33.3043185], [-111.8429788, 33.3042376], [-111.8430818, 33.3042385], [-111.843083, 33.3041454], [-111.8431461, 33.304146], [-111.8431455, 33.3041887], [-111.8432165, 33.3041893], [-111.8432171, 33.3041415], [-111.8432712, 33.304142], [-111.8432742, 33.3039055], [-111.8428788, 33.303902], [-111.8428783, 33.3039438], [-111.8428667, 33.3039437], [-111.8428672, 33.3039068], [-111.8428362, 33.3039065], [-111.8428374, 33.3038085], [-111.8426173, 33.3038066]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
from manual_lib import P
PTS=footprint_from_wkb("01030000000100000021000000cea21c71edf55bc08ca77922e3a64040fe3dc27aedf55bc0eef5a402dda6404036c82423e7f55bc02a841fe6dca640403ccd1319e7f55bc009258227e3a64040dbfd8579eaf55bc0809d9b36e3a6404076c24b70eaf55bc018c04af4e8a640408e1ebfb7e9f55bc0c4c1eff0e8a640409423aeade9f55bc0d314014eefa640402f2af3a0eaf55bc0bbd23252efa64040e74c7f9beaf55bc0d797b6c9f2a640405eae8f98eaf55bc059428875f4a640408dcd339becf55bc0be7dc27ef4a640404b0cb89decf55bc0e9d495cff2a6404093e92ba3ecf55bc056c50a6defa640404546ac6aeef55bc026416e75efa64040d3e98a63eef55bc08f13cbd2f3a6404042902859f3f55bc0ad889ae8f3a640402a4e5a5df3f55bc0551bf741f1a6404094b65d0df5f55bc090d78349f1a6404011346612f5f55bc04b1d893ceea64040ff4f0f1bf6f55bc0c89a9141eea6404041118b18f6f55bc00828c3a7efa64040a5bc5642f7f55bc085a5cbacefa6404064fbda44f7f55bc09eedd11beea64040286ac427f8f55bc086ab0320eea64040e0a35934f8f55bc08ac91b60e6a64040781fecb9f1f55bc03198bf42e6a640408440d3b7f1f55bc0366964a1e7a64040ccd82b87f1f55bc0a1a98da0e7a64040c0b74489f1f55bc01984036be6a64040a2b83e07f1f55bc05a457f68e6a640401f36470cf1f55bc098df6932e3a64040cea21c71edf55bc08ca77922e3a64040",-111.84275908,33.30406153)
T,_th=uv_transform(ANG)
s=None
def _seg(p,q,h0,h1,mat="wall"):
    L=math.hypot(q[0]-p[0],q[1]-p[1]); n=max(1,math.ceil(L/1.6)); m=max(1,math.ceil((h1-h0)/1.6))
    for i in range(n):
        a=(p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n); b=(p[0]+(q[0]-p[0])*(i+1)/n,p[1]+(q[1]-p[1])*(i+1)/n)
        for j in range(m): s.seg(a,b,h0+(h1-h0)*j/m,h0+(h1-h0)*(j+1)/m,mat)
def rect(u0,u1,v0,v1,h0,h1,mat="wall",sides="NESW"):
    if "N" in sides:_seg((u0,v1),(u1,v1),h0,h1,mat)
    if "S" in sides:_seg((u1,v0),(u0,v0),h0,h1,mat)
    if "E" in sides:_seg((u1,v0),(u1,v1),h0,h1,mat)
    if "W" in sides:_seg((u0,v1),(u0,v0),h0,h1,mat)
def slab(u0,u1,v0,v1,h0,h1,mat="trim"):
    n=max(1,math.ceil(max(u1-u0,v1-v0)/1.6))
    for i in range(n):
        if (u1-u0)>=(v1-v0): s.box(u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n,v0,v1,h0,h1,mat=mat)
        else: s.box(u0,u1,v0+(v1-v0)*i/n,v0+(v1-v0)*(i+1)/n,h0,h1,mat=mat)
def flat(u0,u1,v0,v1,h,par=0.45,mat="wall"):
    rect(u0,u1,v0,v1,0,h,mat)
    slab(u0,u1,v1-0.28,v1,h,h+par,mat); slab(u0,u1,v0,v0+0.28,h,h+par,mat)
    slab(u0,u0+0.28,v0,v1,h,h+par,mat); slab(u1-0.28,u1,v0,v1,h,h+par,mat)
    slab(u0+0.35,u1-0.35,v0+0.35,v1-0.35,h-0.28,h-0.12,"roof")
def _rq(a,b,c,d,mat="roof"): s.B.roof_quad(mat,(s.T(*a[:2]),a[2]),(s.T(*b[:2]),b[2]),(s.T(*c[:2]),c[2]),(s.T(*d[:2]),d[2]))
def gable(u0,u1,v0,v1,eave,ridge,axis="u",over=0.28,mat="roof",gmat="wall"):
    if axis=="u":
        vm=(v0+v1)/2; n=max(1,math.ceil((u1-u0)/1.6))
        for i in range(n):
            a=u0+(u1-u0)*i/n; b=u0+(u1-u0)*(i+1)/n
            _rq((a-over if i==0 else a,v0-over,eave),(b+over if i==n-1 else b,v0-over,eave),(b+over if i==n-1 else b,vm,ridge),(a-over if i==0 else a,vm,ridge),mat)
            _rq((b+over if i==n-1 else b,v1+over,eave),(a-over if i==0 else a,v1+over,eave),(a-over if i==0 else a,vm,ridge),(b+over if i==n-1 else b,vm,ridge),mat)
        for u in (u0,u1): s.B.g.triangle(gmat,P(s.T(u,v0),eave),P(s.T(u,v1),eave),P(s.T(u,vm),ridge))
    else:
        um=(u0+u1)/2; n=max(1,math.ceil((v1-v0)/1.6))
        for i in range(n):
            a=v0+(v1-v0)*i/n; b=v0+(v1-v0)*(i+1)/n
            _rq((u1+over,a-over if i==0 else a,eave),(u1+over,b+over if i==n-1 else b,eave),(um,b+over if i==n-1 else b,ridge),(um,a-over if i==0 else a,ridge),mat)
            _rq((u0-over,b+over if i==n-1 else b,eave),(u0-over,a-over if i==0 else a,eave),(um,a-over if i==0 else a,ridge),(um,b+over if i==n-1 else b,ridge),mat)
        for v in (v0,v1): s.B.g.triangle(gmat,P(s.T(u0,v),eave),P(s.T(u1,v),eave),P(s.T(um,v),ridge))
def hip(u0,u1,v0,v1,eave,ridge,inset,over=0.28,mat="roof"):
    u0-=over;u1+=over;v0-=over;v1+=over
    if (u1-u0)>=(v1-v0):
        vm=(v0+v1)/2; a,b=u0+inset,u1-inset; n=max(1,math.ceil((u1-u0)/1.6))
        for i in range(n):
            x0=u0+(u1-u0)*i/n; x1=u0+(u1-u0)*(i+1)/n
            def rx(x): return a+(b-a)*(x-u0)/(u1-u0)
            _rq((x0,v0,eave),(x1,v0,eave),(rx(x1),vm,ridge),(rx(x0),vm,ridge),mat)
            _rq((x1,v1,eave),(x0,v1,eave),(rx(x0),vm,ridge),(rx(x1),vm,ridge),mat)
        s.B.g.triangle(mat,P(s.T(u1,v0),eave),P(s.T(u1,v1),eave),P(s.T(b,vm),ridge))
        s.B.g.triangle(mat,P(s.T(u0,v1),eave),P(s.T(u0,v0),eave),P(s.T(a,vm),ridge))
    else:
        um=(u0+u1)/2; a,b=v0+inset,v1-inset; n=max(1,math.ceil((v1-v0)/1.6))
        for i in range(n):
            y0=v0+(v1-v0)*i/n; y1=v0+(v1-v0)*(i+1)/n
            def ry(y): return a+(b-a)*(y-v0)/(v1-v0)
            _rq((u1,y0,eave),(u1,y1,eave),(um,ry(y1),ridge),(um,ry(y0),ridge),mat)
            _rq((u0,y1,eave),(u0,y0,eave),(um,ry(y0),ridge),(um,ry(y1),ridge),mat)
        s.B.g.triangle(mat,P(s.T(u0,v1),eave),P(s.T(u1,v1),eave),P(s.T(um,b),ridge))
        s.B.g.triangle(mat,P(s.T(u1,v0),eave),P(s.T(u0,v0),eave),P(s.T(um,a),ridge))
def shed(u0,u1,v0,v1,h0,h1,axis="v",over=0.22,mat="roof"):
    # axis v: height h0 at v0 -> h1 at v1 ; axis u: h0 at u0 -> h1 at u1
    if axis=="v":
        n=max(1,math.ceil((u1-u0)/1.6))
        for i in range(n):
            a=u0+(u1-u0)*i/n; b=u0+(u1-u0)*(i+1)/n
            _rq((a,v0-over,h0),(b,v0-over,h0),(b,v1+over,h1),(a,v1+over,h1),mat)
        for u in (u0,u1): s.B.g.triangle("wall",P(s.T(u,v0),h0),P(s.T(u,v1),h1),P(s.T(u,v1),h0))
    else:
        n=max(1,math.ceil((v1-v0)/1.6))
        for i in range(n):
            a=v0+(v1-v0)*i/n; b=v0+(v1-v0)*(i+1)/n
            _rq((u0-over,b,h0),(u0-over,a,h0),(u1+over,a,h1),(u1+over,b,h1),mat)
        for v in (v0,v1): s.B.g.triangle("wall",P(s.T(u0,v),h0),P(s.T(u1,v),h1),P(s.T(u1,v),h0))
def barrel(u0,u1,v0,v1,eave,top,mat="roof"):
    vm=(v0+v1)/2; n=max(1,math.ceil((u1-u0)/2.2)); seg=10
    for i in range(n):
        a=u0+(u1-u0)*i/n; b=u0+(u1-u0)*(i+1)/n
        for k in range(seg):
            t0=k/seg; t1=(k+1)/seg
            vv0=v0+(v1-v0)*t0; vv1=v0+(v1-v0)*t1
            hh0=eave+(top-eave)*math.sin(math.pi*t0)**0.8; hh1=eave+(top-eave)*math.sin(math.pi*t1)**0.8
            _rq((a,vv0,hh0),(b,vv0,hh0),(b,vv1,hh1),(a,vv1,hh1),mat)
    for u in (u0,u1):
        for k in range(seg):
            t0=k/seg; t1=(k+1)/seg
            s.B.g.triangle("wall",P(s.T(u,vm),eave),P(s.T(u,v0+(v1-v0)*t0),eave+(top-eave)*math.sin(math.pi*t0)**0.8),P(s.T(u,v0+(v1-v0)*t1),eave+(top-eave)*math.sin(math.pi*t1)**0.8))
def op(side,fixed,c,w,h0,h1,kind="rect"):
    # flat strip-panel opening on a modelled wall plane; trim backing, accent sub-panels <=1.1m
    def bx(a0,a1,hh0,hh1,mat,dep0,dep1):
        if side=="S": slab(a0,a1,fixed-dep1,fixed-dep0,hh0,hh1,mat)
        elif side=="N": slab(a0,a1,fixed+dep0,fixed+dep1,hh0,hh1,mat)
        elif side=="W": slab(fixed-dep1,fixed-dep0,a0,a1,hh0,hh1,mat)
        else: slab(fixed+dep0,fixed+dep1,a0,a1,hh0,hh1,mat)
    bx(c-w/2-0.09,c+w/2+0.09,h0-0.07,h1+0.07,"trim",0.01,0.06)
    n=max(1,math.ceil(w/1.1))
    for i in range(n):
        a0=c-w/2+w*i/n+0.03; a1=c-w/2+w*(i+1)/n-0.03
        bx(a0,a1,h0,h1,"accent",0.06,0.11)
    if h1-h0>1.2: bx(c-w/2,c+w/2,(h0+h1)/2-0.035,(h0+h1)/2+0.035,"trim",0.11,0.14)
    if kind in ("arch","gothic"):
        steps=3 if kind=="arch" else 2
        for i in range(steps):
            ww=w*(1-(i+1)/(steps+1)); hh=h1+(0.16 if kind=="arch" else 0.3)*(i+1)
            bx(c-ww/2-0.07,c+ww/2+0.07,hh-0.18,hh,"trim",0.01,0.06)
            bx(c-ww/2,c+ww/2,hh-0.16,hh-0.02,"accent",0.06,0.11)
    if kind=="disc":
        bx(c-w/2,c+w/2,h0,h1,"trim",0.11,0.13)
def ops(side,fixed,centers,w,h0,h1,kind="rect"):
    for c in centers: op(side,fixed,c,w,h0,h1,kind)
def band(u0,u1,v0,v1,h0,h1,mat="trim"):
    slab(u0-0.07,u1+0.07,v1-0.02,v1+0.07,h0,h1,mat); slab(u0-0.07,u1+0.07,v0-0.07,v0+0.02,h0,h1,mat)
    slab(u0-0.07,u0+0.02,v0,v1,h0,h1,mat); slab(u1-0.02,u1+0.07,v0,v1,h0,h1,mat)
def porch(u0,u1,v0,v1,deck,roofh,edge="S",cols=4,roof="shed",rail=True):
    slab(u0,u1,v0,v1,0,deck,"trim")
    if edge in "SN":
        vv=v0+0.25 if edge=="S" else v1-0.25
        for i in range(cols): s.column(u0+0.35+(u1-u0-0.7)*(i/(cols-1) if cols>1 else 0.5),vv,deck,roofh,0.13)
        if roof=="shed": shed(u0,u1,v0,v1,roofh-0.35 if edge=="S" else roofh,roofh if edge=="S" else roofh-0.35,"v",0.15)
        else: hip(u0,u1,v0,v1,roofh,roofh+0.8,min(u1-u0,v1-v0)/2,0.15)
        if rail: slab(u0+0.2,u1-0.2,vv-0.05,vv+0.05,deck+0.75,deck+0.85,"trim")
    else:
        uu=u0+0.25 if edge=="W" else u1-0.25
        for i in range(cols): s.column(uu,v0+0.35+(v1-v0-0.7)*(i/(cols-1) if cols>1 else 0.5),deck,roofh,0.13)
        if roof=="shed": shed(u0,u1,v0,v1,roofh-0.35 if edge=="W" else roofh,roofh if edge=="W" else roofh-0.35,"u",0.15)
        else: hip(u0,u1,v0,v1,roofh,roofh+0.8,min(u1-u0,v1-v0)/2,0.15)
        if rail: slab(uu-0.05,uu+0.05,v0+0.2,v1-0.2,deck+0.75,deck+0.85,"trim")
def chim(u,v,h0,h1,w=0.7): s.chimney(u,v,h0,h1,w,mat="wall")
def dormer(side,fixed,c,base,w=1.1,h=1.4,depth=1.2):
    if side=="S":
        rect(c-w/2,c+w/2,fixed,fixed+depth,base,base+h,sides="EWS"); gable(c-w/2,c+w/2,fixed,fixed+depth,base+h,base+h+0.55,"v",0.1); op("S",fixed,c,w*0.62,base+0.25,base+h-0.15)
    elif side=="N":
        rect(c-w/2,c+w/2,fixed-depth,fixed,base,base+h,sides="EWN"); gable(c-w/2,c+w/2,fixed-depth,fixed,base+h,base+h+0.55,"v",0.1); op("N",fixed,c,w*0.62,base+0.25,base+h-0.15)
    elif side=="W":
        rect(fixed,fixed+depth,c-w/2,c+w/2,base,base+h,sides="NSW"); gable(fixed,fixed+depth,c-w/2,c+w/2,base+h,base+h+0.55,"u",0.1); op("W",fixed,c,w*0.62,base+0.25,base+h-0.15)
    else:
        rect(fixed-depth,fixed,c-w/2,c+w/2,base,base+h,sides="NSE"); gable(fixed-depth,fixed,c-w/2,c+w/2,base+h,base+h+0.55,"u",0.1); op("E",fixed,c,w*0.62,base+0.25,base+h-0.15)

def build():
    global s
    s=UVSculptor(PTS,T,_th)
    # Stage 5: Z plan rescaled to documented dims in the 187x221ft
    # rectangle (north wing 68x136ft, south 68x119ft, connector 51x85ft),
    # open ground arcades to the patio, pale flat roofs (trim covers;
    # terracotta only tower hips), centre tower removed, embattlements.
    flat(-20,21.5,9.7,30.4,8,0.7); slab(-19.65,21.15,10.05,30.05,7.88,8.02,'trim')
    flat(0.7,37,-37,-16.3,8,0.7); slab(1.05,36.65,-36.65,-16.65,7.88,8.02,'trim')
    flat(6,21.5,-16.3,9.7,9.5,0.7); slab(6.35,21.15,-15.95,9.35,9.38,9.52,'trim')
    for cu,cv in ((17.5,26.4),(33,-20.3)):
     rect(cu-4,cu+4,cv-4,cv+4,0,10.5); hip(cu-4,cu+4,cv-4,cv+4,10.5,13,3.2)
     slab(cu-4,cu+4,cv+3.7,cv+4.05,9.6,10.5,'wall')
    for u in range(-16,20,6):
     op('N',30.4,u,2.0,5,7.6,'arch'); op('S',9.7,u,2.0,5,7.6,'arch')
     if u<4: op('S',9.7,u,2.6,0.4,4.2,'arch')
     op('N',30.4,u,2.6,0.4,4.2,'arch')
    for u in range(4,36,6):
     op('S',-37,u,2.6,0.4,4.2,'arch'); op('S',-37,u,2.0,5,7.6,'arch'); op('N',-16.3,u,2.0,5,7.6,'arch')
     if u>22: op('N',-16.3,u,2.6,0.4,4.2,'arch')
    for v in range(-13,8,6):
     op('E',21.5,v,2.6,0.4,4.4,'arch'); op('E',21.5,v,2.0,5.4,8.8,'arch')
     op('W',6,v,2.6,0.4,4.4,'arch'); op('W',6,v,2.0,5.4,8.8,'arch')
    # open arcades: connector west face + south wing north face (patio)
    for v in range(-15,10,4): s.column(5.4,v,0,4.2,0.26)
    slab(5.1,6.05,-16.3,9.7,4.2,4.65,'wall')
    for u in list(range(2,6,4))+list(range(23,37,4)): s.column(u,-15.7,0,4.2,0.26)
    slab(0.7,6,-16.3,-15.35,4.2,4.65,'wall'); slab(21.5,37,-16.3,-15.35,4.2,4.65,'wall')
    for u in range(-19,21,3): slab(u,u+1.1,30.05,30.45,8.55,8.95,'wall')
    for u in range(1,37,3): slab(u,u+1.1,-37.05,-36.65,8.55,8.95,'wall')
    band(-20,21.5,9.7,30.4,7.5,8,'trim'); band(0.7,37,-37,-16.3,7.5,8,'trim'); band(6,21.5,-16.3,9.7,9,9.5,'trim')
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8m/total 13m from nomination documented dimensions/storeys and photo proportion; chimney/feature tops checked <= total.",photo_credit="NRHP nomination Text/Photos PDF (cache-az8-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
