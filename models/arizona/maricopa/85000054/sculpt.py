#!/usr/bin/env python3
"""President's House (85000054), ASU campus, Tempe.
Evidence: President's House symmetrical two-story Western Colonial brick copper-shingle roof faces south, central projecting hipped porch enclosed 1937 four-light casements 12-light door/8-pane sidelights, main 35ft square two-story west bay east bay/fireplace, hipped roof projecting gables boxed eaves central hipped dormer, segmental-arch double-hung, 1931 NW addition. NPS Text+Photos.
MATCH: Piper Writers House candidate 34.7/19.2m/262m2 score>=34 margin 9.7, name is current use of President's House; identity held for name change. Modelled main+bays+porch+NW addition within footprint. Anchor = footprint ring vertex-mean (-111.93305210,33.42053029), never NRHP point.
Frame u=east v=north metres about anchor; modelled bbox within footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="85000054"; NAME="President's House"; GERS="d48e2afa-9b57-4335-82be-19d42d49bea4"
ANG=0.0; EAVE=6.4; TOTAL=9.2
WALL=[0.56, 0.32, 0.26, 1]; ROOF=[0.42, 0.5, 0.44, 1]; ACCENT=[0.08,0.11,0.15,1]; TEXTURE="brick"
ANCHOR=(-111.93305210,33.42053029)
FOOTPRINTS=[{'gersId':'d48e2afa-9b57-4335-82be-19d42d49bea4','version':1,'outline':[[-111.9330193, 33.4204491], [-111.9329614, 33.4204497], [-111.9329617, 33.4204728], [-111.9329462, 33.4204739], [-111.9329496, 33.4205867], [-111.9330366, 33.4205872], [-111.9330542, 33.4205871], [-111.9330561, 33.420639], [-111.9331162, 33.4206388], [-111.9331151, 33.4205846], [-111.9331349, 33.4205845], [-111.9331333, 33.4205189], [-111.9331013, 33.4205181], [-111.933101, 33.4204735], [-111.9330732, 33.4204723], [-111.9330735, 33.4204485], [-111.9330193, 33.4204491]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
from manual_lib import P
PTS=footprint_from_wkb("010300000001000000110000005b029596b6fb5bc0fa10af46d1b540408b5bbba3b5fb5bc0778eb74bd1b54040eb7afda4b5fb5bc0c46d7e0dd2b540405c7bfa63b5fb5bc029a9b816d2b540403e343d72b5fb5bc0f8d0f4c8d5b5404025be24dfb6fb5bc0e08e26cdd5b540404f99f628b7fb5bc04bcf4fccd5b5404055b5ee30b7fb5bc00936ae7fd7b540408a97022db8fb5bc0dfb6007ed7b54040d7796528b8fb5bc0c21957b7d5b540406690717bb8fb5bc02d5a80b6d5b54040bf93bb74b8fb5bc0c96c3590d3b54040bad683eeb7fb5bc023707f89d3b540405ab741edb7fb5bc0d6aa5d13d2b540408ab1a778b7fb5bc0dcaf4c09d2b54040ead0e979b7fb5bc07d93a641d1b540405b029596b6fb5bc0fa10af46d1b54040",-111.93305210,33.42053029)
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
    # documented 35ft square main (10.7m); deeper two-story side bays
    PW(s,-3.85,6.85,-5.35,5.35,0,6.4); HIP(s,-3.85,6.85,-5.35,5.35,6.4,9.2,inset=5.1)
    PW(s,-6.6,-3.85,-3,3,0,6.0); HIP(s,-6.6,-3.85,-3,3,6.0,7.6)
    PW(s,6.85,9.6,-3,3,0,6.0); HIP(s,6.85,9.6,-3,3,6.0,7.6)
    PW(s,-2,5,-9,-5.35,0,3.3); HIP(s,-2,5,-9,-5.35,3.3,4.6)
    PW(s,-6,0,5.35,11.8,0,5.6); HIP(s,-6,0,5.35,11.8,5.6,7.6)
#S2
    F=((-3.85,-5.35),(6.85,-5.35)); Bk=((6.85,5.35),(-3.85,5.35)); Lf=((-3.85,5.35),(-3.85,-5.35)); Rt=((6.85,-5.35),(6.85,5.35))
    ROW(s,F,5,1.05,1.0,2.9,'arch');ROW(s,F,5,1.05,3.9,5.8,'arch')
    for seg in (Lf,Rt,Bk):ROW(s,seg,4,1.0,1.0,2.9,'arch');ROW(s,seg,4,1.0,3.9,5.8,'arch')
    PF=((-2,-9),(5,-9));ROW(s,PF,4,1.25,0.75,2.95);s.win(PF,0.5,1.25,0.3,2.9,'door')
    for seg in [((-6.6,3),(-6.6,-3)),((9.6,-3),(9.6,3))]:ROW(s,seg,2,1.15,1.0,2.9,'arch');ROW(s,seg,2,1.15,3.9,5.7,'arch')
    NF=((-6,11.8),(0,11.8));ROW(s,NF,3,1.0,1.0,2.8,'arch');ROW(s,NF,3,1.0,3.7,5.3,'arch')
#S3
    DORM(s,1.5,-3.8,'S',6.15,1.6,1.5,2.0);BAND(s,-3.85,6.85,-5.35,5.35,6.1,6.4,"trim",0.07)
    s.chimney(8.2,0,6.8,9.2,0.75,"wall");s.steps(((0,-9),(3,-9)),0.5,w=2.0,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.2m from nomination form, documented dimensions and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
