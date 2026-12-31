#!/usr/bin/env python3
"""St. James Episcopal Church (78001094), 1st Ave., N. and 10th St., Payette, Idaho.
Evidence read/viewed: NPS Section 7 + Photo (front/side from southwest) viewed. Brick Gothic church, gabled roof with triangular stained-glass dormers, white shingled belfry at front on buttress-like piers framing large Gothic window with rose, brick buttresses demarcating four side bays each lancet stained glass, rear chapel 1950s.
MATCH: Chosen 86e886f7 v2 score35.1 dist4.9m 160m2 L footprint as nave+chapel; rejected top 1a04df59 524m2 merged complex west/north (area absurd for modest church) and 5cbefb01 east neighbour.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg from east; explicit dimensions in build functions below.
No procedural generator; hand-sculpted from nomination text/photos."""
import math, sys
from pathlib import Path
REF="78001094"; NAME='St. James Episcopal Church'; GERS="86e886f7-d619-4076-9976-df35d91f0e0d"
ANG=0; EAVE=4.6; TOTAL=12.6; W=11.2; D=15.9; CX=0; CY=0  # stage-6 TOTAL=belfry spire
WALL=[0.56, 0.32, 0.24, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-116.931468,44.07623133333333)
FOOTPRINTS=[
 {'gersId': '86e886f7-d619-4076-9976-df35d91f0e0d', 'version': 2, 'outline': [[-116.931484, 44.07625], [-116.93153, 44.07625], [-116.93153, 44.07615], [-116.93139, 44.07615], [-116.93139, 44.076294], [-116.931484, 44.076294], [-116.931484, 44.07625]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000d32f116f9d3b5dc0f6285c8fc20946408b4f01309e3b5dc0f6285c8fc20946408b4f01309e3b5dc092cb7f48bf0946409274cde49b3b5dc092cb7f48bf0946409274cde49b3b5dc0c5707500c4094640d32f116f9d3b5dc0c5707500c4094640d32f116f9d3b5dc0f6285c8fc2094640",-116.931468,44.07623133333333)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
FS=((-W2+CX,-D2+CY),(W2+CX,-D2+CY)); FN=((W2+CX,D2+CY),(-W2+CX,D2+CY))
FE=((W2+CX,-D2+CY),(W2+CX,D2+CY)); FW=((-W2+CX,D2+CY),(-W2+CX,-D2+CY))

# Stage-5 plain openings: single-quad dark glazing (accent), simple trim frame,
# meeting rail/mullions only where documented. Outward normal from segment
# order (FS L->R, FN R->L, FE bottom->top, FW top->bottom), i.e. model centre,
# never merged-footprint centroid; install() resets Builder.c likewise.
# Replaces UVSculptor.win centroid-fan X/star triangulation.
def _pt(seg,t,along,h,off):
    a,b=seg; du,dv=b[0]-a[0],b[1]-a[1]; L=math.hypot(du,dv) or 1
    cu=a[0]+du*t+du/L*along+dv/L*off; cv=a[1]+dv*t+dv/L*along-du/L*off
    x,y=T(cu,cv); return [x,h,-y]
def _quad(s,seg,t,mat,a0,a1,h0,h1,off=0.07):
    s.B.g.quad(mat,_pt(seg,t,a0,h0,off),_pt(seg,t,a1,h0,off),_pt(seg,t,a1,h1,off),_pt(seg,t,a0,h1,off),u=1,v=1)
def _shape(s,seg,t,mat,outline,off=0.07):
    pts=[_pt(seg,t,a,h,off) for a,h in outline]
    for i in range(1,len(pts)-1): s.B.g.triangle(mat,pts[0],pts[i],pts[i+1])
def _arch_out(w,h0,h1):
    r=w/2; sp=h1-r; o=[(-r,h0),(r,h0),(r,sp)]
    for i in range(1,8):
        ang=math.pi*i/8; o.append((r*math.cos(ang),sp+r*math.sin(ang)))
    o.append((-r,sp)); return o
def win(s,seg,t,w,h0,h1,kind='sash',mat='accent',frame='trim'):
    if kind in ('arch','gothic'):
        def out(ww,hh0,hh1):
            if kind=='arch': return _arch_out(ww,hh0,hh1)
            r=ww/2; return [(-r,hh0),(r,hh0),(r,hh1-ww*0.55),(0,hh1),(-r,hh1-ww*0.55)]
        _shape(s,seg,t,frame,out(w+0.30,h0-0.07,h1+0.15),0.055)
        _shape(s,seg,t,mat,out(w,h0,h1),0.075)
        _quad(s,seg,t,frame,-0.035,0.035,h0,h1-w*0.38,0.09)
        if kind=='arch': _quad(s,seg,t,frame,-w/2,w/2,(h0+h1)/2-0.035,(h0+h1)/2+0.035,0.09)
        _quad(s,seg,t,frame,-w/2-0.15,w/2+0.15,h0-0.17,h0-0.03,0.09); return
    if kind in ('disc','oval'):
        hc=(h0+h1)/2; hh=(h1-h0)/2
        for ww,ry,mm,off in ((w+0.36,hh+0.18,frame,0.055),(w,hh,mat,0.075)):
            _shape(s,seg,t,mm,[(ww/2*math.cos(2*math.pi*i/20),hc+ry*math.sin(2*math.pi*i/20)) for i in range(20)],off)
        return
    _quad(s,seg,t,frame,-w/2-0.09,w/2+0.09,h0-0.08,h1+0.08,0.055)
    _quad(s,seg,t,mat,-w/2,w/2,h0,h1,0.075)
    if kind in ('sash','sashv'):
        _quad(s,seg,t,frame,-w/2,w/2,(h0+h1)/2-0.04,(h0+h1)/2+0.04,0.09)
        if kind=='sashv': _quad(s,seg,t,frame,-0.035,0.035,h0,h1,0.09)
    elif kind=='shop':
        n=max(1,int(w/1.15))
        for i in range(1,n): _quad(s,seg,t,frame,-w/2+w*i/n-0.035,-w/2+w*i/n+0.035,h0,h1,0.09)
        _quad(s,seg,t,frame,-w/2,w/2,h1-0.58,h1-0.50,0.09)
    elif kind=='door':
        _quad(s,seg,t,'accent',-w*0.32,w*0.32,h1-0.88,h1-0.20,0.09)
        if w>1.3: _quad(s,seg,t,frame,-0.04,0.04,h0,h1,0.095)
def panel(s,seg,t,w,h0,h1,mat='trim',off=0.06): _quad(s,seg,t,mat,-w/2,w/2,h0,h1,off)
def tri_panel(s,seg,t,w,h0,h1,mat='trim',off=0.10):
    _shape(s,seg,t,mat,[(-w/2,h0),(w/2,h0),(0,h1)],off)
def pediment(s,seg,t,w,h0,h1,mat='trim',off=0.12):
    tri_panel(s,seg,t,w,h0,h1,mat,off)
    for sgn in (-1,1):
        _shape(s,seg,t,mat,[(sgn*w/2,h0),(0,h1),(0,h1-0.22),(sgn*w/2,h0-0.22)],off+0.03)
    panel(s,seg,t,w+0.3,h0-0.28,h0,mat,off)
def band(s,u0,u1,v0,v1,h0,h1,mat='trim',off=0.06):
    for seg in (((u0,v0),(u1,v0)),((u1,v1),(u0,v1)),((u0,v1),(u0,v0)),((u1,v0),(u1,v1))):
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]); _quad(s,seg,0.5,mat,-L/2,L/2,h0,h1,off)
def steps(s,seg,t,w=2.0,top=0.9,n=4):
    a,b=seg; du,dv=b[0]-a[0],b[1]-a[1]; L=math.hypot(du,dv) or 1
    pa,pb=T(*a),T(*b); yaw=math.atan2(-(pb[1]-pa[1])/L,(pb[0]-pa[0])/L)
    for i in range(n):
        hh=top*(n-i)/n; off=0.28+i*0.32
        cu=a[0]+du*t+dv/L*off; cv=a[1]+dv*t-du/L*off; x,y=T(cu,cv)
        s.B.g.box('trim',[x,hh/2,-y],[w,hh,0.36],yaw=yaw)
def brackets(s,seg,h,n=8,mat='trim'):
    a,b=seg; L=math.hypot(b[0]-a[0],b[1]-a[1])
    _quad(s,seg,0.5,mat,-L/2,L/2,h-0.54,h-0.40,0.06)
    for i in range(n):
        t=(i+0.5)/n; u=a[0]+(b[0]-a[0])*t; v=a[1]+(b[1]-a[1])*t
        s.box(u-0.10,u+0.10,v-0.10,v+0.10,h-0.52,h,mat=mat)
def rail(s,seg,h0,h1,n=9,mat='trim'):
    a,b=seg; L=math.hypot(b[0]-a[0],b[1]-a[1])
    _quad(s,seg,0.5,mat,-L/2,L/2,h1-0.09,h1,0.06)
    _quad(s,seg,0.5,mat,-L/2,L/2,h0,h0+0.09,0.06)
    for i in range(n):
        t=(i+0.5)/n; _quad(s,seg,t,mat,-0.035,0.035,h0,h1,0.06)
def dormer(s,u,v,face,h_base,w=1.0,h=1.5,depth=1.3,kind='sash'):
    if face in 'SN':
        v1=v+depth if face=='S' else v-depth
        s.walls(u-w/2,u+w/2,min(v,v1),max(v,v1),h_base,h_base+h,sides='EW'+face)
        s.roof_gable(u-w/2,u+w/2,min(v,v1),max(v,v1),h_base+h,h_base+h+w*0.5,axis='v',over=0.14)
        seg=((u-w/2,v),(u+w/2,v)) if face=='S' else ((u+w/2,v),(u-w/2,v))
    else:
        u1=u+depth if face=='W' else u-depth
        s.walls(min(u,u1),max(u,u1),v-w/2,v+w/2,h_base,h_base+h,sides='NS'+face)
        s.roof_gable(min(u,u1),max(u,u1),v-w/2,v+w/2,h_base+h,h_base+h+w*0.5,axis='u',over=0.14)
        seg=((u,v+w/2),(u,v-w/2)) if face=='W' else ((u,v-w/2),(u,v+w/2))
    win(s,seg,0.5,w*0.62,h_base+0.22,h_base+h-0.14,kind)
def frustum(s,u0,u1,v0,v1,h0,h1,inset,mat='roof',over=0.0):
    a=[(u0-over,v0-over),(u1+over,v0-over),(u1+over,v1+over),(u0-over,v1+over)]
    b=[(u0+inset,v0+inset),(u1-inset,v0+inset),(u1-inset,v1-inset),(u0+inset,v1-inset)]
    for k in range(4):
        p=[a[k],a[(k+1)%4],b[(k+1)%4],b[k]]; hs=[h0,h0,h1,h1]
        pts=[]
        for (u,v),h in zip(p,hs):
            x,y=T(u,v); pts.append([x,h,-y])
        s.B.g.quad(mat,*pts,u=3,v=2)
    return b
def dome(s,u,v,r,h0,h1,mat='roof',seg=20):
    rings=7
    for i in range(rings):
        a0=math.pi/2*i/rings; a1=math.pi/2*(i+1)/rings
        r0,r1=r*math.cos(a0),r*math.cos(a1)
        z0,z1=h0+(h1-h0)*math.sin(a0),h0+(h1-h0)*math.sin(a1)
        for k in range(seg):
            t0,t1=2*math.pi*k/seg,2*math.pi*(k+1)/seg
            pts=[]
            for rr,tt,zz in ((r0,t0,z0),(r0,t1,z0),(r1,t1,z1),(r1,t0,z1)):
                x,y=T(u+rr*math.cos(tt),v+rr*math.sin(tt)); pts.append([x,zz,-y])
            s.B.g.quad(mat,*pts,u=1,v=1)
def install(s): s.B.c=tuple(T(CX,CY))


def massing(s):
    s.walls(-W2,W2,-D2,D2-3.4,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2-3.4,EAVE,8.6,axis='v',over=0.4)
    s.walls(-1.3,W2,D2-3.4,D2,0,3.8)  # rear chapel demoted
    s.roof_gable(-1.3,W2,D2-3.4,D2,3.8,6.0,axis='v',over=0.32)
    # stage-6: tall two-tier white louvered belfry astride front ridge (was pyramid cap)
    s.walls(-1.3,1.3,-D2+0.2,-D2+2.4,5.8,8.7,mat='trim')  # lower tier seated into roof
    s.box(-1.5,1.5,-D2+0.0,-D2+2.6,8.62,8.88,mat='trim')  # tier cornice
    s.walls(-1.1,1.1,-D2+0.4,-D2+2.2,8.88,10.8,mat='trim')  # louver tier
    s.box(-1.34,1.34,-D2+0.16,-D2+2.44,10.74,11.0,mat='trim')
    s.pyramid(0,-D2+1.3,1.34,1.14,11.0,TOTAL,mat='roof')  # steep spire
    for seg in (((-1.1,-D2+0.4),(1.1,-D2+0.4)),((1.1,-D2+0.4),(1.1,-D2+2.2)),((-1.1,-D2+2.2),(-1.1,-D2+0.4))):
        tri_panel(s,seg,0.5,1.15,11.02,11.85,'trim',0.10)  # white spire gablets
    s.box(-0.07,0.07,-D2+1.23,-D2+1.37,TOTAL,TOTAL+0.75,mat='trim')
    s.box(-0.36,0.36,-D2+1.23,-D2+1.37,TOTAL+0.34,TOTAL+0.5,mat='trim')
def openings(s):
    fe=((W2,-D2),(W2,D2-3.4)); fw=((-W2,D2-3.4),(-W2,-D2))  # nave only: stage-6 stray FW lancet past chapel removed
    for t in (0.14,0.38,0.62,0.86):
        win(s,fe,t,1.15,1.05,4.05,'gothic'); win(s,fw,t,1.15,1.05,4.05,'gothic')
    win(s,((W2,D2-3.4),(W2,D2)),0.5,1.05,1.05,3.5,'gothic')  # chapel east lancet, seated
    win(s,((W2,D2),(-1.3,D2)),0.5,1.05,1.05,3.5,'gothic')  # chapel north
    win(s,FS,0.5,2.5,1.45,6.15,'gothic')  # large front Gothic window
    win(s,FS,0.5,1.25,4.55,5.85,'disc',frame='trim')  # rose within it
    win(s,FS,0.15,1.35,0.3,2.85,'door')
    # louvered belfry openings S/E/W (upper tier) + paired lancets (lower tier)
    for seg in (((-1.1,-D2+0.4),(1.1,-D2+0.4)),((1.1,-D2+0.4),(1.1,-D2+2.2)),((-1.1,-D2+2.2),(-1.1,-D2+0.4))):
        win(s,seg,0.5,1.15,9.15,10.55,'gothic')
        for h in (9.5,9.85,10.2): panel(s,seg,0.5,1.15,h,h+0.13,'trim',0.10)
    for seg in (((-1.3,-D2+0.2),(1.3,-D2+0.2)),((1.3,-D2+0.2),(1.3,-D2+2.4)),((-1.3,-D2+2.4),(-1.3,-D2+0.2))):
        for t in (0.32,0.68): win(s,seg,t,0.55,6.85,8.35,'gothic')
    # stage-6: four triangular stained-glass dormers per slope, flush in roof plane (photo)
    for sgn in (1,-1):
        for cv in (-5.6,-2.6,0.4,3.2):
            def P3(u,v,h):
                x,y=T(u,v); return [x,h,-y]
            for dw,mat,off in ((1.28,'trim',0.10),(1.05,'accent',0.16)):
                pts=[P3(sgn*(3.95+off),cv-dw,5.72+off*0.7),P3(sgn*(3.95+off),cv+dw,5.72+off*0.7),P3(sgn*(2.05+off),cv,7.12+off*0.7)]
                if sgn<0: pts=[pts[1],pts[0],pts[2]]
                s.B.g.triangle(mat,*pts)
def refinement(s):
    for v in (-D2+0.35,-3.4,0.2,3.55):
        s.box(W2-0.18,W2+0.58,v-0.44,v+0.44,0,3.95,mat='wall')
        s.box(-W2-0.58,-W2+0.18,v-0.44,v+0.44,0,3.95,mat='wall')
        s.pyramid(W2+0.2,v,0.42,0.46,3.95,4.45,mat='wall'); s.pyramid(-W2-0.2,v,0.42,0.46,3.95,4.45,mat='wall')
    for u in (-2.35,2.35):  # front buttress piers framing window
        s.box(u-0.5,u+0.5,-D2-0.55,-D2+0.15,0,5.9,mat='wall')
        s.pyramid(u,-D2-0.2,0.55,0.4,5.9,6.55,mat='wall')
    steps(s,FS,0.15,w=2.1,top=0.55,n=3)
def build():
    s=UVSculptor(PTS,T,_th); install(s); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Nave eave 4.6m/ridge 8.6m, belfry total 9.8m from photo proportion; Overture height 4.28m approx eave.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
