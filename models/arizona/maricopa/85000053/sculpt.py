#!/usr/bin/env python3
"""Matthews Hall (85000053), ASU Campus (Bldg. 172), Tempe.
Evidence: Matthews Hall symmetrical two-story elongated 135x40ft telescoping side wings projecting sleeping-porch bays, buff brick concrete foundation wood detailing, Prairie broad wood cornices/eaves Union Jack vents grouped double-hung windows steel lintels raised brick emphasis. NPS Text+Photos; front south.
MATCH: Named Matthews Hall 59.5/5.5m/799m2; reject nearer McClintock Hall 36.4/3.6m wrong name/oversize. Footprint telescoping plan modelled centre+wings+bays. Anchor = footprint ring vertex-mean (-111.93612613,33.42011832), never NRHP point.
Frame u=east v=north metres about anchor; modelled bbox within footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="85000053"; NAME='Matthews Hall'; GERS="f0d354c9-e69a-4a72-a91b-1054d8b26292"
ANG=0.0; EAVE=7.3; TOTAL=8.6
WALL=[0.72, 0.58, 0.42, 1]; ROOF=[0.42, 0.34, 0.26, 1]; ACCENT=[0.08,0.11,0.15,1]; TEXTURE="brick"
ANCHOR=(-111.93612613,33.42011832)
FOOTPRINTS=[{'gersId':'f0d354c9-e69a-4a72-a91b-1054d8b26292','version':2,'outline':[[-111.9360181, 33.4200638], [-111.9358636, 33.4200638], [-111.9358635, 33.420166], [-111.936018, 33.4201661], [-111.936018, 33.4202235], [-111.936224, 33.4202235], [-111.936224, 33.4201724], [-111.9364107, 33.4201724], [-111.9364107, 33.4200634], [-111.9362224, 33.4200634], [-111.9362224, 33.4200208], [-111.9360181, 33.4200208], [-111.9360181, 33.4200638]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
from manual_lib import P
PTS=footprint_from_wkb("0103000000010000000d000000b3fd75b8e7fb5bc0e39d8da6c4b5404014e17030e5fb5bc0e39d8da6c4b5404049810530e5fb5bc01172deffc7b54040e99d0ab8e7fb5bc0a631b500c8b54040e99d0ab8e7fb5bc05dc136e2c9b54040bd6e1118ebfb5bc05dc136e2c9b54040bd6e1118ebfb5bc046578e35c8b54040f7072527eefb5bc046578e35c8b54040f7072527eefb5bc08f9f32a3c4b5404017725b11ebfb5bc08f9f32a3c4b5404017725b11ebfb5bc0e4d1d73dc3b54040b3fd75b8e7fb5bc0e4d1d73dc3b54040b3fd75b8e7fb5bc0e39d8da6c4b54040",-111.93612613,33.42011832)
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

# --- stage-7 feature depth: Prairie cornice + Union Jack vents ---
def CORNICE(s,u0,u1,v0,v1,top,bead,frieze,crown,proj,ends=(1,1)):
    # substantial stepped wooden cornice: bead, frieze, projecting crown slab
    for (h0,h1,exp) in [(top-crown-frieze-bead,top-crown-frieze,proj*0.62),
                        (top-crown-frieze,top-crown,proj*0.40),
                        (top-crown,top,proj)]:
        s.box(u0-exp*ends[0],u1+exp*ends[1],v0-exp,v1+exp,h0,h1,"trim")
    return top-crown-frieze/2  # frieze centre height
def _fbox(s,face,coord,pos,a0,a1,o0,o1,h0,h1,mat):
    # box on a facade: coord=centre along face, pos=wall plane, a=along offsets,
    # o=outward offsets from pos (o1>o0>=0 outward)
    sgn=-1 if face in "SW" else 1
    lo,hi=sorted((pos+sgn*o0,pos+sgn*o1))
    if face in "SN": s.box(coord+a0,coord+a1,lo,hi,h0,h1,mat)
    else: s.box(lo,hi,coord+a0,coord+a1,h0,h1,mat)
def VENT(s,face,coord,pos,hc,w=1.5,h=0.44):
    # legible Union Jack vent: wood field (roof mat, not accent-black), proud
    # trim frame, diagonal X bars + centre cross, all in front of the frieze
    _fbox(s,face,coord,pos,-w/2,w/2,0.0,0.09,hc-h/2,hc+h/2,"roof")
    fw,fh=w+0.16,h+0.10
    _fbox(s,face,coord,pos,-fw/2,fw/2,0.0,0.16,hc+fh/2-0.07,hc+fh/2,"trim")
    _fbox(s,face,coord,pos,-fw/2,fw/2,0.0,0.16,hc-fh/2,hc-fh/2+0.07,"trim")
    _fbox(s,face,coord,pos,-fw/2,-fw/2+0.07,0.0,0.16,hc-fh/2,hc+fh/2,"trim")
    _fbox(s,face,coord,pos,fw/2-0.07,fw/2,0.0,0.16,hc-fh/2,hc+fh/2,"trim")
    _fbox(s,face,coord,pos,-0.028,0.028,0.0,0.15,hc-h/2,hc+h/2,"trim")
    _fbox(s,face,coord,pos,-w/2,w/2,0.0,0.15,hc-0.028,hc+0.028,"trim")
    sgn=-1 if face in "SW" else 1; vp=pos+sgn*0.13
    for (a0,hh0,a1,hh1) in [(-w/2,hc-h/2,w/2,hc+h/2),(-w/2,hc+h/2,w/2,hc-h/2)]:
        da,dh=a1-a0,hh1-hh0; L=math.hypot(da,dh); pa,ph=-dh/L*0.028,da/L*0.028
        pts=[(a0+pa,hh0+ph),(a0-pa,hh0-ph),(a1-pa,hh1-ph),(a1+pa,hh1+ph)]
        q=[(coord+a,vp,hh) if face in "SN" else (vp,coord+a,hh) for a,hh in pts]
        _quad(s,"trim",q[0],q[1],q[2],q[3])
def BRACKETS(s,face,coords,pos,h0,h1,proj=0.22):
    for c in coords: _fbox(s,face,c,pos,-0.11,0.11,0.0,proj,h0,h1,"trim")
def WINGHIP(s,u0,u1,v0,v1,eave,ridge,ra,rb,over=0.38,ends=(1,1)):
    # hip with ridge along u, stopping flush at the taller centre wall so the
    # wing roof reads as a separate telescoping step, not one merged hip
    a,b=u0-over*ends[0],u1+over*ends[1]; c,d=v0-over,v1+over; vm=(v0+v1)/2
    _quad(s,"roof",(a,c,eave),(b,c,eave),(rb,vm,ridge),(ra,vm,ridge))
    _quad(s,"roof",(b,d,eave),(a,d,eave),(ra,vm,ridge),(rb,vm,ridge))
    _tri(s,"roof",(b,c,eave),(b,d,eave),(rb,vm,ridge))
    _tri(s,"roof",(a,d,eave),(a,c,eave),(ra,vm,ridge))

def build():
    s=UVSculptor(PTS,T,_th); s.win=lambda seg,t,w,h0,h1,kind='rect':WIN(s,seg,t,w,h0,h1,kind)

#S1
    # documented 135x40ft = 41.1x12.2m overall: centre depth shrunk to the same
    # 12.2m as the wings (v -6.1..6.1), taller centre keeps telescoping read;
    # only the sleeping-porch bays project, south to v=-8.2
    # telescoping read strengthened within total 8.6: centre eave raised to
    # 7.3 (ridge 8.6), wing roofs split at the centre wall and lowered to
    # ridge 7.85, so centre cornice/roof step clear of the wings
    PW(s,-21,20,-6,6.1,0,6.6)
    WINGHIP(s,-21,-9,-6,6.1,6.6,7.85,-16.5,-11.0,ends=(1,0))
    WINGHIP(s,10,20,-6,6.1,6.6,7.85,12.0,16.0,ends=(0,1))
    PW(s,-9,10,-6.1,6.1,0,7.3); HIP(s,-9,10,-6.1,6.1,7.3,8.6,inset=5.6,over=0.48)
    for a,b in [(-19,-13),(12,18)]:
     PW(s,a,b,-8.2,-6,0,6.2);HIP(s,a,b,-8.2,-6,6.2,7.05,over=0.30)
#S2
    F=((-21,-6),(20,-6)); Bk=((20,6.1),(-21,6.1)); Lf=((-21,6.1),(-21,-6)); Rt=((20,-6),(20,6.1))
    # grouped double-hung units: triplets of narrow lights, not uniform rows
    for seg in (F,Bk):
     for c in (0.08,0.2,0.8,0.92):
      for d in (-0.018,0,0.018):
       s.win(seg,c+d,0.62,1.1,2.9);s.win(seg,c+d,0.62,4.2,5.7)
    for seg in (Lf,Rt):ROW(s,seg,3,1.1,1.1,2.9);ROW(s,seg,3,1.1,4.2,5.7)
    CF=((-9,-6.1),(10,-6.1)); CB=((10,6.1),(-9,6.1))
    for seg in (CF,CB):
     for cu in (-6.5,-3.0,4.0,7.5):  # grouped triplets, symmetric about door u=0.5
      for d in (-0.75,0,0.75):
       t=(cu+d-seg[0][0])/(seg[1][0]-seg[0][0]); s.win(seg,t,0.62,1.1,2.9);s.win(seg,t,0.62,4.2,6.1)
    s.win(CF,0.5,1.6,0.3,2.9,'door')
    for a,b in [(-19,-13),(12,18)]:
     seg=((a,-8.2),(b,-8.2));ROW(s,seg,3,1.35,1.0,2.9);ROW(s,seg,3,1.35,4.1,5.5)
#S3
    # Prairie cornices: stepped bead/frieze/crown slabs projecting 0.40 (wings,
    # per segment so the step at the centre reads) and 0.44 (centre, higher),
    # with bracket blocks on the frieze between vents; vents are framed
    # Union Jack panels (trim frame + X/cross bars on a wood field)
    CORNICE(s,-21,-9,-6,6.1,6.62,0.12,0.50,0.24,0.40,ends=(1,0))
    CORNICE(s,10,20,-6,6.1,6.62,0.12,0.50,0.24,0.40,ends=(0,1))
    CORNICE(s,-9,10,-6.1,6.1,7.32,0.14,0.60,0.30,0.44)
    for a,b in [(-19,-13),(12,18)]:CORNICE(s,a,b,-8.2,-6,6.24,0.10,0.36,0.22,0.36)
    for face,pos in (("S",-6.16),("N",6.26)):
     for u in (-16,-11.5,12.5,17):VENT(s,face,u,pos,6.13)
     BRACKETS(s,face,(-20.2,-18.2,-13.8,-9.9,10.9,14.8,19.2),pos,5.90,6.36)
    for face,pos in (("S",-6.28),("N",6.28)):
     for u in (-5,0.5,6):VENT(s,face,u,pos,6.72,h=0.50)
     BRACKETS(s,face,(-8,-2.2,3.2,8.8),pos,6.44,7.00,proj=0.24)
    VENT(s,"W",0.05,-21.16,6.13); VENT(s,"E",0.05,20.16,6.13)
    for a,b in [(-19,-13),(12,18)]:
     BRACKETS(s,"S",[a+1.0,a+3.0,a+5.0],-8.34,5.68,6.00,proj=0.20)
    # raised-brick piers marking the telescoping centre junctions, both faces
    for u in (-9,10):
     for v0,v1 in [(-6.34,-6.02),(6.02,6.34)]:
      s.box(u-0.22,u+0.22,v0,v1,0,6.28,"wall"); s.box(u-0.30,u+0.30,v0-0.04,v1+0.04,6.28,6.44,"trim")
    s.chimney(0,0,7.8,8.6,0.8,"wall");s.steps(((-2,-6.1),(2,-6.1)),0.5,w=2.6,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.3m/total 8.6m from nomination form, documented dimensions and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=7,texture_from_stage=7,wall_color_from_stage=7))
if __name__=="__main__":
    main()
