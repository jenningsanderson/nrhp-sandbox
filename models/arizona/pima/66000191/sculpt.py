#!/usr/bin/env python3
"""San Xavier del Bac (66000191), 9 mi. S of Tucson via Mission Rd., Tucson.
Evidence: NPS nomination Text Section 7 read + Photos PDF viewed. Latin-cross burned-adobe church, white stucco walls, curved/voluted parapet, two huge octagonal towers framing red-orange brick portal (left snail dome+lantern, right incomplete), flying buttresses to corner piers, central dome 53ft over crossing on octagonal drum with quatrefoil windows, shallower domes over nave/transept/apse, arched wooden doors, shell-motif choir window, wooden balcony over doors.
MATCH: name-sim 0.82 'Mission San Xavier del Bac', polygon-overlap 1.00; complex footprint shrunk to church. Score 52.6, dist 37.9m, area 2500.1m2, GERS 12f6c270-81f4-4c2b-941d-bb45080e3855 v2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -90deg, front +v, modelled 38.2x50.7m (shrink 0.6/0.6 of footprint bbox) centred offset (-7.83,1.57).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="66000191"; NAME="San Xavier del Bac"; GERS="12f6c270-81f4-4c2b-941d-bb45080e3855"
ANG=-90; EAVE=11; TOTAL=22; W=38.2; D=50.7; CU=-7.83; CV=1.57
WALL=[0.94, 0.92, 0.88, 1]; ROOF=[0.62, 0.32, 0.20, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="stucco"  # roof mat = red-orange brick portal/lantern tone; accent = dark glass only; flat slabs pale trim
ANCHOR=(-111.0078476,32.1072117)
FOOTPRINTS=[{'gersId': '12f6c270-81f4-4c2b-941d-bb45080e3855', 'version': 2, 'outline': [[-111.0080976, 32.1070614], [-111.0080942, 32.1069942], [-111.0079811, 32.1069966], [-111.007866, 32.107003], [-111.0078687, 32.1070186], [-111.007758, 32.1070194], [-111.0074908, 32.1070215], [-111.0074895, 32.1070796], [-111.0075018, 32.10708], [-111.0074998, 32.1071003], [-111.0074961, 32.1071635], [-111.0074127, 32.1071674], [-111.007384, 32.1071687], [-111.0073826, 32.1072898], [-111.0074864, 32.1072897], [-111.0074805, 32.1075709], [-111.0076043, 32.1075598], [-111.0076063, 32.1073602], [-111.0076088, 32.1070987], [-111.0077599, 32.1071001], [-111.0078285, 32.1071008], [-111.0078378, 32.1073716], [-111.0078474, 32.1075603], [-111.0082792, 32.1075473], [-111.0082645, 32.1072757], [-111.0081407, 32.1072791], [-111.0081489, 32.1074431], [-111.0078931, 32.1074535], [-111.0078844, 32.107296], [-111.0080385, 32.1072915], [-111.0080382, 32.1072387], [-111.0081021, 32.1072405], [-111.0080995, 32.107213], [-111.0081436, 32.1072102], [-111.0081403, 32.1071797], [-111.008098, 32.1071825], [-111.0080984, 32.1071567], [-111.0080289, 32.1071573], [-111.0080251, 32.1070656], [-111.0080976, 32.1070614]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000002800000045cbcbab84c05bc0fdd41d30b40d40406312899d84c05bc04cee66fcb10d40401cdf28c382c05bc040e48810b20d4040063065e080c05bc075c93846b20d40405f4ab8eb80c05bc0288815c9b20d40401212691b7fc05bc0ce84cbcfb20d40405641b1ba7ac05bc0043c69e1b20d40400f643db57ac05bc0cd08cac8b40d4040506ad4e87ac05bc0210725ccb40d404080ee70e07ac05bc026f26e76b50d40403e16ecd07ac05bc096e99788b70d4040ce041e7379c05bc043194fa9b70d4040e0a0bdfa78c05bc0d2d336b4b70d4040ce63def478c05bc0e11813acbb0d40408cca3ca87ac05bc04d593cabbb0d4040e5b67d8f7ac05bc02ac01ce2c40d4040c6f3be967cc05bc0a1aeff84c40d4040976f229f7cc05bc02ef2a1fabd0d40405bca9ea97cc05bc0d9f80269b50d4040182e61237fc05bc0fc72c174b50d404083de1b4380c05bc00eb0a07ab50d40400cab1d6a80c05bc07542435abe0d4040f496619280c05bc08a6c3189c40d40402c4f7ba587c05bc0f522241cc40d4040f04dd36787c05bc0e893cb35bb0d40400f11926085c05bc0ac055152bb0d4040e5bff68285c05bc026570cb2c00d40404d970f5281c05bc09d2b4a09c10d40408209922d81c05bc0ed7e15e0bb0d4040f8a6e9b383c05bc0c4d155babb0d40409987a7b283c05bc0cbae6affb90d4040daa1abbe84c05bc04227840eba0d40404be7c3b384c05bc0605ad427b90d4040fdeabb6c85c05bc018665710b90d4040e591e45e85c05bc0c6257d10b80d40406f4a79ad84c05bc00d1afa27b80d404098c926af84c05bc00d068d4fb70d404010bba58b83c05bc08a839554b70d40400483b57b83c05bc068435953b40d404045cbcbab84c05bc0fdd41d30b40d4040",-111.0078476,32.1072117)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# shift frame origin to modelled centre: wrap transform
_T0=T
def T(u,v): return _T0(u+CU,v+CV)
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
# --- stage-5 helpers: panelized walls (~1.6 m) and flat opening panels on
# actual modelled wall planes. Segment convention: outward = left of a->b,
# so nS/sS/eS/wS below face +v/-v/+u/-u respectively (courtyard faces use
# the segment whose left side points into the courtyard).
def nS(u0,u1,v): return ((u0,v),(u1,v))
def sS(u0,u1,v): return ((u1,v),(u0,v))
def eS(u,v0,v1): return ((u,v1),(u,v0))
def wS(u,v0,v1): return ((u,v0),(u,v1))
def pw(s,u0,u1,v0,v1,h0,h1,mat='wall',sides='NESW'):
    segs=[]
    if 'N' in sides: segs.append(nS(u0,u1,v1))
    if 'S' in sides: segs.append(sS(u0,u1,v0))
    if 'E' in sides: segs.append(eS(u1,v0,v1))
    if 'W' in sides: segs.append(wS(u0,v0,v1))
    for a,b in segs:
        L=math.hypot(b[0]-a[0],b[1]-a[1]); n=max(1,math.ceil(L/1.6))
        m=max(1,math.ceil(abs(h1-h0)/1.6))
        for i in range(n):
            p=(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n)
            q=(a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n)
            for j in range(m):
                s.seg(p,q,h0+(h1-h0)*j/m,h0+(h1-h0)*(j+1)/m,mat)
def _panel(s,seg,t,off,w,h0,h1,mat):
    a,b=seg; L=math.hypot(b[0]-a[0],b[1]-a[1]) or 1
    d=((b[0]-a[0])/L,(b[1]-a[1])/L); n=(-d[1],d[0])
    c=(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
    def pt(along,h):
        x,y=s.T(c[0]+n[0]*off+d[0]*along,c[1]+n[1]*off+d[1]*along); return [x,h,-y]
    for i in range(3):
        a0=-w/2+w*i/3; a1=-w/2+w*(i+1)/3
        s.B.g.quad(mat,pt(a0,h0),pt(a1,h0),pt(a1,h1),pt(a0,h1),u=1,v=1)
    return pt
def fw(s,seg,t,w,h0,h1,kind='rect',mat='accent'):
    """Flat dark-glass opening panel (trim frame) on a modelled wall plane."""
    if kind=='arch':
        def arch(off,ww,hh0,hh1,m):
            r=ww/2; spring=hh1-r
            a,b=seg; L=math.hypot(b[0]-a[0],b[1]-a[1]) or 1
            d=((b[0]-a[0])/L,(b[1]-a[1])/L); n=(-d[1],d[0])
            c=(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
            def pt(along,h):
                x,y=s.T(c[0]+n[0]*off+d[0]*along,c[1]+n[1]*off+d[1]*along); return [x,h,-y]
            def top(x): return spring+math.sqrt(max(0.0,r*r-x*x))
            for i in range(6):
                x0=-r+ww*i/6; x1=-r+ww*(i+1)/6
                s.B.g.quad(m,pt(x0,hh0),pt(x1,hh0),pt(x1,top(x1)),pt(x0,top(x0)),u=1,v=1)
        arch(0.13,w+0.28,h0-0.05,h1+0.12,'trim'); arch(0.19,w,h0,h1,mat)
        _panel(s,seg,t,0.23,0.07,h0,h1-w*0.35,'trim')
    elif kind=='disc':
        _panel(s,seg,t,0.13,w+0.3,(h0+h1)/2-(w+0.3)/2,(h0+h1)/2+(w+0.3)/2,'trim')
        _panel(s,seg,t,0.19,w,h0,h1,mat)
    else:
        _panel(s,seg,t,0.13,w+0.18,h0-0.06,h1+0.06,'trim')
        _panel(s,seg,t,0.19,w,h0,h1,mat)
        if kind=='door':
            if w>1.3: _panel(s,seg,t,0.23,0.07,h0,h1,'trim')
            _panel(s,seg,t,0.23,w*0.62,h1-0.85,h1-0.8,'trim')
        else:
            _panel(s,seg,t,0.23,0.07,h0,h1,'trim')
            _panel(s,seg,t,0.23,w,(h0+h1)/2-0.035,(h0+h1)/2+0.035,'trim')
def bs(s,seg,h0,h1,mat,off=0.07):
    a,b=seg; L=math.hypot(b[0]-a[0],b[1]-a[1]); n=max(1,math.ceil(L/1.6))
    for i in range(n):
        _panel(s,seg,(i+0.5)/n,off,L/n+0.01,h0,h1,mat)
def br(s,u0,u1,v0,v1,h0,h1,mat,off=0.07,sides='NESW'):
    if 'N' in sides: bs(s,nS(u0,u1,v1),h0,h1,mat,off)
    if 'S' in sides: bs(s,sS(u0,u1,v0),h0,h1,mat,off)
    if 'E' in sides: bs(s,eS(u1,v0,v1),h0,h1,mat,off)
    if 'W' in sides: bs(s,wS(u0,v0,v1),h0,h1,mat,off)
def slab(s,u0,u1,v0,v1,h0,h1,mat='trim'):
    s.box(u0,u1,v0,v1,h0,h1,mat=mat)
    nu=max(1,math.ceil(abs(u1-u0)/1.6)); nv=max(1,math.ceil(abs(v1-v0)/1.6))
    for i in range(nu):
        for j in range(nv):
            a=u0+(u1-u0)*i/nu; b=u0+(u1-u0)*(i+1)/nu
            c=v0+(v1-v0)*j/nv; d=v0+(v1-v0)*(j+1)/nv
            pts=[]
            for (u,v) in ((a,c),(b,c),(b,d),(a,d)):
                x,y=s.T(u,v); pts.append([x,h1+0.012,-y])
            s.B.g.quad(mat,pts[0],pts[1],pts[2],pts[3],u=1,v=1)
def flat(s,u0=-W2,u1=W2,v0=-D2,v1=D2,h=EAVE,mat='trim'):
    # pale flat-roof slab inset behind the parapet (trim = pale tone)
    slab(s,u0+0.35,u1-0.35,v0+0.35,v1-0.35,h-0.28,h-0.06,mat=mat)
def porch(s,u0,u1,v0,v1,roofh,outer='N'):
    slab(s,u0,u1,v0,v1,roofh,roofh+0.22,mat='trim')
    if outer in 'NS':
        vv=v1-0.3 if outer=='N' else v0+0.3
        n=max(2,int(abs(u1-u0)/2.6)+1)
        for i in range(n): s.column(u0+(u1-u0)*i/(n-1),vv,0,roofh,0.13,mat='trim')
    else:
        uu=u1-0.3 if outer=='E' else u0+0.3
        n=max(2,int(abs(v1-v0)/2.6)+1)
        for i in range(n): s.column(uu,v0+(v1-v0)*i/(n-1),0,roofh,0.13,mat='trim')
def dome(s,u,v,r,hbase,yscale=0.7,mat='wall'):
    x,y=s.T(u,v); s.B.g.sphere(mat,[x,hbase,-y],r,y_scale=yscale,segments=20,rings=10)
def arcade(s,seg,h_top=4.4,narch=6,mat='accent'):
    """Columns + arched spandrel panels along seg (outward = left)."""
    a,b=seg; L=math.hypot(b[0]-a[0],b[1]-a[1])
    for i in range(narch+1):
        t=i/narch; s.column(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,0,h_top,0.2,mat='trim')
    for i in range(narch):
        fw(s,seg,(i+0.5)/narch,L/narch-0.45,h_top-1.7,h_top-0.05,'arch',mat=mat)
def build():
    s=UVSculptor(PTS,T,_th)
    # Latin-cross plan (not a solid slab): nave u-7..7 to the front (+v),
    # transept u-16..16 at v-18..-8, apse u-6..6 behind it, crossing (0,-13).
    pw(s,-7,7,-8,D2,0,EAVE)                       # nave
    pw(s,-16,16,-18,-8,0,EAVE)                    # transept
    pw(s,-6,6,-D2,-18,0,EAVE-0.6)                 # apse range
    s.cyl(0,-D2+1.5,5.6,0,EAVE-0.6,mat='wall',seg=14)  # rounded apse end
    flat(s,-7,7,-8,D2); flat(s,-16,16,-18,-8); flat(s,-6,6,-D2,-18,h=EAVE-0.6)
    br(s,-7,7,-8,D2,EAVE-0.5,EAVE,'trim',off=0.09)     # parapet course, nave
    br(s,-16,16,-18,-8,EAVE-0.5,EAVE,'trim',off=0.09)  # parapet, transept
    # shallow domes over nave / transept arms / apse (documented)
    dome(s,0,10,4.3,EAVE-0.1,0.42,'wall'); dome(s,-11,-13,3.7,EAVE-0.1,0.42,'wall')
    dome(s,11,-13,3.7,EAVE-0.1,0.42,'wall'); dome(s,0,-21,3.5,EAVE-0.7,0.42,'wall')
    # crossing dome on octagonal drum AT the crossing, quatrefoil lights
    s.cyl(0,-13,5.4,EAVE,14.6,mat='wall',seg=8)
    for seg in (nS(-2.2,2.2,-13+5.35),sS(-2.2,2.2,-13-5.35),eS(5.35,-15.2,-10.8),wS(-5.35,-15.2,-10.8)):
        fw(s,seg,.5,1.1,12.2,14.0,'arch')
    dome(s,0,-13,5.6,14.6,0.78,'wall')
    s.cyl(0,-13,1.1,18.4,20.2,mat='wall',seg=8); s.cone(0,-13,1.25,20.2,21.8,mat='roof',seg=8)
    # twin octagonal towers framing the portal: left domed+lantern, right incomplete
    for uu,domed in ((-12.3,True),(12.3,False)):
        s.cyl(uu,D2-1.2,3.6,0,16.5,mat='wall',seg=8)
        s.cyl(uu,D2-1.2,3.78,13.8,14.25,mat='trim',seg=8)
        fw(s,nS(uu-1.6,uu+1.6,D2+2.3),.5,1.5,10.2,13.6,'arch')
        fw(s,nS(uu-1.2,uu+1.2,D2+2.3),.5,1.1,4.5,7.5,'arch')
        if domed:
            dome(s,uu,D2-1.2,3.45,16.5,0.95,'trim')
            s.cyl(uu,D2-1.2,0.9,19.4,20.8,mat='wall',seg=8); s.cone(uu,D2-1.2,1.05,20.8,22.0,mat='roof',seg=8)
        else:
            s.cyl(uu,D2-1.2,3.7,16.5,17.15,mat='trim',seg=8)
    # voluted/stepped parapet across the nave front, brick portal panel
    for uu,hh in ((-6.2,11.4),(-4.4,12.0),(-2.2,12.5),(0,12.8),(2.2,12.5),(4.4,12.0),(6.2,11.4)):
        s.box(uu-1.05,uu+1.05,D2-0.15,D2+0.3,EAVE-0.4,hh,mat='wall')
    s.box(-3.7,3.7,D2,D2+0.45,0,10.3,mat='roof'); pw(s,-3.7,3.7,D2,D2+0.47,0,10.3,mat='roof',sides='N')  # red-orange brick portal, panelized front
    fw(s,nS(-3.7,3.7,D2+0.45),.5,2.9,0.05,5.0,'arch')       # arched wooden doors
    fw(s,nS(-3.7,3.7,D2+0.45),.5,2.0,6.6,9.6,'arch')        # shell choir window
    s.box(-2.4,2.4,D2+0.4,D2+1.3,5.35,5.55,mat='trim')      # wooden balcony
    s.rail(((-2.4,D2+1.25),(2.4,D2+1.25)),5.55,6.35,n=9)
    # flying buttresses: piers + sloped struts to the nave walls
    for sgn in (-1,1):
        for vv in (16,7,-2):
            s.box(sgn*8.7-0.75,sgn*8.7+0.75,vv-0.75,vv+0.75,0,8.0,mat='wall')
            x1,y1=s.T(sgn*8.7,vv-0.4); x2,y2=s.T(sgn*7.0,vv-0.4)
            x3,y3=s.T(sgn*7.0,vv+0.4); x4,y4=s.T(sgn*8.7,vv+0.4)
            s.B.g.quad('wall',[x1,8.0,-y1],[x2,10.6,-y2],[x3,10.6,-y3],[x4,8.0,-y4],u=1,v=1)
    # openings on modelled walls only: nave sides, transept ends, apse
    for vv in (19,12,3,-5):
        fw(s,eS(7,vv-2,vv+2),.5,1.5,3.2,7.2,'arch'); fw(s,wS(-7,vv-2,vv+2),.5,1.5,3.2,7.2,'arch')
    for sgn in (-1,1):
        seg=eS(16,-16,-10) if sgn>0 else wS(-16,-16,-10)
        fw(s,seg,.5,1.7,3.0,7.4,'arch')
        fw(s,sS(sgn*5,sgn*13,-18) if sgn>0 else sS(-13,-5,-18),.5,1.5,3.2,7.0,'arch')
    fw(s,sS(-2.5,2.5,-D2),.5,1.6,3.0,6.8,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11m/total 22m from nomination form/photo proportion; Overture height not trusted where bogus.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
