#!/usr/bin/env python3
"""Woodward Building (78001096), 23 8th St., Payette, Idaho.
Evidence read/viewed: NPS Section 7 + Photo (front from northwest) viewed. Two-story 30x90ft brick commercial, classical iron cornices, white pressed-brick facade, cavetto between stories on modillions, cornice four modillions, rusticated sandstone plate-glass first story, second-story corbelled brick window frames, WOODWARD lettering (not modelled).
MATCH: Chosen 0daae745 v2 score90 point-in 1113m2 merged block; documented 30x90ft (9.1x27.4m) strip inset in north portion of footprint with east facade, flag merged. Rejected south merged neighbour.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg from east; explicit dimensions in build functions below.
No procedural generator; hand-sculpted from nomination text/photos."""
import math, sys
from pathlib import Path
REF="78001096"; NAME='Woodward Building'; GERS="0daae745-82af-47f2-a337-c047266fc8dd"
ANG=0; EAVE=8.4; TOTAL=9.8; W=27.4; D=9.3; CX=7.5; CY=13.85
WALL=[0.66, 0.52, 0.42, 1]; ROOF=[0.34, 0.31, 0.28, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-116.934589175,44.07428263333333)
FOOTPRINTS=[
 {'gersId': '0daae745-82af-47f2-a337-c047266fc8dd', 'version': 2, 'outline': [[-116.9343242, 44.0743661], [-116.9343247, 44.0744514], [-116.9348498, 44.0744499], [-116.9348476, 44.0740756], [-116.9345955, 44.0740764], [-116.9345962, 44.0741992], [-116.9344265, 44.0741997], [-116.934427, 44.0742844], [-116.9346425, 44.0742837], [-116.9346427, 44.0743202], [-116.9346966, 44.07432], [-116.9346968, 44.074365], [-116.9343242, 44.0743661]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000021b7baf7cb3b5dc02db70fd4840946401596d3f9cb3b5dc01a129c9f87094640046b4194d43b5dc061d80693870946409f2f078bd43b5dc03eb72b4f7b09464048dfa469d03b5dc0e5b3e1557b094640d17d946cd03b5dc0d7b1005c7f0946400281cea4cd3b5dc0bf6f32607f094640f65fe7a6cd3b5dc02f4db62682094640e8bcc62ed13b5dc01d10d720820946407d7c9d2fd13b5dc05237065383094640ac2bb011d23b5dc028b858518309464041eb8612d23b5dc0c87bd5ca8409464021b7baf7cb3b5dc02db70fd484094640",-116.934589175,44.07428263333333)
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
    s.walls(CX-W2,CX+W2,CY-D2,CY+D2,0,EAVE)  # documented 27.4x9.3 inset merged
    band(s,CX-W2,CX+W2,CY-D2,CY+D2,EAVE,EAVE+0.55,'wall',0.10)
    s.box(CX-W2+1.0,CX+W2-1.0,CY-D2+0.8,CY+D2-0.8,EAVE+0.08,EAVE+0.38,mat='roof')
def openings(s):
    for t in (0.27,0.73): win(s,FE,t,2.65,4.75,7.95,'shop')  # large wide 2nd-story windows
    win(s,FE,0.82,1.55,0.1,3.4,'door')
    for t in (0.22,0.52): win(s,FE,t,2.9,0.35,3.5,'shop')  # plate glass
    for t in (0.2,0.45,0.7): win(s,FN,t,1.25,4.85,7.65)
    win(s,FN,0.32,1.4,0.4,3.2,'shop')
    for t in (0.25,0.55,0.85):  # stage-6 rear/south articulation
        win(s,FS,t,1.25,4.85,7.65); win(s,FS,t,1.3,0.5,3.2,'shop')
    for t in (0.3,0.7): win(s,FW,t,1.3,4.85,7.65)
def refinement(s):
    # stage-6: white pressed-brick FRONT only (panel behind proud windows/piers)
    panel(s,FE,0.5,D-0.15,0.0,8.55,'trim',0.03)
    panel(s,FE,0.5,5.2,8.02,8.42,'roof',0.07)  # name frieze band, no lettering
    # ornate iron cornice + cavetto on FRONT only (were wrapping all elevations)
    panel(s,FE,0.5,D+0.5,8.55,9.02,'roof',0.34)
    panel(s,FE,0.5,D+0.7,9.02,9.42,'trim',0.26)
    panel(s,FE,0.5,D+0.3,9.42,9.62,'roof',0.18)
    for k in range(13):  # dentils under cornice
        v=CY-D2+0.45+k*(D-0.9)/12; s.box(CX+W2+0.05,CX+W2+0.42,v-0.15,v+0.15,8.28,8.58,mat='trim')
    for i,(h0,h1,off) in enumerate(((3.78,4.02,0.16),(4.02,4.24,0.24),(4.24,4.46,0.32))):  # cavetto profile steps
        panel(s,FE,0.5,D+0.2,h0,h1,'roof',off)
    for v in (CY-D2+0.55,CY,CY+D2-0.55):  # large modillion brackets, front
        s.box(CX+W2-0.05,CX+W2+0.55,v-0.36,v+0.36,7.55,8.62,mat='roof')
        s.box(CX+W2-0.05,CX+W2+0.48,v-0.32,v+0.32,2.95,3.85,mat='roof')
    s.box(CX+W2,CX+W2+1.25,CY-D2+0.35,CY+D2-0.35,3.52,3.72,mat='roof')  # canopy seated
    brackets(s,((CX+W2+1.18,CY-D2+0.4),(CX+W2+1.18,CY+D2-0.4)),3.55,n=5,mat='roof')
    for v in (CY-D2+0.45,CY,CY+D2-0.45):  # rusticated storefront piers
        s.box(CX+W2-0.08,CX+W2+0.28,v-0.38,v+0.38,0,3.78,mat='trim')
def build():
    s=UVSculptor(PTS,T,_th); install(s); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two-story commercial eave 8.4m/cornice top 9.8m from photo; Overture height 5.27m is merged average.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
