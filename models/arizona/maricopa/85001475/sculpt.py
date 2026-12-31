#!/usr/bin/env python3
"""Stoughton, Ralph H., Estate (85001475), 805 W. South Mountain Ave., Phoenix.
Evidence: 1930-31 one-story Spanish Colonial Revival stuccoed adobe, asymmetrical archways varied mission-tile roofs, main flat rolled roof parapet mission-tile coping steps down rear, NW one-room low hipped mission-tile wing, shed porch roofs, L north facade large living window verandah massive beam/fan brackets adobe piers exposed rafters, S-stair roof garden, east battered chimney, rear half-circular observatory casement band/door, SW garage/maid + wood porte cochere. NPS Text+Photos; flat roof pale, terracotta only documented mission tile.
MATCH: Named Ralph H. Stoughton Estate 136.7 point-in/polygon overlap/580m2; footprint includes garage/porte/observatory, modelled all within footprint. Anchor = footprint ring vertex-mean (-112.08657750,33.36995950), never NRHP point.
Frame u=east v=north metres about anchor; modelled bbox within footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="85001475"; NAME='Stoughton, Ralph H., Estate'; GERS="abb86c04-09ff-49fd-9043-6a93142ef8b4"
ANG=0.0; EAVE=3.8; TOTAL=5.2
WALL=[0.9, 0.86, 0.78, 1]; ROOF=[0.64, 0.34, 0.22, 1]; ACCENT=[0.08,0.11,0.15,1]; TEXTURE="stucco"
ANCHOR=(-112.08657750,33.36995950)
FOOTPRINTS=[{'gersId':'abb86c04-09ff-49fd-9043-6a93142ef8b4','version':3,'outline':[[-112.0867122, 33.3699817], [-112.0867088, 33.3698049], [-112.0863981, 33.3698091], [-112.0863999, 33.3699007], [-112.0865056, 33.3698993], [-112.0865084, 33.3700427], [-112.0866073, 33.3700413], [-112.0866077, 33.3700669], [-112.0866643, 33.3700661], [-112.0866627, 33.3699823], [-112.0867122, 33.3699817]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
from manual_lib import P
PTS=footprint_from_wkb("0103000000010000000b00000082ca53b18c055cc02acf728f5baf4040a01111a38c055cc045b357c455af4040f07be58b87055cc0b02193e755af40402c38729387055cc03ea2f8e758af4040efbac84e89055cc01a283adc58af40401335875a89055cc0d04f278f5daf4040124658f98a055cc0acd568835daf40403cc505fb8a055cc0826a285a5eaf4040c48e6be88b055cc0dc6d72535eaf40401e92b5e18b055cc0a74c7b945baf404082ca53b18c055cc02acf728f5baf4040",-112.08657750,33.36995950)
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
def FLAT(s,u0,u1,v0,v1,h,par=0.45,mat="roof",cmat="trim"):
    _quad(s,mat,(u0,v0,h),(u1,v0,h),(u1,v1,h),(u0,v1,h))
    if par>0:
        PW(s,u0,u1,v0,v1,h,h+par,"wall"); BAND(s,u0,u1,v0,v1,h+par-0.17,h+par,cmat,0.06)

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
def PORCH(s,u0,u1,v0,v1,deck,roofh,edge,cols,rise=0.7,kind="hip",mat="roof"):
    s.box(u0,u1,v0,v1,0,deck,"trim")
    if kind=="hip":HIP(s,u0,u1,v0,v1,roofh,roofh+rise,over=0.22,mat=mat)
    elif kind=="shedv":SHED(s,u0,u1,v0,v1,roofh,roofh+rise,"v",0.22,mat)
    elif kind=="shedu":SHED(s,u0,u1,v0,v1,roofh,roofh+rise,"u",0.22,mat)
    elif kind=="gableu":GABLE(s,u0,u1,v0,v1,roofh,roofh+rise,"u",0.22,mat)
    elif kind=="gablev":GABLE(s,u0,u1,v0,v1,roofh,roofh+rise,"v",0.22,mat)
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
    # varied mission-tile roof levels: flat main steps down to rear, tile coping, hipped NW wing, tile sheds
    PW(s,-7,6,0,6,0,3.8); FLAT(s,-7,6,0,6,3.8,0.55,"trim","roof")  # pale rolled flat roof, mission-tile coping only
    PW(s,-7,6,-6,0,0,3.15); FLAT(s,-7,6,-6,0,3.15,0.45,"trim","roof")  # stepped-down rear flat roof, same palette
    PW(s,-12,-7,2,11,0,3.5); HIP(s,-12,-7,2,11,3.5,5.2)
    PORCH(s,-7,6,6,8.8,0.4,3.25,"N",5,0.6,"shedv")
    s.cyl(0,-8.6,3.0,0,3.6,"wall",16); s.cone(0,-8.6,3.25,3.6,4.9,"trim",16)  # observatory cone, pale rolled cap (no tile documented)
    PW(s,-12,-6,-16,-6,0,3.1); HIP(s,-12,-6,-16,-6,3.1,4.15)  # garage/porte tile hip
    PORCH(s,-6,0,-16,-11,0.25,2.95,"E",3,0.4,"shedv",mat="trim")  # galvanized-metal porte-cochere
#S2
    F=((-7,6),(6,6)); Bk=((6,-6),(-7,-6)); Lf=((-7,-6),(-7,6)); Rt=((6,6),(6,-6))
    s.win(F,0.28,2.2,0.55,3.15);s.win(F,0.62,1.15,0.4,2.85,'arch');s.win(F,0.85,1.0,1.0,2.8)
    for seg in (Lf,Rt,Bk):ROW(s,seg,4,1.0,1.0,2.8)
    WF=((-12,11),(-7,11));ROW(s,WF,2,1.1,1.0,2.8);s.win(((-7,8),(-7,11)),0.5,1.1,0.4,2.8,'arch')
    for a in range(-75,76,25):
     u=3.05*math.sin(math.radians(a));v=-8.6-3.05*math.cos(math.radians(a));s.box(u-0.42,u+0.42,v-0.12,v+0.12,0.9,2.85,"accent")
    GF=((-12,-16),(-6,-16));s.win(GF,0.5,2.6,0.25,2.55,'door')
#S3
    for u in (-5.5,-1,3.5):s.win(((u-1.0,8.82),(u+1.0,8.82)),0.5,1.7,0.65,3.05,'arch')
    s.box(5.65,6.75,-0.55,0.55,0,3.4,"wall");s.chimney(6.2,0,3.4,5.2,0.85,"wall")  # battered east chimney
    # integral S-shaped roof-garden staircase, west of verandah: two flights + landing + low wall/rail
    for i in range(6):s.box(-7.3+i*0.62,-6.68+i*0.62,8.95,9.95,0,0.45+i*0.32,"wall")
    s.box(-3.55,-2.95,8.95,11.0,0,2.35,"wall")  # landing
    for i in range(5):s.box(-3.55-i*0.62,-2.93-i*0.62,10.05,11.05,0,2.6+i*0.28,"wall")
    s.box(-7.35,-2.9,8.82,8.95,0,1.0,"wall");s.rail(((-7.3,8.9),(-3.0,8.9)),1.0,1.75,n=10)
    for u in (-6.2,-2.8,0.6,4.0):s.box(u-0.28,u+0.28,8.35,8.9,0.4,3.25,"wall")  # massive verandah piers
    for u in (-4.5,2.5):SHED(s,u-0.85,u+0.85,5.95,6.75,3.05,2.82,"v",0.04,"trim")  # fabric awnings
    s.steps(((-2,8.8),(2,8.8)),0.5,w=2.4,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 5.2m from nomination form, documented dimensions and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
