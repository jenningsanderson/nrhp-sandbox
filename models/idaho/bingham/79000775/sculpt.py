#!/usr/bin/env python3
"""Blackfoot I.O.O.F. Hall (79000775), 57 Bridge St., Blackfoot, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (SHPO PDF where NPS pdfhost placeholder). Blackfoot I.O.O.F. Hall, 57 Bridge St: two-story, NE side of W Bridge mid-block, rough lava-rock rear/side walls, refined brick facade above remodelled shopfronts, large round central window with cut-stone trim (Oddfellows emblem), two tall rectangular flanking windows with stone lintels, flat pilasters at margins, galvanized-iron repousse cornice. Photo from south: corner-visible 2-story block, round window upper centre, shopfront awnings, long lava-rock side. Modelled at hall scale inset in merged downtown footprint near NRHP point, offset from model centre.
MATCH: Nearest candidate is shared merged block bfbc164f (3411.9m2, 14.3m) also claimed by Standrod Bank/Jones Building — grouping noted, footprint_problem merged. 259.3m2 candidate 19.6m west rejected: across Bridge St from the 57 Bridge point and inconsistent with mid-block NE-side description. Assumptive nearest.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 51.1deg, model 13.0x24.0m centre offset (-24.7,8.0) from anchor; front facade is -v side.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79000775"; NAME='Blackfoot I.O.O.F. Hall'; GERS="bfbc164f-1aba-4aa6-a2c6-36765b7443dc"
ANG=51.1; EAVE=7.6; TOTAL=8.3; W=13.00; D=24.00; CU=-24.73; CV=8.05
WALL=[0.5, 0.26, 0.19, 1]; ROOF=[0.34, 0.3, 0.27, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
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
    # hall at documented scale inset in merged block; brick front, lava-rock sides
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.box(CU-W2+0.45,CU+W2-0.45,CV-D2+0.45,CV+D2-0.45,EAVE-0.25,EAVE+0.02,mat='roof')
    band(s,CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.02,EAVE+0.5,'wall')
    for seg in (L,R,Bk):  # lava-rock overlay on side/rear walls
        Lseg=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1])
        panel(s,seg,0.5,Lseg-0.4,0.25,EAVE-0.35,'roof',0.045)
    win(s,F,0.5,2.95,4.70,7.42,'disc')  # stage-6: plain round window full-size, stone ring, no spokes
    for t in (0.19,0.81):
        win(s,F,t,1.60,4.45,7.30,'sash'); panel(s,F,t,1.95,7.34,7.62,'trim',0.08)
    for t in (0.21,0.5,0.79): win(s,F,t,3.15,0.22,3.38,'shop')  # stage-6: remodelled shopfronts full bay width (merged inset)
    for t in (0.22,0.5,0.78):
        u=CU-W2+W*t; s.roof_shed_v(u-1.80,u+1.80,CV-D2-1.35,CV-D2+0.05,3.42,3.88,over=0.12)
    for u in (CU-W2+0.4,CU+W2-0.4): s.box(u-0.50,u+0.50,CV-D2-0.42,CV-D2+0.14,0,EAVE,mat='trim')  # cut-stone corner pilasters
    band(s,CU-W2,CU+W2,CV-D2,CV+D2,7.42,8.08,'trim',off=0.14)  # stage-6: repousse cornice deep/bold
    brackets(s,F,7.42,n=16); brackets(s,F,8.08,n=16)
    panel(s,F,0.5,12.2,3.90,4.32,'trim',0.08)  # sign/frieze band above shopfronts
    for t in (0.28,0.52,0.76): win(s,R,t,1.0,4.7,6.9,'sash'); win(s,R,t,1.0,1.3,3.1,'sash')
    for t in (0.35,0.65): win(s,Bk,t,1.0,4.7,6.9,'sash')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.3m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
