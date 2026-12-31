#!/usr/bin/env python3
"""Jones, J. W., Building (82000319), 104 Main St., NE, Blackfoot, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (SHPO PDF where NPS pdfhost placeholder). J.W. Jones Building 1913: diminutive one-story red brick, stone trim, 50ft Main St frontage extending 70ft back along Pacific, facade ABAABA (two single doors separated/flanked by four identical lights), transomed openings double door width, flat arches of diagonally set bricks with key/side stones, outset header course, bold stone cornice below stone coping at flat roof, segmental-arch rear fenestration, small concrete-block rear addition. Photo from east: corner brick block, white-trimmed flat-arch openings, cornice. Modelled at documented scale inset in merged block near point.
MATCH: Top candidate score 90 point-in shared merged block bfbc164f (3411.9m2), also claimed by Standrod Bank/I.O.O.F. Hall (and erroneously Ross Fork Church, skipped) — grouping noted, footprint_problem merged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 51.1deg, model 15.2x21.3m centre offset (35.3,-14.8) from anchor; front facade is -v side.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000319"; NAME='Jones, J. W., Building'; GERS="bfbc164f-1aba-4aa6-a2c6-36765b7443dc"
ANG=51.1; EAVE=4.4; TOTAL=5.1; W=15.20; D=21.30; CU=35.32; CV=-14.85
WALL=[0.55, 0.25, 0.17, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-112.345059360,43.189339907)
FOOTPRINTS=[
 {'gersId': 'bfbc164f-1aba-4aa6-a2c6-36765b7443dc', 'version': 2, 'outline': [[-112.3444087, 43.1895177], [-112.34481, 43.1897519], [-112.3448907, 43.1896784], [-112.3447697, 43.1896076], [-112.344841, 43.1895428], [-112.3449088, 43.1895826], [-112.3451704, 43.1893459], [-112.3452138, 43.1893715], [-112.3453467, 43.1892518], [-112.3452123, 43.1891724], [-112.3452293, 43.1891572], [-112.34536, 43.189235], [-112.3454951, 43.1890969], [-112.3451397, 43.1888938], [-112.3450942, 43.1888931], [-112.3444087, 43.1895177]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000100000004ebdc9ca0a165cc0afc1b11d429845405c55f65d11165cc04b6d4eca49984540734c71b012165cc0f960be6147984540b689eeb410165cc05a89d40f459845407a54fcdf11165cc09c983ff04298454091065cfc12165cc001721d3e4498454006e3964517165cc0db10887c3c9845402f489ffb17165cc0b1a547533d98454004920b291a165cc0c5da29673998454053ab54f517165cc025a71bcd36984540be47a23c18165cc0c6e6994d369845402e56d4601a165cc018213cda3898454068db7a971c165cc033a3c453349845404803d3c416165cc066b50aac2d98454084c2fb0516165cc054782ba62d9845404ebdc9ca0a165cc0afc1b11d42984540",-112.345059360,43.189339907)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV-D2),(CU+W2,CV-D2)); Bk=((CU+W2,CV+D2),(CU-W2,CV+D2))
L=((CU-W2,CV+D2),(CU-W2,CV-D2)); R=((CU+W2,CV-D2),(CU+W2,CV+D2))
# Stage-5 plain openings: single-quad dark glazing (accent), simple trim frame,
# meeting rail / mullions only where documented. Outward normal is taken from
# the segment order (front/back/left/right as defined above), i.e. from the
# model centre, never the merged-footprint centroid; install() also resets
# Builder.c to the model centre so wall/strip normals agree. This replaces
# sculpt_lib UVSculptor.win -> Builder.rect/arch/disc, whose centroid-fan
# triangulation rendered as X/star muntins in the judge render.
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
def diag(s,seg,t,w,h0,h1,mat='trim',off=0.09):
    for sgn in (1,-1):
        _shape(s,seg,t,mat,[(-w/2,h0 if sgn>0 else h1),(w/2,h1 if sgn>0 else h0),(w/2,h1-0.22 if sgn>0 else h0+0.22),(-w/2,h0+0.22 if sgn>0 else h1-0.22)],off)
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
def install(s): s.B.c=tuple(T(CU,CV))

def build():
    s=UVSculptor(PTS,T,_th); install(s)
    # documented 50x70ft red-brick building inset in merged block, ABAABA facade
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.box(CU-W2+0.4,CU+W2-0.4,CV-D2+0.4,CV+D2-0.4,EAVE-0.18,EAVE+0.02,mat='roof')
    band(s,CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.02,EAVE+0.34,'wall')
    for i,kind in enumerate(('light','door','light','light','door','light')):
        t=0.095+0.162*i
        if kind=='door': win(s,F,t,1.75,0.08,3.48,'door',mat='roof')
        else: win(s,F,t,2.30,0.42,3.48,'shop')  # stage-6: ABAABA lights full bay width (merged inset)
        panel(s,F,t,2.45,3.52,3.82,'wall',0.09)  # flat brick arch
        panel(s,F,t,0.46,3.48,3.95,'trim',0.13)  # keystone
    panel(s,F,0.5,W-0.4,3.02,3.22,'trim',0.10)  # transom bar across all six openings
    for i in range(7):  # piers between ABAABA bays
        _u=CU-W2+W*i/6; s.box(_u-0.22,_u+0.22,CV-D2-0.30,CV-D2+0.12,0,3.85,mat='wall')
    band(s,CU-W2,CU+W2,CV-D2,CV+D2,3.85,4.32,'trim',off=0.14)  # stage-6: bold stone cornice
    s.box(CU-W2-0.15,CU+W2+0.15,CV-D2-0.3,CV-D2+0.3,EAVE+0.3,EAVE+0.52,mat='trim')  # coping
    band(s,CU-W2,CU+W2,CV-D2,CV+D2,0,0.5,'roof')
    for t in (0.12,0.37,0.62,0.87): win(s,R,t,1.30,0.82,3.25,'sash')  # side fenestration complete
    for t in (0.32,0.68): win(s,Bk,t,1.2,1.0,3.0,'arch')  # segmental-arch rear
    s.walls(CU-W2-2.6,CU-W2,CV+D2-5.5,CV+D2,0,3.3,mat='trim')  # concrete-block rear addition
    s.box(CU-W2-2.6,CU-W2,CV+D2-5.5,CV+D2,3.3,3.55,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 5.1m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
