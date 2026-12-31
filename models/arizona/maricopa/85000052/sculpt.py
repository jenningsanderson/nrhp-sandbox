#!/usr/bin/env python3
"""Main Building, Tempe Normal School (85000052), ASU Campus, Tempe.
Evidence: Old Main 2.5 stories full basement, massing 30x135ft hipped/projecting gable pressed-metal roof castellated cresting/ridge finials, brick granite base red sandstone copings/entry hoods, north facade two projecting gables separated 1953 fire stair, originally two-story wood porch/stone stair, stone lintels/string courses sill level, north circular-arch upper windows south segmental, chimneys. NPS Text+Photos; front north.
MATCH: Point-in-footprint named Old Main 90/0m/1168m2 margin 65; footprint includes south wing/fire stair, modelled main+projecting gables+south wing within footprint. Anchor = footprint ring vertex-mean (-111.93399906,33.42053660), never NRHP point.
Frame u=east v=north metres about anchor; modelled bbox within footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="85000052"; NAME='Main Building, Tempe Normal School'; GERS="5066b6de-e56e-4fb5-be4c-ba9bf999935d"
ANG=0.0; EAVE=10.0; TOTAL=15.0
WALL=[0.56, 0.32, 0.26, 1]; ROOF=[0.62, 0.64, 0.66, 1]; ACCENT=[0.08,0.11,0.15,1]; TEXTURE="brick"
ANCHOR=(-111.93399906,33.42053660)
FOOTPRINTS=[{'gersId':'5066b6de-e56e-4fb5-be4c-ba9bf999935d','version':2,'outline':[[-111.9340144, 33.420372], [-111.9338601, 33.4203719], [-111.93386, 33.4204221], [-111.9339201, 33.4204221], [-111.9339201, 33.4204722], [-111.9336997, 33.4204722], [-111.9336997, 33.4205695], [-111.9337488, 33.4205695], [-111.9337487, 33.420694], [-111.9339421, 33.4206941], [-111.9340277, 33.4206941], [-111.9340855, 33.4206941], [-111.9341725, 33.4206966], [-111.9341717, 33.4206746], [-111.934203, 33.4206764], [-111.9342031, 33.4206462], [-111.9342031, 33.4205432], [-111.934203, 33.4205], [-111.9341705, 33.4204992], [-111.9341695, 33.4204753], [-111.9339629, 33.4204723], [-111.9339629, 33.420422], [-111.9340144, 33.420422], [-111.934014, 33.4204027], [-111.9340144, 33.420372]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
from manual_lib import P
PTS=footprint_from_wkb("010300000001000000190000008e7f55e4c6fb5bc0ba13ecbfceb540408422275dc4fb5bc0255415bfceb54040b9c2bb5cc4fb5bc001023164d0b54040eea4cf58c5fb5bc001023164d0b54040eea4cf58c5fb5bc047f07508d2b540403ef262bcc1fb5bc047f07508d2b540403ef262bcc1fb5bc0f818ac38d5b5404079ab538ac2fb5bc0f818ac38d5b54040ae4be889c2fb5bc0cccf0d4dd9b54040e2f615b5c5fb5bc0618fe44dd9b54040b8431e1cc7fb5bc0618fe44dd9b54040bd8a8c0ec8fb5bc0618fe44dd9b54040a514747bc9fb5bc0ea44dd62d9b5404051161978c9fb5bc002a150aad8b54040ce3461fbc9fb5bc079196ab9d8b540409994ccfbc9fb5bc0e51714bcd7b540409994ccfbc9fb5bc010470d5cd4b54040ce3461fbc9fb5bc0e7fba9f1d2b54040d4981073c9fb5bc041fff3ead2b54040ecdade6ec9fb5bc04d237722d2b5404059cb530cc6fb5bc0dcaf4c09d2b5404059cb530cc6fb5bc06c425a63d0b540408e7f55e4c6fb5bc06c425a63d0b540406500a8e2c6fb5bc036d373c1cfb540408e7f55e4c6fb5bc0ba13ecbfceb54040",-111.93399906,33.42053660)
T,_th=uv_transform(ANG)

# --- panelised primitives (geometry only; all massing/bays explicit below) ---
def _seg(s,p,q,h0,h1,mat="wall",off=0.0):
    n=max(1,math.ceil(math.hypot(q[0]-p[0],q[1]-p[1])/1.6)); m=max(1,math.ceil(abs(h1-h0)/1.6))
    for i in range(n):
        a=(p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n); b=(p[0]+(q[0]-p[0])*(i+1)/n,p[1]+(q[1]-p[1])*(i+1)/n)
        for j in range(m): s.seg(a,b,h0+(h1-h0)*j/m,h0+(h1-h0)*(j+1)/m,mat,off)
def PW(s,u0,u1,v0,v1,h0,h1,mat="wall",sides="NESW"):
    if "N" in sides:_seg(s,(u0,v1),(u1,v1),h0,h1,mat)
    if "S" in sides:_seg(s,(u1,v0),(u0,v0),h0,h1,mat)
    if "E" in sides:_seg(s,(u1,v0),(u1,v1),h0,h1,mat)
    if "W" in sides:_seg(s,(u0,v1),(u0,v0),h0,h1,mat)
def BAND(s,u0,u1,v0,v1,h0,h1,mat="trim",off=0.06):
    for p,q in [((u0,v1),(u1,v1)),((u1,v0),(u0,v0)),((u1,v0),(u1,v1)),((u0,v1),(u0,v0))]:_seg(s,p,q,h0,h1,mat,off)
def _quad(s,mat,a,b,c,d):
    n=max(1,math.ceil(max(math.dist(a,b),math.dist(d,c))/1.6)); m=max(1,math.ceil(max(math.dist(b,c),math.dist(a,d))/1.6))
    def mix(i,j):
        x,y=i/n,j/m; return (a[0]*(1-x)*(1-y)+b[0]*x*(1-y)+c[0]*x*y+d[0]*(1-x)*y,
                              a[1]*(1-x)*(1-y)+b[1]*x*(1-y)+c[1]*x*y+d[1]*(1-x)*y,
                              a[2]*(1-x)*(1-y)+b[2]*x*(1-y)+c[2]*x*y+d[2]*(1-x)*y)
    for i in range(n):
        for j in range(m):
            p=[mix(i,j),mix(i+1,j),mix(i+1,j+1),mix(i,j+1)]
            s.B.roof_quad(mat,(s.T(p[0][0],p[0][1]),p[0][2]),(s.T(p[1][0],p[1][1]),p[1][2]),(s.T(p[2][0],p[2][1]),p[2][2]),(s.T(p[3][0],p[3][1]),p[3][2]))
def _tri(s,mat,a,b,c):
    n=max(1,math.ceil(max(math.dist(a,b),math.dist(b,c),math.dist(c,a))/1.6))
    def mix(i,j):
        k=n-i-j; return tuple((a[q]*k+b[q]*i+c[q]*j)/n for q in range(3))
    for i in range(n):
        for j in range(n-i):
            for t in [(mix(i,j),mix(i+1,j),mix(i,j+1))]+([(mix(i+1,j),mix(i+1,j+1),mix(i,j+1))] if i+j<n-1 else []):
                s.B.g.triangle(mat,P(s.T(t[0][0],t[0][1]),t[0][2]),P(s.T(t[1][0],t[1][1]),t[1][2]),P(s.T(t[2][0],t[2][1]),t[2][2]))
def GABLE(s,u0,u1,v0,v1,eave,ridge,axis="u",over=0.32,mat="roof",gmat="wall"):
    if axis=="u":
        vm=(v0+v1)/2
        _quad(s,mat,(u0-over,v0-over,eave),(u1+over,v0-over,eave),(u1+over,vm,ridge),(u0-over,vm,ridge))
        _quad(s,mat,(u1+over,v1+over,eave),(u0-over,v1+over,eave),(u0-over,vm,ridge),(u1+over,vm,ridge))
        _tri(s,gmat,(u0,v0,eave),(u0,v1,eave),(u0,vm,ridge)); _tri(s,gmat,(u1,v1,eave),(u1,v0,eave),(u1,vm,ridge))
    else:
        um=(u0+u1)/2
        _quad(s,mat,(u1+over,v0-over,eave),(u1+over,v1+over,eave),(um,v1+over,ridge),(um,v0-over,ridge))
        _quad(s,mat,(u0-over,v1+over,eave),(u0-over,v0-over,eave),(um,v0-over,ridge),(um,v1+over,ridge))
        _tri(s,gmat,(u0,v0,eave),(u1,v0,eave),(um,v0,ridge)); _tri(s,gmat,(u1,v1,eave),(u0,v1,eave),(um,v1,ridge))
def HIP(s,u0,u1,v0,v1,eave,ridge,inset=None,over=0.32,mat="roof"):
    u0,u1,v0,v1=u0-over,u1+over,v0-over,v1+over
    if (u1-u0)>=(v1-v0):
        vm=(v0+v1)/2; ins=inset if inset is not None else (v1-v0)/2; a,b=u0+ins,u1-ins
        if b<a:a=b=(u0+u1)/2
        _quad(s,mat,(u0,v0,eave),(u1,v0,eave),(b,vm,ridge),(a,vm,ridge))
        _quad(s,mat,(u1,v1,eave),(u0,v1,eave),(a,vm,ridge),(b,vm,ridge))
        _tri(s,mat,(u1,v0,eave),(u1,v1,eave),(b,vm,ridge)); _tri(s,mat,(u0,v1,eave),(u0,v0,eave),(a,vm,ridge))
    else:
        um=(u0+u1)/2; ins=inset if inset is not None else (u1-u0)/2; a,b=v0+ins,v1-ins
        if b<a:a=b=(v0+v1)/2
        _quad(s,mat,(u1,v0,eave),(u1,v1,eave),(um,b,ridge),(um,a,ridge))
        _quad(s,mat,(u0,v1,eave),(u0,v0,eave),(um,a,ridge),(um,b,ridge))
        _tri(s,mat,(u0,v1,eave),(u1,v1,eave),(um,b,ridge)); _tri(s,mat,(u1,v0,eave),(u0,v0,eave),(um,a,ridge))
def SHED(s,u0,u1,v0,v1,h0,h1,axis="v",over=0.25,mat="roof"):
    if axis=="v":_quad(s,mat,(u0-over,v0-over,h0),(u1+over,v0-over,h0),(u1+over,v1+over,h1),(u0-over,v1+over,h1))
    else:_quad(s,mat,(u0-over,v1+over,h0),(u0-over,v0-over,h0),(u1+over,v0-over,h1),(u1+over,v1+over,h1))
def FLAT(s,u0,u1,v0,v1,h,par=0.45,mat="roof"):
    _quad(s,mat,(u0,v0,h),(u1,v0,h),(u1,v1,h),(u0,v1,h))
    if par>0:
        PW(s,u0,u1,v0,v1,h,h+par,"wall"); BAND(s,u0,u1,v0,v1,h+par-0.12,h+par,"trim",0.05)

def WIN(s,seg,t,w,h0,h1,kind="rect"):
    a,b=seg; L=math.hypot(b[0]-a[0],b[1]-a[1]) or 1; d=((b[0]-a[0])/L,(b[1]-a[1])/L); n=(d[1],-d[0])
    c=(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
    cen=(sum(q[0] for q in PTS)/len(PTS),sum(q[1] for q in PTS)/len(PTS))
    if (c[0]-cen[0])*n[0]+(c[1]-cen[1])*n[1]<0:n=(-n[0],-n[1])
    def panel(off_along,wid,hh0,hh1,mat,depth=0.16):
        cc=(c[0]+d[0]*off_along+n[0]*depth/2,c[1]+d[1]*off_along+n[1]*depth/2)
        if abs(d[0])>abs(d[1]):s.box(cc[0]-wid/2,cc[0]+wid/2,cc[1]-depth/2,cc[1]+depth/2,hh0,hh1,mat)
        else:s.box(cc[0]-depth/2,cc[0]+depth/2,cc[1]-wid/2,cc[1]+wid/2,hh0,hh1,mat)
    if kind=="disc":
        r=w/2; hc=(h0+h1)/2
        for i in range(7):
            x=-r+2*r*(i+0.5)/7; hh=r*math.sqrt(max(0.05,1-(x/r)**2)); panel(x,2*r/7,hc-hh,hc+hh,"accent")
        return
    top=h1-w/2 if kind=="arch" else h1
    panel(0,w+0.18,h0-0.07,top+0.07,"trim",0.10); panel(0,w,h0,top,"accent",0.18)
    if kind=="arch":
        r=w/2
        for i in range(7):
            x=-r+2*r*(i+0.5)/7; hh=r*math.sqrt(max(0.03,1-(x/r)**2)); panel(x,2*r/7,top,top+hh,"accent",0.18)
    if kind=="door":
        panel(0,w,h1+0.08,h1+0.5,"accent",0.18)
        if w>1.3:panel(0,0.08,h0,h1,"trim",0.22)
    else:
        panel(0,0.07,h0,top,"trim",0.22); panel(0,w,(h0+top)/2-0.035,(h0+top)/2+0.035,"trim",0.22)
def ROW(s,seg,n,w,h0,h1,kind="rect"):
    for i in range(n):WIN(s,seg,(i+0.5)/n,w,h0,h1,kind)
def PORCH(s,u0,u1,v0,v1,deck,roofh,edge,cols,rise=0.7,kind="hip"):
    s.box(u0,u1,v0,v1,0,deck,"trim")
    if kind=="hip":HIP(s,u0,u1,v0,v1,roofh,roofh+rise,over=0.22)
    elif kind=="shedv":SHED(s,u0,u1,v0,v1,roofh,roofh+rise,"v",0.22)
    elif kind=="shedu":SHED(s,u0,u1,v0,v1,roofh,roofh+rise,"u",0.22)
    elif kind=="gableu":GABLE(s,u0,u1,v0,v1,roofh,roofh+rise,"u",0.22)
    elif kind=="gablev":GABLE(s,u0,u1,v0,v1,roofh,roofh+rise,"v",0.22)
    pts=[]
    if edge=="S":pts=[(u0+0.25+(u1-u0-0.5)*i/max(1,cols-1),v0+0.25) for i in range(cols)]
    if edge=="N":pts=[(u0+0.25+(u1-u0-0.5)*i/max(1,cols-1),v1-0.25) for i in range(cols)]
    if edge=="W":pts=[(u0+0.25,v0+0.25+(v1-v0-0.5)*i/max(1,cols-1)) for i in range(cols)]
    if edge=="E":pts=[(u1-0.25,v0+0.25+(v1-v0-0.5)*i/max(1,cols-1)) for i in range(cols)]
    for u,v in pts:s.column(u,v,deck,roofh,0.13,"trim")
def DORM(s,u,v,face,base,w=1.1,h=1.3,depth=1.4):
    s.dormer(u,v,face,base,w,h,depth)

def build():
    s=UVSculptor(PTS,T,_th); s.win=lambda seg,t,w,h0,h1,kind='rect':WIN(s,seg,t,w,h0,h1,kind)

#S1
    # documented 30x135ft main: 40.0 x 9.1 m, steep hip; projecting north gables full height
    PW(s,-17,23,5,14.1,0,10.0); HIP(s,-17,23,5,14.1,10.0,15.0,inset=4.4)
    PW(s,-12,-4,14.1,17.4,0,10.6); GABLE(s,-12,-4,14.1,17.4,10.6,14.6,"v",0.25)
    PW(s,8,16,14.1,17.4,0,10.6); GABLE(s,8,16,14.1,17.4,10.6,14.6,"v",0.25)
    PW(s,-1,12,-13,5,0,7.5); HIP(s,-1,12,-13,5,7.5,10.5)
    PW(s,0.5,3.5,14.1,17.2,0,11.0); FLAT(s,0.5,3.5,14.1,17.2,11.0,0.3)
#S2
    F=((-17,14.1),(23,14.1)); Bk=((23,5),(-17,5)); Lf=((-17,5),(-17,14.1)); Rt=((23,14.1),(23,5))
    ROW(s,F,12,1.15,1.2,3.6,'arch');ROW(s,F,12,1.15,4.8,7.4,'arch');ROW(s,F,12,1.0,8.2,9.7,'arch')
    s.win(F,0.5,1.7,0.4,3.4,'arch')
    for seg in (Lf,Rt):ROW(s,seg,3,1.1,1.2,3.6,'arch');ROW(s,seg,3,1.1,4.8,7.4,'arch')
    ROW(s,Bk,12,1.1,1.2,3.6,'arch');ROW(s,Bk,12,1.1,4.8,7.4,'arch')
    for seg in [((-12,17.4),(-4,17.4)),((8,17.4),(16,17.4))]:
     ROW(s,seg,3,1.1,1.2,3.6,'arch');ROW(s,seg,3,1.1,4.8,7.4,'arch');s.win(seg,0.5,0.9,11.0,12.8,'arch')
    SF=((-1,-13),(12,-13));ROW(s,SF,5,1.1,1.2,3.4,'arch');ROW(s,SF,5,1.1,4.6,6.9,'arch')
#S3
    for h in (3.85,7.65,9.75):BAND(s,-17,23,5,14.1,h,h+0.28,"trim",0.07)
    s.chimney(-8,9.5,13.2,15.0,0.9,"wall");s.chimney(12,9.5,13.2,15.0,0.9,"wall")
    for u in (-14,-8,-2,4,10,16,21):s.cone(u,9.55,0.22,14.55,15.0,"trim",6)  # ridge finials; undocumented dormers removed
    s.box(-16,22,9.42,9.68,14.82,15.0,"trim")  # castellated cresting strip
    s.steps(((-2,14.1),(6,14.1)),0.5,w=3.2,top=0.7,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.0m/total 15.0m from nomination form, documented dimensions and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
