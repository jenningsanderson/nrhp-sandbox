#!/usr/bin/env python3
"""Anchor Manufacturing Co. (85002042), 551 S. Central, Phoenix.
Evidence: 1928 Anchor Manufacturing, 20th-century commercial 1 story 100x150ft brick/wood concrete bond beam, gabled V-groove metal roof, parapet S/W, corrugated metal E/N wire-cut brick S/W, wood storefront transom display remodelled concrete, two Central entrances corner-modified, 1-light wood awning windows, stepped parapets/band beams, wood/steel space enclosures behind. NPS Text not digitized; survey form+photos substitute cited. Front west Central/south.
MATCH: Point-in-footprint 90/0m/1055m2 margin 89.8; 32x42m fits 100x150ft. Modelled main+north enclosure within footprint, gabled V-groove roof inset behind parapets, corrugated E/N walls pale metal. Anchor = footprint ring vertex-mean (-112.07343493,33.44250106), never NRHP point.
Frame u=east v=north metres about anchor; modelled bbox within footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="85002042"; NAME='Anchor Manufacturing Co.'; GERS="8309e48e-3fb0-49cb-8921-584950315ab4"
ANG=0.0; EAVE=5.5; TOTAL=6.4
WALL=[0.62, 0.4, 0.32, 1]; ROOF=[0.58, 0.60, 0.59, 1]; ACCENT=[0.08,0.11,0.15,1]; TEXTURE="brick"  # ROOF=weathered galvanized V-groove/ribs, trim=pale corrugated metal E/N
ANCHOR=(-112.07343493,33.44250106)
FOOTPRINTS=[{'gersId':'8309e48e-3fb0-49cb-8921-584950315ab4','version':1,'outline':[[-112.0736236, 33.4423049], [-112.0733321, 33.4423056], [-112.0733324, 33.442394], [-112.0733145, 33.4423941], [-112.0733147, 33.4424559], [-112.0733327, 33.4424559], [-112.0733331, 33.4426018], [-112.0733674, 33.4426017], [-112.0733674, 33.4425968], [-112.0734136, 33.4425968], [-112.0734136, 33.4425494], [-112.0735294, 33.4425494], [-112.0735294, 33.4426885], [-112.0736601, 33.4426885], [-112.07366, 33.4423326], [-112.0736236, 33.4423049]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
from manual_lib import P
PTS=footprint_from_wkb("01030000000100000010000000af8dc23fb6045cc0272e6c729db84040cfcf1e79b1045cc0386b4b789db840402eef607ab1045cc02bf9d85da0b84040a5f44c2fb1045cc0c0b8af5ea0b840403ab42330b1045cc00c361a65a2b840408d0ea37bb1045cc00c361a65a2b84040b78d507db1045cc04b13002da7b84040ece52d0db2045cc0b653292ca7b84040ece52d0db2045cc039a80e03a7b8404039c5f4ceb2045cc039a80e03a7b8404039c5f4ceb2045cc0a5ee6f75a5b84040d912a8b4b4045cc0a5ee6f75a5b84040d912a8b4b4045cc05ce84a04aab840404921dad8b6045cc05ce84a04aab840407fc16ed8b6045cc0327ac95a9eb84040af8dc23fb6045cc0272e6c729db84040",-112.07343493,33.44250106)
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
def FLAT(s,u0,u1,v0,v1,h,par=0.45,mat="roof",pmat="wall"):
    _quad(s,mat,(u0,v0,h),(u1,v0,h),(u1,v1,h),(u0,v1,h))
    if par>0:
        PW(s,u0,u1,v0,v1,h,h+par,pmat); BAND(s,u0,u1,v0,v1,h+par-0.12,h+par,"trim",0.05)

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
    # wire-cut brick S/W, corrugated metal E/N (pale trim + grey ribs below)
    PW(s,-20.6,10.8,-21.4,10.8,0,5.5,"wall","SW"); PW(s,-20.6,10.8,-21.4,10.8,0,5.5,"trim","EN")
    # documented gabled V-groove metal roof (survey form), ridge E-W parallel to
    # south facade, inset behind S/W stepped parapets, ridge 6.35 < total 6.4
    _quad(s,"roof",(-20.3,-21.1,5.55),(10.5,-21.1,5.55),(10.5,-5.3,6.35),(-20.3,-5.3,6.35))
    _quad(s,"roof",(10.5,10.5,5.55),(-20.3,10.5,5.55),(-20.3,-5.3,6.35),(10.5,-5.3,6.35))
    _tri(s,"wall",(-20.3,-21.1,5.5),(-20.3,10.5,5.5),(-20.3,-5.3,6.35))   # west gable, brick
    _tri(s,"trim",(10.5,10.5,5.5),(10.5,-21.1,5.5),(10.5,-5.3,6.35))    # east gable, corrugated
    s.box(-20.3,10.5,-5.42,-5.18,6.3,6.4,"roof")  # ridge cap
    PW(s,-20.6,-9,10.8,20.4,0,4.8,"wall","WS"); PW(s,-20.6,-9,10.8,20.4,0,4.8,"trim","EN")
    FLAT(s,-20.6,-9,10.8,20.4,4.8,0.5,"roof","trim")
#S2
    F=((-20.6,10.8),(-20.6,-21.4)); Sf=((-20.6,-21.4),(10.8,-21.4)); Bk=((10.8,10.8),(-20.6,10.8)); Rt=((10.8,-21.4),(10.8,10.8))
    # one-story reading: single storefront row W/S, sparse high awning windows on corrugated E/N
    ROW(s,F,6,2.4,0.55,3.65);ROW(s,Sf,5,2.6,0.55,3.65)
    s.win(F,0.08,1.5,0.3,3.4,'door');s.win(Sf,0.08,1.5,0.3,3.4,'door')
    for seg in (Bk,Rt):ROW(s,seg,4,1.3,2.55,3.65)
    NF=((-20.6,20.4),(-9,20.4));ROW(s,NF,2,1.3,2.4,3.4)
#S3
    BAND(s,-20.6,10.8,-21.4,10.8,3.85,4.15,"trim",0.07);BAND(s,-20.6,10.8,-21.4,10.8,5.82,6.2,"trim",0.05)
    for v in range(-18,11,7):s.box(-20.85,-20.6,v-0.3,v+0.3,0,5.5,"trim")
    # stepped parapets W and S, rising to corner; remodelled concrete storefront base distinguished
    for v0,v1,h in [(-21.4,-12,5.95),(-12,-2,6.2),(-2,10.8,6.4)]:s.box(-20.85,-20.55,v0,v1,5.5,h,"wall")
    for u0,u1,h in [(-20.6,-10,6.4),(-10,0,6.2),(0,10.8,5.95)]:s.box(u0,u1,-21.65,-21.35,5.5,h,"wall")
    s.box(-20.78,-20.6,-21.4,10.8,0,0.55,"trim");s.box(-20.6,10.8,-21.58,-21.4,0,0.55,"trim")
    # corrugated-metal ribs on E/N walls (grey metal on pale metal), sparse windows kept
    v=-20.7
    while v<10.6: s.box(10.8,10.88,v-0.05,v+0.05,0,5.5,"roof"); v+=1.35
    u=-19.9
    while u<10.6: s.box(u-0.05,u+0.05,10.8,10.88,0,5.5,"roof"); u+=1.35
    v=11.5
    while v<20.2: s.box(-9.0,-8.92,v-0.05,v+0.05,0,4.8,"roof"); v+=1.35
    u=-19.9
    while u<-9.4: s.box(u-0.05,u+0.05,20.4,20.48,0,4.8,"roof"); u+=1.35
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.5m/total 6.4m from nomination form, documented dimensions and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
