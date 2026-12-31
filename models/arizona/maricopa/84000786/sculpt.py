#!/usr/bin/env python3
"""Rancho Joaquina House (84000786), 4630 E. Cheery Lynn Rd., Phoenix.
Evidence: 1924-25 large two-story Spanish Colonial Revival stuccoed adobe tan, gabled red tile roofs, irregular rectangular WNW-ESE massing facade NNE, arched main entry, two-leaf three-light casements batten shutters, five-arch tile shed arcade south glazed, dining wing south, east service/second-story wing, brick chimneys, iron railings. NPS Text Section7 + Photos; guest house/pool/pergola complex not modelled.
MATCH: Nearest 343m2 east rejected as secondary/guest-scale; reassignment to irregular 446m2 west footprint 26.3m whose notched plan fits main+arcade+dining wing, size/shape convergence identity_held. Complex: main house only. Anchor = footprint ring vertex-mean (-111.96992957,33.48525979), never NRHP point.
Frame u=east v=north metres about anchor; modelled bbox within footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84000786"; NAME='Rancho Joaquina House'; GERS="1a5b7bbd-dca8-4b83-aa32-865b5f2b090e"
ANG=0.0; EAVE=6.0; TOTAL=8.2
WALL=[0.84, 0.76, 0.62, 1]; ROOF=[0.62, 0.3, 0.2, 1]; ACCENT=[0.08,0.11,0.15,1]; TEXTURE="stucco"
ANCHOR=(-111.96992957,33.48525979)
FOOTPRINTS=[{'gersId':'1a5b7bbd-dca8-4b83-aa32-865b5f2b090e','version':1,'outline':[[-111.9700759, 33.4851369], [-111.9698291, 33.4851351], [-111.9698279, 33.4852506], [-111.9698027, 33.4852504], [-111.9698023, 33.4852819], [-111.969841, 33.4852821], [-111.96984, 33.4853761], [-111.9699447, 33.4853769], [-111.9699453, 33.4853163], [-111.9699937, 33.4853167], [-111.9699943, 33.4852519], [-111.9700207, 33.4852521], [-111.9700213, 33.4852048], [-111.9700751, 33.4852052], [-111.9700759, 33.4851369]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
from manual_lib import P
PTS=footprint_from_wkb("0103000000010000000f000000d1483ab915fe5bc09aca47f718be404062cd12ae11fe5bc023522ee818be4040e54f0aa911fe5bc0a4ae10b11cbe4040a404583f11fe5bc07a2f63af1cbe40407a85aa3d11fe5bc09deba0b71dbe40407a54fcdf11fe5bc0c76a4eb91dbe40409296cadb11fe5bc049e1d5cd20be40406d5bef9213fe5bc0efdd8bd420be40402c9a739513fe5bc09d5b32d81ebe4040deb4746014fe5bc0f0598ddb1ebe40409cf3f86214fe5bc03369f8bb1cbe40405bbcb3d114fe5bc05ce8a5bd1cbe404019fb37d414fe5bc05deedd301bbe40407e4adfb515fe5bc0b1ec38341bbe4040d1483ab915fe5bc09aca47f718be4040",-111.96992957,33.48525979)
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
    # footprint itself is axis-aligned L (WNW-ESE is facade/street axis); rotation would leave footprint,
    # so irregularity is modelled as stepped facade blocks at offset depths/heights within footprint
    PW(s,-12,-2,-1,9,0,6.0); GABLE(s,-12,-2,-1,9,6.0,8.2,"u")
    PW(s,-2,8,-2,8,0,5.7); GABLE(s,-2,8,-2,8,5.7,7.8,"u")
    PW(s,8,11.5,-1,2.4,0,5.4); GABLE(s,8,11.5,-1,2.4,5.4,7.2,"v")
    PW(s,-2,4,-12,-2,0,4.6); GABLE(s,-2,4,-12,-2,4.6,6.6,"v")
    PORCH(s,-10,6,-5,-2,0.35,3.15,"S",7,0.65,"shedv")
#S2
    F=((-12,9),(-2,9)); F2=((-2,8),(8,8)); Bk=((8,-2),(-12,-2)); Lf=((-12,-1),(-12,9)); Rt=((8,8),(8,-2))
    s.win(F,0.62,1.35,0.35,3.0,'arch')
    for t in (0.18,0.38,0.86):s.win(F,t,1.05,1.0,2.85);s.win(F,t,1.05,3.9,5.55)
    s.win(F,0.62,1.05,3.9,5.55)
    for t in (0.2,0.5,0.8):s.win(F2,t,1.05,1.0,2.85);s.win(F2,t,1.05,3.8,5.35)
    # batten shutters (roof-dark, accent stays glass) beside front casements
    for u,v in [(-10.2,9),(-8.2,9),(-3.4,9),(0,8),(3,8),(6,8)]:
     s.box(u-0.85,u-0.6,v,v+0.1,1.0,2.85,"roof");s.box(u+0.6,u+0.85,v,v+0.1,1.0,2.85,"roof")
    for seg in (Lf,Rt):ROW(s,seg,4,1.0,1.0,2.85);ROW(s,seg,4,1.0,3.9,5.55)
    ROW(s,Bk,7,1.1,1.0,2.9)
    DF=((-2,-12),(4,-12));ROW(s,DF,3,1.1,1.0,2.9);s.win(DF,0.5,1.2,0.35,2.85,'arch')
    EF=((11.5,-1),(11.5,2.4));ROW(s,EF,2,0.9,1.0,2.8);ROW(s,EF,2,0.9,3.8,5.1)
#S3
    for i in range(6):
     u=-8.7+i*2.65;s.win(((u-1.05,-5),(u+1.05,-5)),0.5,1.75,0.55,2.95,'arch')
    BAND(s,-12,-2,-1,9,5.72,6.0,"trim",0.05);BAND(s,-2,8,-2,8,5.42,5.7,"trim",0.05)
    s.chimney(-8,3.5,7.0,8.2,0.75,"wall");s.chimney(5,3.5,7.0,8.2,0.75,"wall")
    s.steps(((-7,9),(-4.6,9)),0.5,w=2.2,top=0.35,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 8.2m from nomination form, documented dimensions and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
