#!/usr/bin/env python3
"""Douglas, Lewis, House (85000188), 815 E. Orangewood Ave., Phoenix.
Evidence: 1923 two-story Colonial Revival white-painted brick, two intersecting saltbox gables E-W/N-S L plan, louvered gable vents, weathered wood shingles, north gable bay offset east battered chimney above ridge, NW entry recessed porch Dutch door sidelights eyebrow dormer, east screened porch eyebrow dormer, rear pergola/servants addition, grouped 3/1 double-hung black louvered shutters leaded ornamental window. NPS Text+Photos; guesthouse/breezeway/garage complex flagged, main footprint modelled.
MATCH: Point-in-footprint 90/0m/197m2 margin 57.7; L outline matches intersecting-gable main block. Complex guest/breezeway outside chosen footprint not modelled. Anchor = footprint ring vertex-mean (-112.06809874,33.54929812), never NRHP point.
Frame u=east v=north metres about anchor; modelled bbox within footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="85000188"; NAME='Douglas, Lewis, House'; GERS="faf8d355-7075-4249-a261-d82e070a1a5f"
ANG=0.0; EAVE=5.6; TOTAL=8.4
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.36, 0.3, 0.24, 1]; ACCENT=[0.08,0.11,0.15,1]; TEXTURE="brick"
ANCHOR=(-112.06809874,33.54929812)
FOOTPRINTS=[{'gersId':'faf8d355-7075-4249-a261-d82e070a1a5f','version':2,'outline':[[-112.0682068, 33.5493439], [-112.0682092, 33.549259], [-112.0681071, 33.549257], [-112.0681078, 33.5492324], [-112.0680198, 33.5492306], [-112.0680162, 33.5493601], [-112.0680612, 33.5493609], [-112.0680618, 33.5493411], [-112.0682068, 33.5493439]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
from manual_lib import P
PTS=footprint_from_wkb("0103000000010000000900000059d70d805d045cc0e860a2e650c6404053d21e8a5d045cc04f04711e4ec6404007c8e1dd5b045cc0ae0caa0d4ec640409066d1e05b045cc0a9f34d3f4dc64040c01eb86f5a045cc0327b34304dc6404049a69e605a045cc0189d876e51c6404019085d1d5b045cc0bf993d7551c64040d746e11f5b045cc0a16c25cf50c6404059d70d805d045cc0e860a2e650c64040",-112.06809874,33.54929812)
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
    # saltbox profiles: ridge offset, long rear slope + short steep front slope (not symmetric gables)
    PW(s,-9.8,7.4,0,6.6,0,5.6); PW(s,2,7.4,-7.2,6.6,0,5.6)
    _quad(s,"roof",(-10.1,-0.35,4.9),(7.7,-0.35,4.9),(7.7,4.7,8.4),(-10.1,4.7,8.4))  # long south slope
    _quad(s,"roof",(7.7,6.95,5.6),(-10.1,6.95,5.6),(-10.1,4.7,8.4),(7.7,4.7,8.4))  # short north slope
    _tri(s,"wall",(-9.8,0,5.6),(-9.8,6.6,5.6),(-9.8,4.7,8.4)); _tri(s,"wall",(7.4,6.6,5.6),(7.4,0,5.6),(7.4,4.7,8.4))
    _quad(s,"roof",(1.65,-7.5,4.9),(1.65,6.9,4.9),(5.9,6.9,8.2),(5.9,-7.5,8.2))  # long west slope, N-S wing
    _quad(s,"roof",(7.65,-7.5,5.6),(7.65,6.9,5.6),(5.9,6.9,8.2),(5.9,-7.5,8.2))  # short east slope
    _tri(s,"wall",(2,-7.2,5.6),(7.4,-7.2,5.6),(5.9,-7.2,8.2))
#S2
    F=((-9.8,6.6),(7.4,6.6)); Bk=((7.4,-7.2),(2,-7.2)); Lf=((-9.8,0),(-9.8,6.6)); Rt=((7.4,6.6),(7.4,-7.2)); Sf=((-9.8,0),(2,0))
    # entry recessed in NW porch (below), not flush on north face
    for t in (0.3,0.45,0.62,0.78,0.92):s.win(F,t,1.0,1.0,2.85);s.win(F,t,1.0,3.8,5.3)
    for seg in (Lf,Rt,Sf):ROW(s,seg,4,1.0,1.0,2.85);ROW(s,seg,4,1.0,3.8,5.3)
    ROW(s,Bk,3,1.0,1.0,2.85);ROW(s,Bk,3,1.0,3.8,5.3)
#S3
    # recessed NW entry porch: deck, posts, shed roof, Dutch door + sidelights on back wall, eyebrow dormer above
    s.box(-9.8,-6.6,3.6,6.75,0,0.35,"trim")
    for u in (-9.5,-6.9):s.column(u,6.45,0.35,2.95,0.11,"trim")
    SHED(s,-9.8,-6.6,3.6,6.75,3.35,2.95,"v",0.15)
    PB=((-9.8,3.62),(-6.6,3.62));s.win(PB,0.5,1.15,0.35,2.7,'door');s.win(PB,0.22,0.42,0.8,2.55);s.win(PB,0.78,0.42,0.8,2.55)
    DORM(s,-8.2,5.6,'N',4.85,2.6,0.8,1.4)  # wide low eyebrow dormer over NW porch
    DORM(s,4.7,5.2,'N',4.9,1.5,0.85,1.5)
    s.box(6.05,7.15,2.75,3.85,5.6,6.9,"wall");s.chimney(6.6,3.3,6.9,8.4,0.8,"wall")  # battered chimney
    for t in (0.3,0.45,0.62,0.78):
     u=-9.8+17.2*t;s.box(u-0.85,u-0.58,6.6,6.72,1.0,2.85,"roof");s.box(u+0.58,u+0.85,6.6,6.72,1.0,2.85,"roof")  # shutters, accent=glass only
    PORCH(s,2,7.4,-7.2,-5.2,0.35,3.0,"S",4,0.45,"shedv")  # screened porch
    SP=((2,-7.22),(7.4,-7.22));ROW(s,SP,3,0.95,0.75,2.7)
    s.steps(((-9.2,6.6),(-6.2,6.6)),0.5,w=1.8,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.4m from nomination form, documented dimensions and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
